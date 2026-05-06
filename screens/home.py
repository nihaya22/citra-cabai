"""
screens/home.py - Halaman Beranda
KUNCI: navbar diletakkan di FloatLayout utama dengan pos_hint y:0
       ScrollView dibatasi tingginya agar tidak nutup navbar
"""
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, RoundedRectangle, Line
from kivy.metrics import dp
from utils import (MERAH, PUTIH, HITAM, ABU_BG, HIJAU, KUNING,
                   COKLAT, UNGU, RoundedCard, Badge, BottomNav)

NAV_H = dp(56)   # tinggi navbar — harus sama di semua screen


class HomeScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.root = FloatLayout()
        self._build()
        self.add_widget(self.root)

    def _build(self):
        r = self.root

        # ── Background ──
        with r.canvas.before:
            Color(*ABU_BG)
            self._bg = Rectangle(pos=r.pos, size=r.size)
        r.bind(pos=lambda *_: setattr(self._bg, 'pos', r.pos),
               size=lambda *_: setattr(self._bg, 'size', r.size))

        # ── Navbar (paling bawah, z-order pertama) ──
        nav = BottomNav(active='home')
        self.add_widget(nav)
        self.nav = nav

        # ── Header putih ──
        HEADER_H = dp(56)
        header = FloatLayout(size_hint=(1, None), height=HEADER_H,
                             pos_hint={'top': 1})
        with header.canvas.before:
            Color(1, 1, 1, 1)
            self._hbg = Rectangle(pos=header.pos, size=header.size)
        header.bind(pos=lambda *_: setattr(self._hbg, 'pos', header.pos),
                    size=lambda *_: setattr(self._hbg, 'size', header.size))

        header.add_widget(Label(text="←  Beranda", color=MERAH, bold=True,
                                font_size=dp(14), size_hint=(None, None),
                                size=(dp(110), dp(30)),
                                pos_hint={'x': 0.04, 'center_y': 0.5}))
        header.add_widget(Label(text="👤", font_size=dp(24),
                                size_hint=(None, None), size=(dp(36), dp(36)),
                                pos_hint={'right': 0.96, 'center_y': 0.5}))
        r.add_widget(header)

        # ── ScrollView (antara header dan navbar) ──
        # tinggi = total - header - navbar
        scroll = ScrollView(
            size_hint=(1, None),
            size=(r.width, 0),   # diupdate di on_size
            pos=(0, NAV_H),
            do_scroll_x=False,
            bar_width=0
        )

        def _resize_scroll(*_):
            scroll.size = (r.width, r.height - HEADER_H - NAV_H)
            scroll.pos  = (0, NAV_H)

        r.bind(size=_resize_scroll, pos=_resize_scroll)

        inner = BoxLayout(orientation='vertical',
                          padding=[dp(16), dp(14), dp(16), dp(14)],
                          spacing=dp(14), size_hint_y=None)
        inner.bind(minimum_height=inner.setter('height'))

        # Salam
        salam = Label(text="Selamat Datang!", color=HITAM, font_size=dp(22),
                      bold=True, size_hint_y=None, height=dp(32), halign='left')
        salam.bind(size=salam.setter('text_size'))
        inner.add_widget(salam)

        sub = Label(
            text="Pantau kualitas hasil panen cabai Anda hari ini dengan ChiliGuard AI.",
            color=(0.45, 0.45, 0.45, 1), font_size=dp(11),
            size_hint_y=None, height=dp(32), halign='left')
        sub.bind(size=sub.setter('text_size'))
        inner.add_widget(sub)

        # Upload card
        inner.add_widget(self._upload_card())

        # Row Panduan
        row = BoxLayout(size_hint_y=None, height=dp(26))
        lp = Label(text="Panduan Kualitas", color=HITAM, bold=True, font_size=dp(13))
        lp.bind(size=lp.setter('text_size'))
        ls = Label(text="Lihat Semua", color=MERAH, font_size=dp(11), halign='right')
        ls.bind(size=ls.setter('text_size'))
        row.add_widget(lp)
        row.add_widget(ls)
        inner.add_widget(row)

        # Grid 4 kategori
        inner.add_widget(self._grid_kategori())

        scroll.add_widget(inner)
        r.add_widget(scroll)

    # ── Upload Card ──────────────────────────────
    def _upload_card(self):
        card = FloatLayout(size_hint_y=None, height=dp(108))

        def redraw_card(*_, c=card):
            c.canvas.before.clear()
            c.canvas.clear()
            with c.canvas.before:
                Color(1, 1, 1, 1)
                RoundedRectangle(pos=c.pos, size=c.size, radius=[dp(14)])
            with c.canvas:
                Color(*MERAH)
                Line(rounded_rectangle=[c.x, c.y, c.width, c.height, dp(14)],
                     width=1, dash_offset=6, dash_length=8)

        card.bind(pos=redraw_card, size=redraw_card)

        ib = BoxLayout(orientation='vertical', spacing=dp(4),
                       padding=[0, dp(12), 0, dp(8)], size_hint=(1, 1))
        ib.add_widget(Label(text="📁", font_size=dp(28), size_hint_y=None, height=dp(34)))
        ib.add_widget(Label(text="Upload Gambar", color=MERAH, bold=True,
                            font_size=dp(13), size_hint_y=None, height=dp(20)))
        lbl = Label(text="Ambil foto atau pilih dari galeri untuk analisis AI",
                    color=(0.5, 0.5, 0.5, 1), font_size=dp(10),
                    size_hint_y=None, height=dp(16), halign='center')
        lbl.bind(size=lbl.setter('text_size'))
        ib.add_widget(lbl)
        card.add_widget(ib)

        tap = Button(size_hint=(1, 1), pos_hint={'x':0,'y':0},
                     background_color=(0,0,0,0), background_normal='')
        tap.bind(on_release=lambda *_: setattr(self.manager, 'current', 'upload'))
        card.add_widget(tap)
        return card

    # ── Grid Kategori ──────────────────────────
    def _grid_kategori(self):
        data = [
            ("🌶️", "Cabai Segar",      "Grade A • Ekspor",  HIJAU,  " SEGAR"),
            ("🟡", "Cabai Belum Layak","Tunggu 3-5 Hari",   KUNING, " BELUM LAYAK"),
            ("⬛", "Cabai Busuk",      "Segera Pisahkan",   COKLAT, " BUSUK"),
            ("🌸", "Bunga Cabai",      "Masa Pertumbuhan",  UNGU,   " BUNGA"),
        ]
        grid = GridLayout(cols=2, spacing=dp(10),
                          size_hint_y=None, height=dp(260))
        for args in data:
            grid.add_widget(self._mini_card(*args))
        return grid

    def _mini_card(self, emoji, nama, ket, warna, badge_txt):
        card = FloatLayout(size_hint_y=None, height=dp(122))

        def redraw(*_, c=card):
            c.canvas.before.clear()
            with c.canvas.before:
                Color(1, 1, 1, 1)
                RoundedRectangle(pos=c.pos, size=c.size, radius=[dp(12)])

        card.bind(pos=redraw, size=redraw)

        card.add_widget(Label(text=emoji, font_size=dp(34),
                              size_hint=(1, None), height=dp(46),
                              pos_hint={'center_x': 0.5, 'top': 0.97}))

        badge = Badge(text=badge_txt, bg_color=warna,
                      size_hint=(None, None), size=(dp(82), dp(17)),
                      pos_hint={'center_x': 0.5, 'top': 0.53})
        card.add_widget(badge)

        n = Label(text=nama, color=HITAM, bold=True, font_size=dp(11),
                  halign='center', size_hint=(1, None), height=dp(18),
                  pos_hint={'center_x': 0.5, 'y': 0.15})
        n.bind(size=n.setter('text_size'))
        card.add_widget(n)

        k = Label(text=ket, color=(0.55, 0.55, 0.55, 1), font_size=dp(9),
                  halign='center', size_hint=(1, None), height=dp(14),
                  pos_hint={'center_x': 0.5, 'y': 0.03})
        k.bind(size=k.setter('text_size'))
        card.add_widget(k)
        return card

    def on_enter(self):
        self.nav.set_manager(self.manager)