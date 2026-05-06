import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, FadeTransition
from kivy.core.window import Window

Window.size = (360, 720)

from screens.splash   import SplashScreen
from screens.home     import HomeScreen
from screens.upload   import UploadScreen
from screens.analisis import AnalisisScreen
from screens.hasil    import HasilScreen
from screens.riwayat  import RiwayatScreen
from screens.about    import AboutScreen


class ChiliGuardApp(App):
    def build(self):
        self.title = "ChiliGuard AI"
        sm = ScreenManager(transition=FadeTransition(duration=0.5))
        sm.add_widget(SplashScreen(name='splash'))
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(UploadScreen(name='upload'))
        sm.add_widget(AnalisisScreen(name='analisis'))
        sm.add_widget(HasilScreen(name='hasil'))
        sm.add_widget(RiwayatScreen(name='riwayat'))
        sm.add_widget(AboutScreen(name='about'))
        sm.current = 'splash'
        return sm


if __name__ == '__main__':
    ChiliGuardApp().run()