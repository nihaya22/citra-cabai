"""
screens/riwayat.py - Halaman Riwayat
"""
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.graphics import Color, Rectangle, RoundedRectangle, Line
from kivy.metrics import dp
from utils import (MERAH, PUTIH, HITAM, ABU_BG, HIJAU, KUNING,
                   COKLAT, UNGU, RoundedCard, Badge, BottomNav)

NAV_H    = dp(56)
HEADER_H = dp(56)


class RiwayatScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.root = FloatLayout()
        self._build()
        self.add_widget(self.root)

    def _build(self):
        r = self.root

        with r.canvas.before:
            Color(*ABU_BG)
            self._bg = Rectangle(pos=r.pos, size=r.size)
        r.bind(pos=lambda *_: setattr(self._bg, 'pos', r.pos),
               size=lambda *_: setattr(self._bg, 'size', r.size))

        # Navbar
        nav = BottomNav(active='riwayat')
        self.add_widget(nav)
        self.nav = nav

        # Header
        header = FloatLayout(size_hint=(1, None), height=HEADER_H, pos_hint={'top': 1})
        with header.canvas.before:
            Color(1, 1, 1, 1)
            self._hbg = Rectangle(pos=header.pos, size=header.size)
        header.bind(pos=lambda *_: setattr(self._hbg, 'pos', header.pos),
                    size=lambda *_: setattr(self._hbg, 'size', header.size))
        header.add_widget(Label(text="Riwayat", color=MERAH, bold=True,
                                font_size=dp(16), size_hint=(None, None),
                                size=(dp(100), dp(30)),
                                pos_hint={'x': 0.04, 'center_y': 0.5}))
        header.add_widget(Label(text="👤", font_size=dp(22),
                                size_hint=(None, None), size=(dp(36), dp(36)),
                                pos_hint={'right': 0.96, 'center_y': 0.5}))
        r.add_widget(header)

        # ScrollView
        scroll = ScrollView(size_hint=(1, None), size=(r.width, 0),
                            pos=(0, NAV_H), do_scroll_x=False, bar_width=0)
        def _rsz(*_):
            scroll.size = (r.width, r.height - HEADER_H - NAV_H)
            scroll.pos  = (0, NAV_H)
        r.bind(size=_rsz, pos=_rsz)

        inner = BoxLayout(orientation='vertical',
                        padding=[dp(14), dp(12), dp(14), dp(14)],
                        spacing=dp(10), size_hint_y=None)
        inner.bind(minimum_height=inner.setter('height'))

        # Search bar
        search_card = FloatLayout(size_hint_y=None, height=dp(42))
        def rd_s(*_, c=search_card):
            c.canvas.before.clear()
            with c.canvas.before:
                Color(1,1,1,1)
                RoundedRectangle(pos=c.pos, size=c.size, radius=[dp(12)])
        search_card.bind(pos=rd_s, size=rd_s)
        search_card.add_widget(Label(text="🔍", font_size=dp(16),
                                    size_hint=(None,1), width=dp(36),
                                    pos_hint={'x': 0.02, 'center_y': 0.5}))
        search_card.add_widget(Label(text="Cari hasil...", color=(0.7,0.7,0.7,1),
                                    font_size=dp(12), halign='left',
                                    size_hint=(0.75,1),
                                    pos_hint={'x': 0.12, 'center_y': 0.5}))
        # Ikon filter
        search_card.add_widget(Label(text="⚙️", font_size=dp(18),
                                    size_hint=(None,1), width=dp(32),
                                    pos_hint={'right': 0.97, 'center_y': 0.5}))
        inner.add_widget(search_card)

        # List riwayat
        riwayat_data = [
            ("🌶️", "Cabai Segar",      "10 Oct 2023 • 16:30", HIJAU,  "92%", " SEGAR"),
            ("🟡", "Cabai Belum Layak","11 Oct 2023 • 14:15", KUNING, "85%", " BELUM LAYAK"),
            ("⬛", "Cabai Busuk",      "12 Oct 2023 • 11:45", COKLAT, "90%", " BUSUK"),
            ("🌸", "Bunga Cabai",      "13 Oct 2023 • 09:20", UNGU,   "88%", " BUNGA"),
            ("🌶️", "Cabai Segar",      "14 Oct 2023 • 16:45", HIJAU,  "95%", " SEGAR"),
        ]
        for emoji, nama, waktu, warna, akurasi, badge_txt in riwayat_data:
            inner.add_widget(self._item_riwayat(emoji, nama, waktu, warna, akurasi, badge_txt))

        # Tombol Tampilkan Lebih Banyak
        btn_more = Button(
            text="Tampilkan Lebih Banyak",
            color=MERAH, font_size=dp(12), bold=True,
            size_hint_y=None, height=dp(36),
            background_color=(0,0,0,0), background_normal=''
        )
        inner.add_widget(btn_more)

        scroll.add_widget(inner)
        r.add_widget(scroll)

        # FAB kamera
        fab = Button(text="📷", font_size=dp(22),
                     size_hint=(None, None), size=(dp(52), dp(52)),
                     pos_hint={'right': 0.95, 'y': 0.11},
                     background_normal='', background_color=(0,0,0,0))
        with fab.canvas.before:
            Color(*MERAH)
            RoundedRectangle(pos=fab.pos, size=fab.size, radius=[dp(26)])
        fab.bind(pos=lambda *_, b=fab: self._rd_fab(b),
                 size=lambda *_, b=fab: self._rd_fab(b))
        fab.bind(on_release=lambda *_: setattr(self.manager, 'current', 'upload'))
        r.add_widget(fab)

    def _rd_fab(self, b):
        b.canvas.before.clear()
        with b.canvas.before:
            Color(*MERAH)
            RoundedRectangle(pos=b.pos, size=b.size, radius=[dp(26)])

    def _item_riwayat(self, emoji, nama, waktu, warna, akurasi, badge_txt):
        card = FloatLayout(size_hint_y=None, height=dp(76))

        def rd(*_, c=card):
            c.canvas.before.clear()
            with c.canvas.before:
                Color(1,1,1,1)
                RoundedRectangle(pos=c.pos, size=c.size, radius=[dp(12)])
        card.bind(pos=rd, size=rd)

        # Emoji/gambar kiri
        img = FloatLayout(size_hint=(None, None), size=(dp(56), dp(56)),
                          pos_hint={'x': 0.03, 'center_y': 0.5})
        with img.canvas.before:
            Color(warna[0], warna[1], warna[2], 0.15)
            RoundedRectangle(pos=img.pos, size=img.size, radius=[dp(10)])
        img.bind(pos=lambda *_, w=img: self._rd_img(w, warna),
                 size=lambda *_, w=img: self._rd_img(w, warna))
        img.add_widget(Label(text=emoji, font_size=dp(26), size_hint=(1,1)))
        card.add_widget(img)

        # Info tengah
        info = BoxLayout(orientation='vertical', spacing=dp(2),
                         size_hint=(None, None), size=(dp(170), dp(50)),
                         pos_hint={'x': 0.22, 'center_y': 0.5})
        info.add_widget(Label(text=nama, color=HITAM, bold=True, font_size=dp(12),
                              halign='left', size_hint_y=None, height=dp(20)))
        info.add_widget(Label(text=waktu, color=(0.6,0.6,0.6,1), font_size=dp(9),
                              halign='left', size_hint_y=None, height=dp(16)))
        b = Badge(text=badge_txt, bg_color=warna,
                  size_hint=(None,None), size=(dp(80), dp(15)))
        info.add_widget(b)
        card.add_widget(info)

        # Akurasi + Tombol Detail kanan
        right = BoxLayout(orientation='vertical', spacing=dp(4),
                          size_hint=(None, None), size=(dp(60), dp(50)),
                          pos_hint={'right': 0.97, 'center_y': 0.5})
        acc_lbl = Label(text=akurasi, color=HIJAU, bold=True, font_size=dp(14),
                        halign='center', size_hint_y=None, height=dp(22))
        detail_btn = Button(text="Detail →", color=MERAH, font_size=dp(9),
                            bold=True, size_hint_y=None, height=dp(20),
                            background_color=(0,0,0,0), background_normal='')
        detail_btn.bind(on_release=lambda *_: setattr(self.manager, 'current', 'hasil'))
        right.add_widget(acc_lbl)
        right.add_widget(detail_btn)
        card.add_widget(right)

        return card

    def _rd_img(self, w, warna):
        w.canvas.before.clear()
        with w.canvas.before:
            Color(warna[0], warna[1], warna[2], 0.15)
            RoundedRectangle(pos=w.pos, size=w.size, radius=[dp(10)])

    def on_enter(self):
        self.nav.set_manager(self.manager)