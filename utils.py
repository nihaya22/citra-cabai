"""
utils.py - versi stabil & bebas error
"""

from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.graphics import Color, RoundedRectangle, Rectangle, Line
from kivy.metrics import dp

# =========================
# WARNA
# =========================
MERAH   = (0.824, 0.184, 0.184, 1)
PUTIH   = (1, 1, 1, 1)
HITAM   = (0.08, 0.08, 0.08, 1)
ABU_BG  = (0.96, 0.96, 0.96, 1)
HIJAU   = (0.18, 0.72, 0.35, 1)
KUNING  = (0.95, 0.70, 0.10, 1)
COKLAT  = (0.55, 0.27, 0.07, 1)
UNGU    = (0.58, 0.20, 0.82, 1)

# =========================
# BUTTON BULAT
# =========================
class RoundedButton(Button):
    def __init__(self, bg_color=None, text_color=PUTIH, radius=24, **kwargs):
        super().__init__(**kwargs)
        self.bg_color = bg_color or MERAH
        self.radius = radius
        self.background_normal = ''
        self.background_color = (0, 0, 0, 0)
        self.color = text_color
        self.bind(pos=self.update_canvas, size=self.update_canvas)

    def update_canvas(self, *args):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*self.bg_color)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(self.radius)])

# =========================
# CARD
# =========================
class RoundedCard(FloatLayout):
    def __init__(self, bg_color=PUTIH, radius=16, **kwargs):
        super().__init__(**kwargs)
        self.bg_color = bg_color
        self.radius = radius
        self.bind(pos=self.update_canvas, size=self.update_canvas)

    def update_canvas(self, *args):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*self.bg_color)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(self.radius)])

# =========================
# BADGE
# =========================
class Badge(Label):
    def __init__(self, bg_color=HIJAU, **kwargs):
        super().__init__(**kwargs)
        self.bg_color = bg_color
        self.color = PUTIH
        self.size_hint = (None, None)
        self.size = (dp(70), dp(18))
        self.bind(pos=self.update_canvas, size=self.update_canvas)

    def update_canvas(self, *args):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*self.bg_color)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(6)])

# =========================
# NAVBAR
# =========================
class BottomNav(BoxLayout):
    def __init__(self, active='home', **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint = (1, None)
        self.height = dp(56)
        self.active = active
        self.sm = None
        self.build_nav()

    def build_nav(self):
        self.clear_widgets()

        items = [
            ('home', '🏠', 'Home'),
            ('analisis', '🔍', 'Analisis'),
            ('riwayat', '🕐', 'Riwayat'),
            ('about', 'ℹ️', 'About'),
        ]

        for key, icon, label in items:
            btn = Button(
                text=f"{icon}\n{label}",
                background_normal='',
                background_color=(1,1,1,0),
                on_release=lambda btn, k=key: self.navigate(k)
            )
            self.add_widget(btn)

    def set_manager(self, sm):
        self.sm = sm

    def navigate(self, key):
        if not self.sm:
            return

        mapping = {
            'home': 'home',
            'analisis': 'upload',
            'riwayat': 'riwayat',
            'about': 'about',
        }

        self.sm.current = mapping.get(key, 'home')