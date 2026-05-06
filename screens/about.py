"""
screens/about.py - Halaman Tentang Aplikasi
"""
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, RoundedRectangle, Line, Ellipse
from kivy.metrics import dp
from utils import (MERAH, PUTIH, HITAM, ABU_BG, HIJAU,
                   RoundedCard, RoundedButton, BottomNav)

NAV_H    = dp(56)
HEADER_H = dp(56)


class AboutScreen(Screen):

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
        nav = BottomNav(active='about')
        self.add_widget(nav)
        self.nav = nav

        # Header
        header = FloatLayout(size_hint=(1, None), height=HEADER_H, pos_hint={'top': 1})
        with header.canvas.before:
            Color(1,1,1,1)
            self._hbg = Rectangle(pos=header.pos, size=header.size)
        header.bind(pos=lambda *_: setattr(self._hbg, 'pos', header.pos),
                    size=lambda *_: setattr(self._hbg, 'size', header.size))
        header.add_widget(Label(text="←  Tentang Aplikasi", color=MERAH, bold=True,
                                font_size=dp(14), size_hint=(None, None),
                                size=(dp(160), dp(30)),
                                pos_hint={'x': 0.04, 'center_y': 0.5}))
        btn_back = Button(size_hint=(None, None), size=(dp(160), dp(50)),
                        pos_hint={'x': 0, 'center_y': 0.5},
                        background_color=(0,0,0,0), background_normal='')
        btn_back.bind(on_release=lambda *_: setattr(self.manager, 'current', 'home'))
        header.add_widget(btn_back)
        r.add_widget(header)

        # ScrollView
        scroll = ScrollView(size_hint=(1, None), size=(r.width, 0),
                            pos=(0, NAV_H), do_scroll_x=False, bar_width=0)
        def _rsz(*_):
            scroll.size = (r.width, r.height - HEADER_H - NAV_H)
            scroll.pos  = (0, NAV_H)
        r.bind(size=_rsz, pos=_rsz)

        inner = BoxLayout(orientation='vertical',
                        padding=[dp(16), dp(14), dp(16), dp(14)],
                        spacing=dp(14), size_hint_y=None)
        inner.bind(minimum_height=inner.setter('height'))

        # Card logo & nama app
        logo_card = RoundedCard(bg_color=PUTIH, radius=16,
                                size_hint_y=None, height=dp(130))
        lb = BoxLayout(orientation='vertical', padding=[0, dp(14)],
                    spacing=dp(6), size_hint=(1,1))

        # Logo bulat merah
        logo_wrap = FloatLayout(size_hint_y=None, height=dp(60))
        logo_btn = FloatLayout(size_hint=(None,None), size=(dp(60),dp(60)),
                            pos_hint={'center_x':0.5,'center_y':0.5})
        with logo_btn.canvas.before:
            Color(*MERAH)
            Ellipse(pos=(0,0), size=(dp(60),dp(60)))
        logo_btn.bind(pos=lambda *_, w=logo_btn: self._rd_circle(w),
                      size=lambda *_, w=logo_btn: self._rd_circle(w))
        logo_btn.add_widget(Label(text="🌶️", font_size=dp(28), size_hint=(1,1)))
        logo_wrap.add_widget(logo_btn)
        lb.add_widget(logo_wrap)

        lb.add_widget(Label(text="ChiliGuard AI", color=HITAM, bold=True,
                            font_size=dp(16), halign='center',
                            size_hint_y=None, height=dp(24)))
        lb.add_widget(Label(text="Versi v1.0.4", color=(0.6,0.6,0.6,1),
                            font_size=dp(10), halign='center',
                            size_hint_y=None, height=dp(16)))
        logo_card.add_widget(lb)
        inner.add_widget(logo_card)

        # Deskripsi
        inner.add_widget(Label(text="DESKRIPSI", color=(0.5,0.5,0.5,1),
                               font_size=dp(9), bold=True, halign='left',
                               size_hint_y=None, height=dp(18)))

        desc_card = RoundedCard(bg_color=PUTIH, radius=14,
                                size_hint_y=None, height=dp(110))
        desc_lbl = Label(
            text="Aplikasi ini menggunakan teknologi pengolahan citra digital dan kecerdasan buatan untuk membantu petani mengklasifikasikan kualitas cabai rawit secara akurat. ChiliGuard AI dirancang untuk meningkatkan standar kualitas hasil panen di sektor agrikultur modern.",
            color=(0.35,0.35,0.35,1), font_size=dp(10.5),
            halign='left', valign='top',
            size_hint=(1,1), padding=[dp(14), dp(12)]
        )
        desc_lbl.bind(size=desc_lbl.setter('text_size'))
        desc_card.add_widget(desc_lbl)
        inner.add_widget(desc_card)

        # Fitur Unggulan
        inner.add_widget(Label(text="FITUR UNGGULAN", color=(0.5,0.5,0.5,1),
                               font_size=dp(9), bold=True, halign='left',
                               size_hint_y=None, height=dp(18)))

        fitur_card = RoundedCard(bg_color=PUTIH, radius=14,
                                 size_hint_y=None, height=dp(108))
        fb = BoxLayout(orientation='vertical', padding=[dp(14),dp(10)],
                       spacing=dp(6), size_hint=(1,1))
        fitur = [
            ("🎯", "Akurasi Tinggi", "Tingkat akurasi klasifikasi di atas 90%"),
            ("⚡", "Riwayat Analisis", "Simpan dan pantau hasil analisis sebelumnya"),
        ]
        for icon, title, sub in fitur:
            row = BoxLayout(size_hint_y=None, height=dp(36), spacing=dp(10))
            row.add_widget(Label(text=icon, font_size=dp(20),
                                 size_hint_x=None, width=dp(30)))
            col = BoxLayout(orientation='vertical')
            t = Label(text=title, color=HITAM, bold=True, font_size=dp(11),
                      halign='left', size_hint_y=None, height=dp(18))
            t.bind(size=t.setter('text_size'))
            s = Label(text=sub, color=(0.55,0.55,0.55,1), font_size=dp(9),
                      halign='left', size_hint_y=None, height=dp(14))
            s.bind(size=s.setter('text_size'))
            col.add_widget(t)
            col.add_widget(s)
            row.add_widget(col)
            fb.add_widget(row)
        fitur_card.add_widget(fb)
        inner.add_widget(fitur_card)

        # Agriculture Tech
        inner.add_widget(Label(text="DIKEMBANGKAN OLEH", color=(0.5,0.5,0.5,1),
                               font_size=dp(9), bold=True, halign='left',
                               size_hint_y=None, height=dp(18)))

        dev_card = RoundedCard(bg_color=PUTIH, radius=14,
                               size_hint_y=None, height=dp(60))
        dev_b = BoxLayout(padding=[dp(14), dp(10)], spacing=dp(10), size_hint=(1,1))
        dev_b.add_widget(Label(text="🌾", font_size=dp(26),
                               size_hint_x=None, width=dp(36)))
        dev_col = BoxLayout(orientation='vertical')
        dev_col.add_widget(Label(text="Agriculture Tech", color=HITAM, bold=True,
                                 font_size=dp(12), halign='left',
                                 size_hint_y=None, height=dp(20)))
        dev_col.add_widget(Label(text="Full Pengembangan Sistem", color=(0.6,0.6,0.6,1),
                                 font_size=dp(9), halign='left',
                                 size_hint_y=None, height=dp(16)))
        dev_b.add_widget(dev_col)
        dev_card.add_widget(dev_b)
        inner.add_widget(dev_card)

        # Kontak
        inner.add_widget(Label(text="KONTAK", color=(0.5,0.5,0.5,1),
                               font_size=dp(9), bold=True, halign='left',
                               size_hint_y=None, height=dp(18)))

        kontak_data = [
            ("🌐", "Website",  "www.chiliguard.id"),
            ("📧", "Email Dukungan", "support@chiliguard.id"),
            ("📸", "Instagram", "@chiliguard.ai"),
        ]
        kontak_card = RoundedCard(bg_color=PUTIH, radius=14,
                                  size_hint_y=None, height=dp(len(kontak_data)*44 + 8))
        kb = BoxLayout(orientation='vertical', padding=[dp(14), dp(8)],
                       spacing=dp(2), size_hint=(1,1))
        for i, (icon, label, val) in enumerate(kontak_data):
            row = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(10))
            row.add_widget(Label(text=icon, font_size=dp(18),
                                 size_hint_x=None, width=dp(28)))
            col = BoxLayout(orientation='vertical')
            tl = Label(text=label, color=(0.5,0.5,0.5,1), font_size=dp(9),
                       halign='left', size_hint_y=None, height=dp(15))
            tl.bind(size=tl.setter('text_size'))
            vl = Label(text=val, color=HITAM, font_size=dp(11), bold=True,
                       halign='left', size_hint_y=None, height=dp(18))
            vl.bind(size=vl.setter('text_size'))
            col.add_widget(tl)
            col.add_widget(vl)
            row.add_widget(col)
            kb.add_widget(row)
            if i < len(kontak_data)-1:
                sep = BoxLayout(size_hint_y=None, height=dp(1))
                with sep.canvas.before:
                    Color(0.9,0.9,0.9,1)
                    Rectangle(pos=sep.pos, size=sep.size)
                sep.bind(pos=lambda *_, w=sep: w.canvas.before.clear() or
                         [Color(0.9,0.9,0.9,1), Rectangle(pos=w.pos, size=w.size)])
                kb.add_widget(sep)
        kontak_card.add_widget(kb)
        inner.add_widget(kontak_card)

        # Banner bawah
        banner = RoundedCard(bg_color=(0.22, 0.05, 0.05, 1), radius=14,
                             size_hint_y=None, height=dp(80))
        banner.add_widget(Label(
            text="🌶️  MENUJU PERTANIAN CABAI ANDAL",
            color=PUTIH, bold=True, font_size=dp(13),
            halign='center', size_hint=(1,1)
        ))
        inner.add_widget(banner)

        scroll.add_widget(inner)
        r.add_widget(scroll)

    def _rd_circle(self, w):
        w.canvas.before.clear()
        with w.canvas.before:
            Color(*MERAH)
            Ellipse(pos=w.pos, size=w.size)

    def on_enter(self):
        self.nav.set_manager(self.manager)