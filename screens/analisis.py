"""
screens/analisis.py - Halaman Analisis (Loading Progress)
"""
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, RoundedRectangle, Line
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.animation import Animation
from utils import MERAH, PUTIH, HITAM, ABU_BG, HIJAU, RoundedCard, BottomNav

NAV_H    = dp(56)
HEADER_H = dp(56)


class AnalisisScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.progress     = 0
        self._clock       = None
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
        self.nav = BottomNav(active='history', pos_hint={'x': 0, 'y': 0})
        r.add_widget(self.nav)

        # Header
        header = FloatLayout(size_hint=(1, None), height=HEADER_H, pos_hint={'top': 1})
        with header.canvas.before:
            Color(1, 1, 1, 1)
            self._hbg = Rectangle(pos=header.pos, size=header.size)
        header.bind(pos=lambda *_: setattr(self._hbg, 'pos', header.pos),
                    size=lambda *_: setattr(self._hbg, 'size', header.size))
        header.add_widget(Label(text="←  Analisis", color=MERAH, bold=True,
                                font_size=dp(14), size_hint=(None, None),
                                size=(dp(110), dp(30)),
                                pos_hint={'x': 0.04, 'center_y': 0.5}))
        header.add_widget(Label(text="👤", font_size=dp(22),
                                size_hint=(None, None), size=(dp(36), dp(36)),
                                pos_hint={'right': 0.96, 'center_y': 0.5}))
        btn_back = Button(size_hint=(None, None), size=(dp(110), dp(50)),
                          pos_hint={'x': 0, 'center_y': 0.5},
                          background_color=(0,0,0,0), background_normal='')
        btn_back.bind(on_release=lambda *_: setattr(self.manager, 'current', 'upload'))
        header.add_widget(btn_back)
        r.add_widget(header)

        # Judul
        judul = Label(text="Sedang menganalisis\ngambar...",
                      color=HITAM, font_size=dp(20), bold=True,
                      halign='center', line_height=1.3,
                      size_hint=(0.85, None), height=dp(56),
                      pos_hint={'center_x': 0.5, 'top': 0.865})
        judul.bind(size=judul.setter('text_size'))
        r.add_widget(judul)

        sub = Label(text="AI ChiliGuard sedang memproses data panen Anda",
                    color=(0.5, 0.5, 0.5, 1), font_size=dp(11),
                    halign='center', size_hint=(0.85, None), height=dp(20),
                    pos_hint={'center_x': 0.5, 'top': 0.775})
        sub.bind(size=sub.setter('text_size'))
        r.add_widget(sub)

        # Lingkaran progress
        self.circle = ProgressCircle(size_hint=(None, None), size=(dp(170), dp(170)),
                                     pos_hint={'center_x': 0.5, 'center_y': 0.535})
        r.add_widget(self.circle)

        # Card langkah-langkah
        steps_card = RoundedCard(bg_color=PUTIH, radius=16,
                                 size_hint=(0.92, None), height=dp(160),
                                 pos_hint={'center_x': 0.5, 'top': 0.355})
        sb = BoxLayout(orientation='vertical', padding=[dp(16), dp(12)],
                       spacing=dp(6), size_hint=(1,1))

        self.step_rows = []
        step_data = [
            ("✅", "Memproses gambar",    "Selesai",    HIJAU),
            ("✅", "Menganalisis warna",  "Selesai",    HIJAU),
            ("✅", "Menganalisis tekstur","Selesai",    HIJAU),
            ("🔄", "Menentukan hasil",    "Berjalan...", MERAH),
        ]
        for icon, nama, status, col in step_data:
            row = BoxLayout(size_hint_y=None, height=dp(28))
            row.add_widget(Label(text=icon, font_size=dp(14),
                                 size_hint_x=None, width=dp(28)))
            row.add_widget(Label(text=nama, color=HITAM, font_size=dp(12),
                                 halign='left'))
            slbl = Label(text=status, color=col, font_size=dp(11),
                         bold=True, halign='right',
                         size_hint_x=None, width=dp(78))
            row.add_widget(slbl)
            sb.add_widget(row)
            self.step_rows.append(slbl)

        steps_card.add_widget(sb)
        r.add_widget(steps_card)

        # Hint
        r.add_widget(Label(text="⏳  Harap tunggu sebentar ya!",
                           color=(0.55, 0.55, 0.55, 1), font_size=dp(11),
                           size_hint=(1, None), height=dp(20),
                           pos_hint={'center_x': 0.5, 'top': 0.195}))

    def on_enter(self):
        self.nav.set_manager(self.manager)
        self.progress = 0
        self.circle.set_progress(0)
        if self._clock:
            self._clock.cancel()
        self._clock = Clock.schedule_interval(self._tick, 0.04)

    def on_leave(self):
        if self._clock:
            self._clock.cancel()
            self._clock = None

    def _tick(self, dt):
        if self.progress >= 100:
            self._clock.cancel()
            Clock.schedule_once(lambda dt: setattr(self.manager, 'current', 'hasil'), 0.5)
            return
        self.progress += 1.5
        self.circle.set_progress(min(self.progress, 100))


# ── Widget lingkaran progress ───────────────────────────
class ProgressCircle(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._prog = 0

        self.pct = Label(text="0%", color=MERAH, font_size=dp(30), bold=True,
                         size_hint=(1, None), height=dp(36),
                         pos_hint={'center_x': 0.5, 'center_y': 0.57},
                         halign='center')
        self.sub = Label(text="PROGRESS", color=(0.6,0.6,0.6,1),
                         font_size=dp(9), bold=True,
                         size_hint=(1, None), height=dp(16),
                         pos_hint={'center_x': 0.5, 'center_y': 0.38},
                         halign='center')
        self.add_widget(self.pct)
        self.add_widget(self.sub)
        self.bind(pos=self._draw, size=self._draw)

    def set_progress(self, v):
        self._prog = max(0, min(100, v))
        self.pct.text = f"{int(self._prog)}%"
        self._draw()

    def _draw(self, *_):
        self.canvas.before.clear()
        cx, cy = self.center_x, self.center_y
        r = min(self.width, self.height) / 2 - dp(10)
        with self.canvas.before:
            # Track abu
            Color(0.87, 0.87, 0.87, 1)
            Line(circle=(cx, cy, r), width=dp(10))
            # Arc merah
            if self._prog > 0:
                Color(*MERAH)
                end_angle = 90 - (self._prog / 100) * 360
                Line(circle=(cx, cy, r, end_angle, 90), width=dp(10), cap='round')