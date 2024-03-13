from kivy.config import Config
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.graphics import Rectangle
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.vector import Vector
import random

Config.set("graphics", "fullscreen", "auto")

class RightArea(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.add_menu_items()  

    def add_menu_items(self):
        button1 = Button(size_hint_y=None, height=100, width=20, text="Tower")
        button1.background_normal = "tower.png"
        button1.bind(on_press=lambda instance: self.on_button_press("tower.png"))

        button2 = Button(size_hint_y=None, height=200, width=100, text="Knight Tower")
        button2.background_normal = "Knight_Tower.png"
        button2.bind(on_press=lambda instance: self.on_button_press("Knight_Tower.png"))

        button3 = Button(size_hint_y=None, height=200, width=100, text="Mage Tower")
        button3.background_normal = "Mage_Tower.png"
        button3.bind(on_press=lambda instance: self.on_button_press("Mage_Tower.png"))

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
    PLAYER_SPEED = 5

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.game_area = Widget()
        self.add_widget(self.game_area)
        self.init_environment()
        self.schedule_tasks()
        self.keys_down = set()  # Initialize keys_down attribute

    def init_environment(self):
        self.draw_grass_and_road()
        self.enemies = []
        self.player = None  # Initialize player attribute

    def schedule_tasks(self):
        Clock.schedule_interval(self.spawn_enemy, self.SPAWN_INTERVAL)
        Clock.schedule_interval(self.spawn_enemy1, 3)
        Clock.schedule_interval(self.update_enemies, 1/60)
        Clock.schedule_interval(self.update_player, 1/60)  # Schedule player update

    def draw_grass_and_road(self):
        grass_texture = "Picture/grass.png"
        tile_width = Window.width // 7
        tile_height = Window.height // 8

        for i in range(15):
            for j in range(12):
                pos = (i * tile_width, j * tile_height)
                with self.game_area.canvas:
                    Rectangle(pos=pos, size=(tile_width, tile_height), source=grass_texture)

    def add_tower(self, image_source):
        tower_width = Window.width // 5
        tower_height = Window.height // 5
        tower = Image(
            source="Picture/knight_tower.png", pos=(100, 100), size=(tower_width, tower_height)
        )
        self.game_area.add_widget(tower)

    def spawn_enemy(self, dt):
        enemy_pos_x = random.randrange(15) * (Window.width // 15)
        enemy = Image(
            source="Picture/enemy.png",
            pos=(enemy_pos_x, Window.height),
            size=self.ENEMY_SIZE,
        )
        self.game_area.add_widget(enemy)
        self.enemies.append(enemy)
    
    def spawn_enemy1(self, dt):
        enemy_pos_x = random.randrange(15) * (Window.width // 15)
        enemy = Image(source="Picture/m1.png", pos=(enemy_pos_x, Window.height), size=self.ENEMY_SIZE)
        self.game_area.add_widget(enemy)
        self.enemies.append(enemy)

    def update_enemies(self, dt):
        for enemy in self.enemies:
            enemy.y -= self.ENEMY_SPEED

    def update_player(self, dt):
        if self.player is None:
            self.player = Image(source="Picture/player.png", pos=(100, 100), size=self.ENEMY_SIZE)
            self.game_area.add_widget(self.player)

        movement = Vector(0, 0)
        if 'w' in self.keys_down:
            movement += Vector(0, self.PLAYER_SPEED)
        if 's' in self.keys_down:
            movement += Vector(0, -self.PLAYER_SPEED)
        if 'a' in self.keys_down:
            movement += Vector(-self.PLAYER_SPEED, 0)
        if 'd' in self.keys_down:
            movement += Vector(self.PLAYER_SPEED, 0)

        # Convert Vector to tuple before assigning to pos
        self.player.pos = tuple(Vector(*self.player.pos) + movement)

    def on_key_down(self, window, keycode, *args):
        key = chr(keycode)
        self.keys_down.add(key)
        return True

    def on_key_up(self, window, keycode, *args):
        key = chr(keycode)
        if key in self.keys_down:
            self.keys_down.remove(key)
        return True

class MyApp(App):
    def build(self):
        game = GameWidget()
        Window.bind(on_key_down=game.on_key_down, on_key_up=game.on_key_up)
        return game

if __name__ == "__main__":
    MyApp().run()
