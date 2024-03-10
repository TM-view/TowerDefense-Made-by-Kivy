from kivy.config import Config
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.graphics import Rectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image

Config.set('graphics', 'fullscreen', 'auto')

class GameWidget(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.game_area = Widget()
        self.add_widget(self.game_area)
        self.init_environment()

    def init_environment(self):
        self.draw_grass_and_road()
        self.enemy = []

    def draw_grass_and_road(self):
        grass_texture = "Picture/grass.png"
        road_texture = "Picture/dirt.jpg"

        tile_width = Window.width // 7
        tile_height = Window.height // 8

        for i in range(15):
            for j in range(12):
                pos = (i * tile_width, j * tile_height)
                texture = grass_texture
                with self.game_area.canvas:
                    Rectangle(pos=pos, size=(tile_width, tile_height), source=texture)

    def add_tower(self, image_source): 
        tower_width = Window.width // 5
        tower_height = Window.height // 5
        tower = Image(source="knight_tower.png", pos=(100, 100), size=(tower_width, tower_height))
        self.game_area.add_widget(tower)

class MyApp(App):
    def build(self):
        return GameWidget()

if __name__ == "__main__":
    MyApp().run()
