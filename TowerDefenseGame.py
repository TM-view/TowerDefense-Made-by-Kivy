from kivy.config import Config
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.graphics import Rectangle, Color
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.image import AsyncImage
from kivy.uix.label import Label
import random

Config.set("graphics", "fullscreen", "auto")


class TowerImage(ButtonBehavior, AsyncImage):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)


class Menu(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.spacing = 20

    def add_menu_items(self):
        tower_prices = GameWidget.TOWER_PRICES
        button1 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/archer_tower.png",
            text="Archer_Tower",
        )
        button1.bind(
            on_press=lambda instance: self.on_button_press("Picture/archer_tower.png")
        )

        button2 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/knight_Tower.png",
            text="Knight_Tower",
        )
        button2.bind(
            on_press=lambda instance: self.on_button_press("Picture/knight_Tower.png")
        )

        button3 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/mage_Tower.png",
            text="Mage_Tower",
        )
        button3.bind(
            on_press=lambda instance: self.on_button_press("Picture/mage_Tower.png")
        )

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
    BULLET_SPEED = 5

    TOWER_PRICES = {
        "Picture/archer_tower.png": 50,
        "Picture/knight_Tower.png": 75,
        "Picture/mage_Tower.png": 100,
    }

    TOWER_Hp = {
        "Picture/archer_tower.png": 100,
        "Picture/knight_Tower.png": 200,
        "Picture/mage_Tower.png": 300,
    }

    TOWER_SHOOT_INTERVAL = {
        "Picture/archer_tower.png": 1,  
        "Picture/knight_Tower.png":2,   
        "Picture/mage_Tower.png": 3,     
    }

    tower_last_shot = {}
    WAVE_ENEMY_COUNTS = [10]
    current_wave = 0
    remaining_enemies = 0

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

        self.towers = []
        self.bullets = []
        self.to_remove = []
        self.selected_tower = None

        self.money = 500
        self.money_label = Label(
            text=f"$Money: {self.money}", size_hint_y=None, height=30, font_size=36
        )
        self.add_widget(self.money_label)

        self.remaining_enemies_label = Label(
            text="Remaining Enemies: 0",
            size_hint_y=None,
            height=30,
            font_size=20
        )
        self.add_widget(self.remaining_enemies_label)

        self.current_wave_label = Label(
            text="Wave: 1",
            size_hint_y=None,
            height=30,
            font_size=20
        )
        self.add_widget(self.current_wave_label)

        self.menu.size_hint = (None, None)
        self.menu.size = (500, 200)
        self.menu.pos_hint = {"center_x": 0.5}


    def init_environment(self):
        self.draw_grass_and_road()
        self.enemies = []

    def schedule_tasks(self):
        Clock.schedule_interval(self.spawn_enemy, self.SPAWN_INTERVAL)
        Clock.schedule_interval(self.update_enemies, 1 / 60)
        Clock.schedule_interval(self.shoot, 1)
        Clock.schedule_interval(self.move_bullets, 1 / 60)
        Clock.schedule_interval(self.update_animation, 1 / 6)

    def draw_grass_and_road(self):
        grass_texture = "Picture/grass.png"
        road_texture = "Picture/dirt.jpg"
        wall_texture = "Picture/wall.png"
        tile_width = Window.width // 7
        tile_height = Window.height // 8

        for i in range(14):
            for j in range(14):
                pos = (i * tile_width, j * tile_height)
                if j == 0 :
                    texture = road_texture
                elif i == 0 :
                    texture = wall_texture
                else:
                    texture = grass_texture
                with self.game_area.canvas:
                    Rectangle(pos=pos, size=(tile_width, tile_height), source=texture)

    def shoot(self, dt):
        for tower in self.towers:
            if tower:
                if self.can_shoot(tower):
                    self.shoot_bullet(tower)
                    self.tower_last_shot[tower] = Clock.get_time()

    def can_shoot(self, tower):
        last_shot_time = self.tower_last_shot.get(tower, 0)
        shoot_interval = self.TOWER_SHOOT_INTERVAL.get(tower.source, 1)
        return Clock.get_time() - last_shot_time >= shoot_interval

    def shoot_bullet(self, tower):
        if tower.source == "Picture/archer_tower.png":
            bullet_image = "Picture/arrow.png"
        elif tower.source == "Picture/knight_Tower.png":
            bullet_image = "Picture/sword.png"
        elif tower.source == "Picture/mage_Tower.png":
            bullet_image = "Picture/magic_power.png"
        else:
            bullet_image = "Picture/Bullet.png"

        bullet = Image(
            source=bullet_image,
            pos=(tower.x + tower.width, tower.y + tower.height / 2),
            size=(30, 30),
        )
        self.game_area.add_widget(bullet)
        self.bullets.append(bullet)

    def add_tower(self, image_source):
        if self.money >= self.TOWER_PRICES.get(image_source, 0):
            self.selected_tower = image_source
            self.money -= self.TOWER_PRICES.get(image_source, 0)
            self.money_label.text = f"Money: {self.money}"

    def spawn_enemy(self, dt):
        if self.remaining_enemies == 0:
            self.current_wave += 1
            if self.current_wave <= len(self.WAVE_ENEMY_COUNTS):
                self.remaining_enemies = self.WAVE_ENEMY_COUNTS[self.current_wave - 1]
                self.WAVE_ENEMY_COUNTS.append(self.WAVE_ENEMY_COUNTS[-1] + 10)
                self.current_wave_label.text = f"Wave: {self.current_wave}"

        if self.remaining_enemies > 0:
            enemy_pos_y = random.randrange(1, 4) * (Window.height // 5)
            enemy = Image(
                source="Picture/s1.png",
                pos=(Window.width, enemy_pos_y),
                size=self.ENEMY_SIZE,
            )
            enemy.hp = 10
            self.game_area.add_widget(enemy)
            self.enemies.append(enemy)
            self.remaining_enemies -= 1
            self.update_remaining_enemies_label()


    def update_remaining_enemies_label(self):
        self.remaining_enemies_label.text = f"Remaining Enemies: {self.remaining_enemies_in_wave()}"

    def update_enemies(self, dt):
        enemies_to_remove = []
        for enemy in self.enemies:
            enemy.x -= self.ENEMY_SPEED
            if enemy.x <= 0:
                enemies_to_remove.append(enemy)
                if hasattr(enemy, "hp_label"):
                    self.game_area.remove_widget(enemy.hp_label)
                    del enemy.hp_label

            for bullet in self.bullets:
                if bullet.collide_widget(enemy):
                    self.bullets.remove(bullet)
                    self.game_area.remove_widget(bullet)
                    enemy.hp -= 1
                    if enemy.hp <= 0:
                        enemies_to_remove.append(enemy)
                        if hasattr(enemy, "hp_label"):
                            self.game_area.remove_widget(enemy.hp_label)
                            del enemy.hp_label
                        self.money += 100
                        self.money_label.text = f"Money: {self.money}"
                    break

        for enemy in enemies_to_remove:
            self.enemies.remove(enemy)
            self.game_area.remove_widget(enemy)

        for enemy in self.enemies:
            if enemy.hp > 0:
                label_x = enemy.x + (enemy.width - 50) / 2
                label_y = enemy.y - 30

                if not hasattr(enemy, "hp_label"):
                    enemy.hp_label = Label(
                        text=f"HP: {enemy.hp}",
                        pos=(label_x, label_y),
                        size=(50, 20),
                        color=(1, 0, 0, 1),
                        font_size=12,
                        bold=True,
                    )
                    self.game_area.add_widget(enemy.hp_label)
                else:
                    enemy.hp_label.pos = (label_x, label_y)
                    enemy.hp_label.text = f"HP: {enemy.hp}"
            else:
                if hasattr(enemy, "hp_label"):
                    self.game_area.remove_widget(enemy.hp_label)
                    del enemy.hp_label


    def update_animation(self, dt):
        for enemy in self.enemies:
            current_pose = int(enemy.source[-5])
            next_pose = current_pose + 1 if current_pose < 6 else 1
            self.change_animation(enemy, next_pose)

    def change_animation(self, enemy, new_pose):
        enemy.source = f"Picture/s{new_pose}.png"

    def move_bullets(self, dt):
        for bullet in self.bullets:
            bullet.x += self.BULLET_SPEED
            if bullet.x > Window.width:
                self.to_remove.append(bullet)

        for item in self.to_remove:
            if item in self.bullets:
                self.bullets.remove(item)
                self.game_area.remove_widget(item)

        self.to_remove.clear()

    def on_touch_down(self, touch):
        if self.selected_tower:
            tower_width = Window.width // 5
            tower_height = Window.height // 5

            touch_pos_x, touch_pos_y = self.game_area.to_widget(*touch.pos)

            for tower in self.towers:
                if tower.collide_point(touch_pos_x, touch_pos_y):
                    return True

            tower = TowerImage(
                source=self.selected_tower,
                pos=(touch_pos_x - tower_width / 2, touch_pos_y - tower_height / 2),
                size=(tower_width, tower_height),
            )
            self.game_area.add_widget(tower)
            self.towers.append(tower)
            self.create_tower(touch_pos_x, touch_pos_y)
            self.selected_tower = None
            return True
        return super().on_touch_down(touch)

    def create_tower(self, touch_pos_x, touch_pos_y):
        tower_hp = self.TOWER_Hp[self.selected_tower]
        hp_label = Label(
            text=f"HP: {tower_hp}",
            pos=(touch_pos_x, touch_pos_y - 30),
            size=(50, 20),
            color=(1, 1, 1, 1),
            font_size=12,
            bold=True,
        )
        self.game_area.add_widget(hp_label)

        tower_name_label = Label(
            text=self.selected_tower.split("/")[-1].split(".")[0],
            pos=(touch_pos_x, touch_pos_y - 50),
            size=(150, 20),
            color=(1, 1, 1, 1),
            font_size=12,
            bold=True,
        )
        self.game_area.add_widget(tower_name_label)

    def remaining_enemies_in_wave(self):
        return self.remaining_enemies

class MyApp(App):
    def build(self):
        Window.fullscreen = "auto"
        game_widget = GameWidget()
        return game_widget


if __name__ == "__main__":
    MyApp().run()
