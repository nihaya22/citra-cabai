"""
screens/upload.py - Halaman Upload Gambar
"""
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, RoundedRectangle, Line
from kivy.metrics import dp
from utils import (MERAH, PUTIH, HITAM, ABU_BG, HIJAU,
                   RoundedCard, RoundedButton, BottomNav)

NAV_H    = dp(56)
HEADER_H = dp(56)


class UploadScreen(Screen):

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
        nav = BottomNav(active='upload')
        self.add_widget(nav)
        self.nav = nav

        # Header
        header = FloatLayout(size_hint=(1, None), height=HEADER_H, pos_hint={'top': 1})
        with header.canvas.before:
            Color(1, 1, 1, 1)
            self._hbg = Rectangle(pos=header.pos, size=header.size)
        header.bind(pos=lambda *_: setattr(self._hbg, 'pos', header.pos),
                    size=lambda *_: setattr(self._hbg, 'size', header.size))
        header.add_widget(Label(text="←  Upload Gambar", color=MERAH, bold=True,
                                font_size=dp(14), size_hint=(None, None),
                                size=(dp(140), dp(30)),
                                pos_hint={'x': 0.04, 'center_y': 0.5}))
        header.add_widget(Label(text="👤", font_size=dp(22),
                                size_hint=(None, None), size=(dp(36), dp(36)),
                                pos_hint={'right': 0.96, 'center_y': 0.5}))
        btn_back = Button(size_hint=(None, None), size=(dp(140), dp(50)),
                          pos_hint={'x': 0, 'center_y': 0.5},
                          background_color=(0,0,0,0), background_normal='')
        btn_back.bind(on_release=lambda *_: setattr(self.manager, 'current', 'home'))
        header.add_widget(btn_back)
        r.add_widget(header)

        # Konten tengah (antara header dan navbar)
        # Letakkan semua pakai pos_hint absolut
        PAD = dp(16)

        # Preview area
        preview = RoundedCard(bg_color=(0.13, 0.22, 0.13, 1), radius=16,
                              size_hint=(None, None),
                              size=(r.width - PAD*2 if r.width > 0 else dp(328), dp(210)),
                              pos_hint={'center_x': 0.5, 'top': 0.87})
        self.prev_label = Label(
            text="🌶️\n\nTap Galeri atau Kamera\nuntuk pilih gambar",
            color=(0.65, 0.9, 0.65, 1), font_size=dp(12),
            halign='center', size_hint=(1, 1))
        self.prev_label.bind(size=self.prev_label.setter('text_size'))
        preview.add_widget(self.prev_label)
        r.add_widget(preview)

        # Tombol Galeri & Kamera
        btn_row = BoxLayout(size_hint=(0.9, None), height=dp(78),
                            spacing=dp(14),
                            pos_hint={'center_x': 0.5, 'top': 0.555})
        btn_row.add_widget(self._btn_media("🖼️", "Galeri",  self._pilih_galeri))
        btn_row.add_widget(self._btn_media("📷", "Kamera",  self._buka_kamera))
        r.add_widget(btn_row)

        # Tips card
        tips = RoundedCard(bg_color=PUTIH, radius=14,
                           size_hint=(0.92, None), height=dp(62),
                           pos_hint={'center_x': 0.5, 'top': 0.445})
        tb = BoxLayout(padding=[dp(12), dp(8)], spacing=dp(6), size_hint=(1,1))
        tb.add_widget(Label(text="📍", font_size=dp(16),
                            size_hint_x=None, width=dp(24)))
        ti = BoxLayout(orientation='vertical', spacing=dp(2))
        t1 = Label(text="Tips Pengambilan Gambar", color=HITAM, bold=True,
                   font_size=dp(11), halign='left', size_hint_y=None, height=dp(20))
        t1.bind(size=t1.setter('text_size'))
        t2 = Label(text="Pastikan pencahayaan cukup dan objek cabai terlihat jelas.",
                   color=(0.45, 0.45, 0.45, 1), font_size=dp(9.5),
                   halign='left', size_hint_y=None, height=dp(28))
        t2.bind(size=t2.setter('text_size'))
        ti.add_widget(t1)
        ti.add_widget(t2)
        tb.add_widget(ti)
        tips.add_widget(tb)
        r.add_widget(tips)

        # Tombol Analisis
        btn_analisis = RoundedButton(
            text="🔍   ANALISIS GAMBAR", bg_color=MERAH, font_size=dp(14),
            size_hint=(0.92, None), height=dp(50),
            pos_hint={'center_x': 0.5, 'y': 0.1})
        btn_analisis.bind(on_release=lambda *_: setattr(self.manager, 'current', 'analisis'))
        r.add_widget(btn_analisis)

    def _btn_media(self, icon, label, cb):
        card = FloatLayout()

        def rd(*_, c=card):
            c.canvas.before.clear()
            with c.canvas.before:
                Color(1, 1, 1, 1)
                RoundedRectangle(pos=c.pos, size=c.size, radius=[dp(14)])

        card.bind(pos=rd, size=rd)
        card.add_widget(Label(text=icon, font_size=dp(26), color=HIJAU,
                              size_hint=(1, None), height=dp(38),
                              pos_hint={'center_x': 0.5, 'top': 0.92}))
        lbl = Label(text=label, color=HITAM, bold=True, font_size=dp(12),
                    halign='center', size_hint=(1, None), height=dp(18),
                    pos_hint={'center_x': 0.5, 'y': 0.06})
        lbl.bind(size=lbl.setter('text_size'))
        card.add_widget(lbl)
        tap = Button(size_hint=(1,1), pos_hint={'x':0,'y':0},
                     background_color=(0,0,0,0), background_normal='')
        tap.bind(on_release=lambda *_: cb())
        card.add_widget(tap)
        return card

    def _pilih_galeri(self):
        self.prev_label.text = "✅  Gambar dipilih dari galeri\n\n(preview di sini)"

    def _buka_kamera(self):
        self.prev_label.text = "📷  Foto diambil dari kamera\n\n(preview di sini)"

    def on_enter(self):
        self.nav.set_manager(self.manager)