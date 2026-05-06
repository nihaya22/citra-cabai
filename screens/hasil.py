"""
screens/hasil.py - Hasil Deteksi (sesuai Figma)
"""
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, RoundedRectangle, Line
from kivy.metrics import dp
from utils import (MERAH, PUTIH, HITAM, ABU_BG, HIJAU, KUNING,
                   RoundedCard, RoundedButton, Badge, BottomNav)

NAV_H    = dp(56)
HEADER_H = dp(56)



class HasilScreen(Screen):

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
        self.nav = BottomNav(active='analisis', pos_hint={'x': 0, 'y': 0})
        r.add_widget(self.nav)

        # Header
        header = FloatLayout(size_hint=(1, None), height=HEADER_H, pos_hint={'top': 1})
        with header.canvas.before:
            Color(1, 1, 1, 1)
            self._hbg = Rectangle(pos=header.pos, size=header.size)
        header.bind(pos=lambda *_: setattr(self._hbg, 'pos', header.pos),
                    size=lambda *_: setattr(self._hbg, 'size', header.size))
        header.add_widget(Label(text="←  Hasil Deteksi", color=MERAH, bold=True,
                                font_size=dp(14), size_hint=(None, None),
                                size=(dp(150), dp(30)),
                                pos_hint={'x': 0.04, 'center_y': 0.5}))
        header.add_widget(Label(text="👤", font_size=dp(22),
                                size_hint=(None, None), size=(dp(36), dp(36)),
                                pos_hint={'right': 0.96, 'center_y': 0.5}))
        btn_back = Button(size_hint=(None, None), size=(dp(150), dp(50)),
                          pos_hint={'x': 0, 'center_y': 0.5},
                          background_color=(0,0,0,0), background_normal='')
        btn_back.bind(on_release=lambda *_: setattr(self.manager, 'current', 'upload'))
        header.add_widget(btn_back)
        r.add_widget(header)

        # ScrollView konten
        scroll = ScrollView(size_hint=(1, None), size=(r.width, 0),
                            pos=(0, NAV_H), do_scroll_x=False, bar_width=0)
        def _rsz(*_):
            scroll.size = (r.width, r.height - HEADER_H - NAV_H)
            scroll.pos  = (0, NAV_H)
        r.bind(size=_rsz, pos=_rsz)

        inner = BoxLayout(orientation='vertical',
                          padding=[dp(16), dp(14), dp(16), dp(14)],
                          spacing=dp(12), size_hint_y=None)
        inner.bind(minimum_height=inner.setter('height'))

        # Subjudul
        inner.add_widget(Label(
            text="Analisis visual berdasarkan kecerahan buaran",
            color=(0.5,0.5,0.5,1), font_size=dp(10), halign='left',
            size_hint_y=None, height=dp(18)))

        # Card gambar + badge SEGAR
        img_card = RoundedCard(bg_color=(0.13, 0.22, 0.13, 1), radius=16,
                               size_hint_y=None, height=dp(200))
        img_card.add_widget(Label(text="🌶️🌶️🌶️", font_size=dp(56),
                                  size_hint=(1,1), halign='center'))
        # Badge SEGAR di atas gambar
        badge_segar = Badge(text=" ✅ SEGAR", bg_color=HIJAU,
                            size_hint=(None,None), size=(dp(80), dp(22)),
                            pos_hint={'right': 0.97, 'top': 0.97})
        img_card.add_widget(badge_segar)
        inner.add_widget(img_card)

        # Confidence Score
        conf_card = RoundedCard(bg_color=PUTIH, radius=14,
                                size_hint_y=None, height=dp(72))
        cb = BoxLayout(orientation='vertical', padding=[dp(14), dp(10)],
                       spacing=dp(6), size_hint=(1,1))
        cb.add_widget(Label(text="CONFIDENCE SCORE", color=(0.5,0.5,0.5,1),
                            font_size=dp(9), bold=True, halign='left',
                            size_hint_y=None, height=dp(16)))
        bar_row = BoxLayout(size_hint_y=None, height=dp(28), spacing=dp(8))
        bar_outer = FloatLayout()
        def rd_bar(*_, b=bar_outer):
            b.canvas.before.clear()
            with b.canvas.before:
                Color(0.88,0.88,0.88,1)
                RoundedRectangle(pos=b.pos, size=b.size, radius=[dp(6)])
                Color(*HIJAU)
                RoundedRectangle(pos=b.pos, size=(b.width*0.92, b.height), radius=[dp(6)])
        bar_outer.bind(pos=rd_bar, size=rd_bar)
        bar_outer.add_widget(Label(text="92%", color=PUTIH, bold=True,
                                   font_size=dp(11), size_hint=(1,1),
                                   halign='right', padding=[dp(8),0]))
        bar_row.add_widget(bar_outer)
        cb.add_widget(bar_row)
        conf_card.add_widget(cb)
        inner.add_widget(conf_card)

        # Detail Analisis
        inner.add_widget(Label(text="DETAIL ANALISIS", color=(0.5,0.5,0.5,1),
                               font_size=dp(9), bold=True, halign='left',
                               size_hint_y=None, height=dp(18)))

        detail_card = RoundedCard(bg_color=PUTIH, radius=14,
                                  size_hint_y=None, height=dp(110))
        db = BoxLayout(padding=[dp(14), dp(12)], spacing=dp(8), size_hint=(1,1))

        # Kolom kiri
        col1 = BoxLayout(orientation='vertical', spacing=dp(4))
        col1.add_widget(Label(text="Warna Dominan", color=(0.5,0.5,0.5,1),
                              font_size=dp(9), halign='left',
                              size_hint_y=None, height=dp(16)))
        col1.add_widget(Label(text="🔴  Merah Matang", color=HITAM, bold=True,
                              font_size=dp(12), halign='left',
                              size_hint_y=None, height=dp(22)))
        col1.add_widget(Label(text="Tekstur Halus & Mengkilap",
                              color=(0.5,0.5,0.5,1), font_size=dp(9),
                              halign='left', size_hint_y=None, height=dp(16)))

        # Separator
        sep = FloatLayout(size_hint_x=None, width=dp(1))
        with sep.canvas:
            Color(0.88,0.88,0.88,1)
            Rectangle(pos=sep.pos, size=sep.size)
        sep.bind(pos=lambda *_, w=sep: w.canvas.clear() or
                 [Color(0.88,0.88,0.88,1), Rectangle(pos=w.pos, size=w.size)])

        # Kolom kanan
        col2 = BoxLayout(orientation='vertical', spacing=dp(4))
        col2.add_widget(Label(text="Kesegaran", color=(0.5,0.5,0.5,1),
                              font_size=dp(9), halign='left',
                              size_hint_y=None, height=dp(16)))
        col2.add_widget(Label(text="✅  Segar", color=HIJAU, bold=True,
                              font_size=dp(12), halign='left',
                              size_hint_y=None, height=dp(22)))
        col2.add_widget(Label(text="78% Optimal", color=(0.5,0.5,0.5,1),
                              font_size=dp(9), halign='left',
                              size_hint_y=None, height=dp(16)))

        db.add_widget(col1)
        db.add_widget(sep)
        db.add_widget(col2)
        detail_card.add_widget(db)
        inner.add_widget(detail_card)

        # Tombol Deteksi Ulang
        btn_ulang = RoundedButton(text="🔍   DETEKSI ULANG", bg_color=MERAH,
                                  font_size=dp(13), size_hint_y=None, height=dp(48),
                                  radius=14)
        btn_ulang.bind(on_release=lambda *_: setattr(self.manager,'current','upload'))
        inner.add_widget(btn_ulang)

        # Tombol Simpan Laporan
        btn_simpan = RoundedButton(text="📄   SIMPAN LAPORAN",
                                   bg_color=PUTIH, text_color=MERAH,
                                   font_size=dp(13), size_hint_y=None, height=dp(48),
                                   radius=14)
        with btn_simpan.canvas.before:
            Color(*MERAH)
            Line(rounded_rectangle=[0,0,1,1,dp(14)], width=1)
        btn_simpan.bind(pos=lambda *_, b=btn_simpan: self._border(b),
                        size=lambda *_, b=btn_simpan: self._border(b))
        inner.add_widget(btn_simpan)

        scroll.add_widget(inner)
        r.add_widget(scroll)

    def _border(self, b):
        b.canvas.before.clear()
        with b.canvas.before:
            Color(1,1,1,1)
            RoundedRectangle(pos=b.pos, size=b.size, radius=[dp(14)])
            Color(*MERAH)
            Line(rounded_rectangle=[b.x, b.y, b.width, b.height, dp(14)], width=1.5)

    def on_enter(self):
        self.nav.set_manager(self.manager)