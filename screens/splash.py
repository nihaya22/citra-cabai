"""
screens/splash.py - Splash Screen
"""
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, RoundedRectangle, Line
from kivy.metrics import dp
from kivy.animation import Animation
from kivy.clock import Clock
from utils import MERAH, PUTIH, HITAM, RoundedButton, RoundedCard



class SplashScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        lay = FloatLayout()

        # BG hitam
        with lay.canvas.before:
            Color(*HITAM)
            self._bg = Rectangle(pos=lay.pos, size=lay.size)
        lay.bind(pos=lambda *_: setattr(self._bg, 'pos', lay.pos),
                 size=lambda *_: setattr(self._bg, 'size', lay.size))

        # Card gambar
        img_card = RoundedCard(bg_color=(0.22, 0.05, 0.05, 1), radius=20,
                               size_hint=(0.82, 0.37),
                            pos_hint={'center_x': 0.5, 'top': 0.93})
        img_card.add_widget(Label(text="🌶️🌶️🌶️", font_size=dp(52),
                                size_hint=(1,1), halign='center'))
        lay.add_widget(img_card)

        # AI POWERED
        lay.add_widget(Label(text="AI POWERED ANALYSIS", color=MERAH,
                            font_size=dp(9), bold=True,
                            size_hint=(1, None), height=dp(18),
                            pos_hint={'center_x': 0.5, 'y': 0.476}))

        # Judul
        judul = Label(text="DETEKSI\nKUALITAS CABAI\nRAWIT",
                    color=PUTIH, font_size=dp(26), bold=True,
                    halign='center', line_height=1.2,
                    size_hint=(0.85, None), height=dp(100),
                    pos_hint={'center_x': 0.5, 'y': 0.33})
        judul.bind(size=judul.setter('text_size'))
        lay.add_widget(judul)

        # Deskripsi
        desc = Label(text="Sistem cerdas untuk klasifikasi tingkat kesegaran\ndan mutu cabai secara akurat.",
                    color=(0.55, 0.55, 0.55, 1), font_size=dp(11),
                    halign='center', size_hint=(0.82, None), height=dp(36),
                    pos_hint={'center_x': 0.5, 'y': 0.255})
        desc.bind(size=desc.setter('text_size'))
        lay.add_widget(desc)

        # Garis merah
        with lay.canvas:
            Color(*MERAH)
            Line(points=[dp(40), dp(176), dp(320), dp(176)], width=dp(1))

        # Tombol MULAI
        self.btn_mulai = RoundedButton(text="MULAI      →", bg_color=MERAH,
                                       font_size=dp(15),
                                       size_hint=(0.82, None), height=dp(50),
                                       pos_hint={'center_x': 0.5, 'y': 0.115})
        self.btn_mulai.bind(on_release=lambda *_: setattr(self.manager, 'current', 'home'))
        lay.add_widget(self.btn_mulai)

        # Footer
        lay.add_widget(Label(text="ChiliGuard AI v1.0.0  •  © 2024 Agriculture Tech",
                             color=(0.35, 0.35, 0.35, 1), font_size=dp(8),
                             size_hint=(1, None), height=dp(18),
                             pos_hint={'center_x': 0.5, 'y': 0.02}))

        self.add_widget(lay)

    def on_enter(self):
        self.btn_mulai.opacity = 0
        Animation(opacity=1, duration=0.8).start(self.btn_mulai)