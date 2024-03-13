from kivy.config import Config
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.graphics import Rectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.vector import Vector
from kivy.uix.button import Button
import random
from kivy.uix.label import Label


Config.set("graphics", "fullscreen", "auto")

class Menu(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"

    def add_menu_items(self):
        button1 = Button(size_hint_y=None, height=10, width=50, text="Tower")
        button1.background_normal = "Picture/archer_tower.png"
        button1.bind(on_press=lambda instance: self.on_button_press("Picture/archer_tower.png"))

        button2 = Button(size_hint_y=None, height=10, width=50, text="Knight Tower")
        button2.background_normal = "Picture/knight_Tower.png"
        button2.bind(on_press=lambda instance: self.on_button_press("Picture/knight_Tower.png"))

        button3 = Button(size_hint_y=None, height=10, width=50, text="Mage Tower")
        button3.background_normal = "Picture/mage_Tower.png"
        button3.bind(on_press=lambda instance: self.on_button_press("Picture/mage_Tower.png"))

        self.add_widget(button1)
        self.add_widget(button2)
        self.add_widget(button3)
    
    def on_button_press(self, image_source):
        print("Button pressed:", image_source)
        game_widget = App.get_running_app().root
        game_widget.add_tower(image_source)

class GameWidget(BoxLayout):
    ENEMY_SIZE = (100, 100)
    ENEMY_SPEED = 1
    SPAWN_INTERVAL = 3

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"

        self.game_area = Widget()
        self.add_widget(self.game_area)
        self.init_environment()
        self.schedule_tasks()
        self.keys_down = set()  

        self.menu = Menu()
        self.add_widget(self.menu)
        self.menu.add_menu_items()
        
    def init_environment(self):
        self.draw_grass_and_road()
        self.enemies = []

    def schedule_tasks(self):
        Clock.schedule_interval(self.spawn_enemy, self.SPAWN_INTERVAL)
        Clock.schedule_interval(self.spawn_enemy1, 3)
        Clock.schedule_interval(self.update_enemies, 1 / 60)

    def draw_grass_and_road(self):
        grass_texture = "Picture/grass.png"
        road_texture = "Picture/dirt.jpg"
        tile_width = Window.width // 7
        tile_height = Window.height // 8

        for i in range(15):
            for j in range(12):
                pos = (i * tile_width, j * tile_height)
                if i == 0:
                    texture = road_texture
                else:
                    texture = grass_texture
                with self.game_area.canvas:
                    Rectangle(pos=pos, size=(tile_width, tile_height), source=texture)

    def add_tower(self, image_source):
        tower_width = Window.width // 5
        tower_height = Window.height // 5
        tower = Image(
            source=image_source, pos=(100, 100), size=(tower_width, tower_height)
        )
        self.game_area.add_widget(tower)

    def spawn_enemy(self, dt):
        enemy_pos_y = random.randrange(15) * (Window.height // 15)
        enemy = Image(
            source="Picture/enemy.png",
            pos=(Window.width,enemy_pos_y),
            size=self.ENEMY_SIZE,
        )
        self.game_area.add_widget(enemy)
        self.enemies.append(enemy)

    def spawn_enemy1(self, dt):
        enemy_pos_x = random.randrange(15) * (Window.width // 15)
        enemy = Image(
            source="Picture/enemy2.png",
            pos=(enemy_pos_x, Window.height),
            size=self.ENEMY_SIZE,
        )
        self.game_area.add_widget(enemy)
        self.enemies.append(enemy)

    def update_enemies(self, dt):
        for enemy in self.enemies:
            enemy.x -= self.ENEMY_SPEED
            if enemy.x == 0 :
                self.enemies.remove(enemy)
                self.game_area.remove_widget(enemy)
class MyApp(App):
    def build(self):
        game = GameWidget()
        # Window.bind(on_key_down=game.on_key_down, on_key_up=game.on_key_up)
        # game.add_tower("Picture/knight_tower.png", (200, 100)) 
        # game.add_tower("Picture/archer_tower.png", (900, 100)) 
        # game.add_tower("Picture/mage_tower.png", (1600, 100))
        # game.add_tower("Picture/knight_tower.png", (100,100 )) 
        # game.add_tower("Picture/archer_tower.png", (100,450 )) 
        # game.add_tower("Picture/mage_tower.png", (100,900))  
        return game


if __name__ == "__main__":
    MyApp().run()
