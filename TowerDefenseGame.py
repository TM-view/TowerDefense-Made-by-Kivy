from kivy.config import Config
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.graphics import Rectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
import random

Config.set('graphics', 'fullscreen', 'auto')

class GameWidget(BoxLayout):
    ENEMY_SIZE = (100, 100)
    SPAWN_INTERVAL = 3
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.game_area = Widget()
        self.add_widget(self.game_area)
        self.init_environment()
        self.schedule_tasks()

    def init_environment(self):
        self.draw_grass_and_road()
        self.enemies = []
    
    def schedule_tasks(self):
        Clock.schedule_interval(self.spawn_enemy, self.SPAWN_INTERVAL)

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

    def spawn_enemy(self, dt):
        enemy_pos_x = random.randrange(15) * (Window.width // 15)
        enemy = Image(source="Picture/enemy.png", pos=(enemy_pos_x, Window.height), size=self.ENEMY_SIZE)
        self.game_area.add_widget(enemy)
        self.enemies.append(enemy)

class MyApp(App):
    def build(self):
        return GameWidget()

if __name__ == "__main__":
    MyApp().run()
