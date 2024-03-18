from kivy.config import Config
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.graphics import Rectangle, Color
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.uix.behaviors import ButtonBehavior
from kivy.properties import ObjectProperty
from kivy.uix.image import AsyncImage
from kivy.uix.label import Label
from kivy.core.audio import SoundLoader 
from kivy.uix.screenmanager import ScreenManager, Screen
import random

Config.set("graphics", "fullscreen", "auto")

class TowerImage(ButtonBehavior, AsyncImage):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)


class Menu(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "horizontal"
        self.spacing = 40
        self.size_hint_x = None
        self.width = 500
        self.pos_hint = {"center_x": 0.5}

    def add_menu_items(self):
        tower_prices = GameWidget.TOWER_PRICES
        button1 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/archer_tower1.png",
            text="130",
        )
        button1.bind(
            on_press=lambda instance: self.on_button_press("Picture/archer_tower1.png")
        )

        button2 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/knight_tower1.png",
            text="50",
        )
        button2.bind(
            on_press=lambda instance: self.on_button_press("Picture/knight_tower1.png")
        )

        button3 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/mage_tower1.png",
            text="250",
        )
        button3.bind(
            on_press=lambda instance: self.on_button_press("Picture/mage_tower1.png")
        )

        button4 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/archer_tower2.png",
            text="260",
        )
        button4.bind(
            on_press=lambda instance: self.on_button_press("Picture/archer_tower2.png")
        )

        button5 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/knight_tower2.png",
            text="100",
        )
        button5.bind(
            on_press=lambda instance: self.on_button_press("Picture/knight_tower2.png")
        )

        button6 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/mage_tower2.png",
            text="480",
        )
        button6.bind(
            on_press=lambda instance: self.on_button_press("Picture/mage_tower2.png")
        )

        button7 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/archer_tower3.png",
            text="500",
        )
        button7.bind(
            on_press=lambda instance: self.on_button_press("Picture/archer_tower3.png")
        )

        button8 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/knight_tower3.png",
            text="230",
        )
        button8.bind(
            on_press=lambda instance: self.on_button_press("Picture/knight_tower3.png")
        )

        button9 = Button(
            size_hint_y=None,
            size_hint_x=None,
            height=150,
            width=100,
            background_normal="Picture/mage_tower3.png",
            text="1000",
        )
        button9.bind(
            on_press=lambda instance: self.on_button_press("Picture/mage_tower3.png")
        )

        self.add_widget(button1)
        self.add_widget(button2)
        self.add_widget(button3)
        self.add_widget(button4)
        self.add_widget(button5)
        self.add_widget(button6)
        self.add_widget(button7)
        self.add_widget(button8)
        self.add_widget(button9)

    def on_button_press(self, image_source):
        game_widget = App.get_running_app().root.get_screen('game').game_widget
        game_widget.add_tower(image_source)

    

class GameWidget(FloatLayout):
    ENEMY_SIZE = (90, 90)
    SPAWN_INTERVAL = 3
    BULLET_SPEED = 5

    truck_movement = ObjectProperty(None)
    collided_truck = None

    TOWER_PRICES = {
        "Picture/archer_tower1.png": 130,
        "Picture/knight_tower1.png": 50,
        "Picture/mage_tower1.png": 250,
        "Picture/archer_tower2.png": 260,
        "Picture/knight_tower2.png": 100,
        "Picture/mage_tower2.png": 480,
        "Picture/archer_tower3.png": 500,
        "Picture/knight_tower3.png": 230,
        "Picture/mage_tower3.png": 1000,
    }

    TOWER_SHOOT_INTERVAL = {
        "Picture/archer_tower1.png": 3,
        "Picture/knight_tower1.png": 2,
        "Picture/mage_tower1.png": 1,
        "Picture/archer_tower2.png": 4,
        "Picture/knight_tower2.png": 3,
        "Picture/mage_tower2.png": 2,
        "Picture/archer_tower3.png": 5,
        "Picture/knight_tower3.png": 4,
        "Picture/mage_tower3.png": 3,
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

        self.towers = []
        self.bullets = []
        self.to_remove = []
        self.selected_tower = None

        self.money = 5000
 ######################################################################################################################## 
               
        self.money_label = Label(
            text=f"$Money: {self.money}", size_hint_y=None, height=2100, font_size=36
        )
        self.add_widget(self.money_label)

        self.remaining_enemies_label = Label(
            text="Remaining Enemies: 0", size_hint_y=None, height=2000, font_size=20
        )
        self.add_widget(self.remaining_enemies_label)

        self.current_wave_label = Label(
            text="Wave: 1", size_hint_y=None, height=1900, font_size=20
        )
        self.add_widget(self.current_wave_label)

        self.menu = Menu()
        self.add_widget(self.menu)
        self.menu.add_menu_items()

######################################################################################################################## 

        self.money_label.size_hint_x = None
        self.money_label.width = 300
        self.money_label.pos_hint = {"right": 0.98 }

        self.current_wave_label.size_hint_x = None
        self.current_wave_label.width = 300
        self.current_wave_label.pos_hint = {"right":0.98}

        self.remaining_enemies_label.size_hint_x = None
        self.remaining_enemies_label.width = 300
        self.remaining_enemies_label.pos_hint = {"right": 0.98}

        self.menu.size_hint = (None, None)
        self.menu.size = (500, 200)
        self.menu.pos_hint = {"right": 0.407}



########################################################################################################################        
    def init_environment(self):
        self.draw_grass_and_road()
        self.enemies = []
        self.add_images()
        self.draw_truck()

    def schedule_tasks(self):
        Clock.schedule_interval(self.spawn_enemy, self.SPAWN_INTERVAL)
        Clock.schedule_interval(self.update_enemies, 1 / 60)
        Clock.schedule_interval(self.update_towers, 1 / 60)
        Clock.schedule_interval(self.shoot, 1)
        Clock.schedule_interval(self.move_bullets, 1 / 60)
        Clock.schedule_interval(self.update_animation, 1 / 6)

    def add_images(self):
        image_width = 180
        image_height = 160
        col_spacing = 30
        row_spacing = 10
        start_x = 180
        start_y = 220

        for row in range(5):
            for col in range(5):
                pos_x = start_x + col * (image_width + col_spacing)
                pos_y = start_y + row * (image_height + row_spacing)
                image = Image(
                    source="Picture/ruin_knight.png", size=(80, 80), pos=(pos_x, pos_y)
                )
                self.game_area.add_widget(image)

    def draw_truck(self):
        image_width = 180
        image_height = 180
        start_x = 0
        start_y = 140

        for row in range(5):
            for col in range(1):
                pos_x = start_x + col * (image_width)
                pos_y = start_y + row * (image_height)
                truck = Image(
                    source="Picture/truck.png", size=(150, 150), pos=(pos_x, pos_y)
                )
                self.game_area.add_widget(truck)

    def move_truck(self):
        truck = None
        for child in self.game_area.children:
            if isinstance(child, Image) and child.source == "Picture/truck.png":
                truck = child
                break

            if truck.x > Window.width:
                self.game_area.remove_widget(truck)

    def check_truck_collision(self, enemy):
        for truck in self.game_area.children:
            if isinstance(truck, Image) and truck.source == "Picture/truck.png":
                if truck.collide_point(enemy.x, enemy.y):
                    self.remove_enemy_attack(enemy)
                    self.game_area.remove_widget(enemy)

                    self.collided_truck = truck
                    if not self.truck_movement:
                        self.truck_movement = Clock.schedule_interval(
                            self.move_truck_right_continuous, 0.1
                        )
                    enemy_collision_sound = SoundLoader.load('Sound/Bone_hit.mp3')
                    if enemy_collision_sound:
                        enemy_collision_sound.play()
                        Clock.schedule_once(lambda dt: self.stop_sound(enemy_collision_sound), 0.8)
                    return True
        return False

    def draw_grass_and_road(self):
        grass_texture = "Picture/grass.png"
        wall_texture = "Picture/wall.png"
        tile_width = Window.width // 7.3
        tile_height = Window.height // 8.2

        for i in range(14):
            for j in range(15):
                pos = (i * tile_width, j * tile_height)
                if j == 0:
                    if i == 0:
                        texture = "Picture/BL.png"
                    elif i == 13:
                        texture = "Picture/BR.png"
                    else:
                        texture = "Picture/BM.png"
                elif j == 1:
                    if i == 0:
                        texture = "Picture/TL.png"
                    elif i == 13:
                        texture = "Picture/TR.png"
                    else:
                        texture = "Picture/TM.png"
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
        if tower.source == "Picture/archer_tower1.png":
            bullet_image = "Picture/arrow.png"
            bullet_damage = 1
            bullet_distance = 1500
        elif tower.source == "Picture/knight_tower1.png":
            bullet_image = "Picture/sword.png"
            bullet_damage = 2
            bullet_distance = 500
        elif tower.source == "Picture/mage_tower1.png":
            bullet_image = "Picture/magic_power.png"
            bullet_damage = 3
            bullet_distance = 800

        elif tower.source == "Picture/archer_tower2.png":
            bullet_image = "Picture/arrow.png"
            bullet_damage = 2
            bullet_distance = 1500
        elif tower.source == "Picture/knight_tower2.png":
            bullet_image = "Picture/sword.png"
            bullet_damage = 4
            bullet_distance = 500
        elif tower.source == "Picture/mage_tower2.png":
            bullet_image = "Picture/magic_power.png"
            bullet_damage = 6
            bullet_distance = 800
        
        elif tower.source == "Picture/archer_tower3.png":
            bullet_image = "Picture/arrow.png"
            bullet_damage = 4
            bullet_distance = 1500
        elif tower.source == "Picture/knight_tower3.png":
            bullet_image = "Picture/sword.png"
            bullet_damage = 8
            bullet_distance = 500
        elif tower.source == "Picture/mage_tower3.png":
            bullet_image = "Picture/magic_power.png"
            bullet_damage = 12
            bullet_distance = 800

        bullet = Image(
            source=bullet_image,
            pos=(tower.x + tower.width, tower.y + tower.height / 2),
            size=(30, 30),
        )
        bullet.damage = bullet_damage
        bullet.distance = bullet_distance
        bullet.init_pos = (tower.x, tower.y)
        self.game_area.add_widget(bullet)
        self.bullets.append(bullet)

    def add_tower(self, image_source):
        if self.money >= self.TOWER_PRICES.get(image_source, 0):
            self.selected_tower = image_source

    def spawn_enemy(self, dt):
        if self.remaining_enemies == 0:
            self.current_wave += 1
            if self.current_wave <= len(self.WAVE_ENEMY_COUNTS):
                self.remaining_enemies = self.WAVE_ENEMY_COUNTS[self.current_wave - 1]
                self.WAVE_ENEMY_COUNTS.append(self.WAVE_ENEMY_COUNTS[-1] + 10)
                self.current_wave_label.text = f"Wave: {self.current_wave}"
                self.SPAWN_INTERVAL -= 0.5

        if self.remaining_enemies > 0:
            enemy_pos_y = random.randrange(1, 6) * (Window.height // 6)
            enemy = Image(
                source="Picture/s1.png",
                pos=(Window.width, enemy_pos_y),
                size=self.ENEMY_SIZE,
            )
            enemy.hp = 10
            enemy.atk = 5
            enemy.move_speed = 1
            self.game_area.add_widget(enemy)
            self.enemies.append(enemy)
            self.remaining_enemies -= 1
            self.update_remaining_enemies_label()

    def update_remaining_enemies_label(self):
        self.remaining_enemies_label.text = (
            f"Remaining Enemies: {self.remaining_enemies_in_wave()}"
        )

    def update_enemies(self, dt):
        enemies_to_remove = []
        for enemy in self.enemies:
            enemy.x -= enemy.move_speed
            if enemy.x <= 0:
                enemies_to_remove.append(enemy)
                if hasattr(enemy, "hp_label"):
                    self.game_area.remove_widget(enemy.hp_label)
                    del enemy.hp_label
                self.remove_enemy_attack(enemy)
                continue

            if self.check_enemy_in_front_of_tower(enemy):
                enemy.move_speed = 0
                continue
            else:
                enemy.move_speed = 1

            if self.check_truck_collision(enemy):
                continue

            for bullet in self.bullets:
                if bullet.collide_widget(enemy):
                    self.bullets.remove(bullet)
                    self.game_area.remove_widget(bullet)
                    enemy.hp -= bullet.damage
                    hit_sound = SoundLoader.load('Sound/Bone_hit.mp3')
                    if hit_sound:
                        hit_sound.volume = 0.1
                        hit_sound.play()
                        Clock.schedule_once(lambda dt: self.stop_sound(hit_sound), 0.8)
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
                    enemy.hp_label.pos = (label_x + 20, label_y)
                    enemy.hp_label.text = f"HP: {enemy.hp}"
            else:
                if hasattr(enemy, "hp_label"):
                    self.game_area.remove_widget(enemy.hp_label)
                    del enemy.hp_label

    def stop_sound(self, sound):
        sound.stop()

    def move_truck_right_continuous(self, dt):
        if self.collided_truck:
            truck_speed = 100
            self.collided_truck.x += truck_speed
        

    def check_enemy_in_front_of_tower(self, enemy):
        for tower in self.towers:
            if 40 > enemy.x - tower.x - tower.width / 2 > 30 and (
                56 > tower.y + tower.height / 3 - enemy.y > 14
            ):
                if not hasattr(enemy, "last_attack_time"):
                    enemy.last_attack_time = 0
                current_time = Clock.get_time()
                if current_time - enemy.last_attack_time > 1:
                    self.attack_tower(enemy, tower)
                    enemy.last_attack_time = current_time
                enemy.velocity = (0, 0)
                return True
        enemy.velocity = (-enemy.move_speed, 0)
        return False

    def attack_tower(self, enemy, tower):
        self.damage_tower(tower, enemy)

    def damage_tower(self, tower, enemy):
        if tower in self.towers:
            tower.hp -= enemy.atk
            if tower.hp <= 0:
                self.remove_tower(tower)
                self.remove_enemy_attack(enemy)
                return False
            else:
                if hasattr(tower, "hp_label"):
                    tower.hp_label.text = f"HP: {tower.hp}"
                return True

    def remove_tower(self, tower):
        if tower in self.towers:
            self.towers.remove(tower)
            self.game_area.remove_widget(tower)
            if hasattr(tower, "hp_label"):
                self.game_area.remove_widget(tower.hp_label)
                del tower.hp_label

    def remove_enemy_attack(self, enemy):
        if enemy in self.enemies:
            self.enemies.remove(enemy)
            self.game_area.remove_widget(enemy)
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
            if bullet.x > bullet.distance + bullet.init_pos[0]:
                self.to_remove.append(bullet)

        for item in self.to_remove:
            if item in self.bullets:
                self.bullets.remove(item)
                self.game_area.remove_widget(item)
        self.to_remove.clear()

    def find_images_at_position(self, x, y):
        images_at_position = []
        for child in self.game_area.children:
            if isinstance(child, Image):
                if child.collide_point(x, y):
                    images_at_position.append(child.source)
        return images_at_position[0]

    def on_touch_down(self, touch):
        if self.selected_tower:
            tower_height = 150
            tower_width = 100
            touch_pos_x, touch_pos_y = self.game_area.to_widget(*touch.pos)

            for existing_tower in self.towers:
                if existing_tower.collide_point(touch_pos_x, touch_pos_y):
                    current_tower = self.find_images_at_position(touch_pos_x,touch_pos_y).split('/')[1].split('.')[0].split('_')[1][-1]
                    new_tower = self.selected_tower.split('/')[1].split('.')[0].split('_')[1][-1]
                    current_tower = int(current_tower) ; new_tower = int(new_tower)
                    if type(current_tower) != str :
                        isSame = self.find_images_at_position(touch_pos_x,touch_pos_y).split('/')[1].split('_')[0] == self.selected_tower.split('/')[1].split('_')[0]
                        if int(new_tower) - int(current_tower) == 1 and isSame:
                            self.remove_tower(existing_tower)
                            for child in self.game_area.children:
                                if (
                                    isinstance(child, Image)
                                    and child.source == "Picture/ruin_knight.png"
                                ):
                                    if child.collide_point(touch_pos_x, touch_pos_y):
                                        tower = TowerImage(
                                            source=self.selected_tower,
                                            pos=(
                                                child.x + (child.width - tower_width) / 2,
                                                child.y + (child.height - tower_height) / 2,
                                            ),
                                            size=(tower_width, tower_height),
                                        )
                                        if tower.source == "Picture/archer_tower2.png":
                                            tower.hp = 140
                                        if tower.source == "Picture/knight_tower2.png":
                                            tower.hp = 200
                                        if tower.source == "Picture/mage_tower2.png":
                                            tower.hp = 100
                                        if tower.source == "Picture/archer_tower3.png":
                                            tower.hp = 280
                                        if tower.source == "Picture/knight_tower3.png":
                                            tower.hp = 400
                                        if tower.source == "Picture/mage_tower3.png":
                                            tower.hp = 200

                                        self.game_area.add_widget(tower)
                                        self.towers.append(tower)

                                        self.selected_tower = None
                                        return True
                    return True
                
            for child in self.game_area.children:
                if (
                    isinstance(child, Image)
                    and child.source == "Picture/ruin_knight.png" and self.selected_tower.split('_')[1] == "tower1.png"
                ):
                    if child.collide_point(touch_pos_x, touch_pos_y):
                        tower = TowerImage(
                            source=self.selected_tower,
                            pos=(
                                child.x + (child.width - tower_width) / 2,
                                child.y + (child.height - tower_height) / 2,
                            ),
                            size=(tower_width, tower_height),
                        )
                        if tower.source == "Picture/archer_tower1.png":
                            tower.hp = 70
                        if tower.source == "Picture/knight_tower1.png":
                            tower.hp = 100
                        if tower.source == "Picture/mage_tower1.png":
                            tower.hp = 50

                        self.game_area.add_widget(tower)
                        self.towers.append(tower)

                        self.selected_tower = None
                        return True
        return super().on_touch_down(touch)


    def remaining_enemies_in_wave(self):
        return self.remaining_enemies


    def update_towers(self, dt):
        for tower in self.towers:
            if hasattr(tower, "hp") and tower.hp > 0: 
                label_x = tower.x + (tower.width - 50) / 2
                label_y = tower.y

                if not hasattr(tower, "hp_label"):
                    tower.hp_label = Label(
                        text=f"HP: {tower.hp}",
                        pos=(label_x, label_y),
                        size=(50, 20),
                        color=(1, 1, 1, 1),
                        font_size=18,
                        bold=True,
                    )
                    self.game_area.add_widget(tower.hp_label)
                else:
                    tower.hp_label.pos = (label_x, label_y + tower.height)
                    tower.hp_label.text = f"HP: {tower.hp}"
            else:
                if hasattr(tower, "hp_label"):
                    self.game_area.remove_widget(tower.hp_label)
                    del tower.hp_label
                    self.towers.remove(tower)  # ลบป้อมที่มี hp น้อยกว่าหรือเท่ากับ 0
                    self.game_area.remove_widget(tower)


    def remaining_enemies_in_wave(self):
        return self.remaining_enemies
class TitleScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)


        self.background = Image(source="Picture/Bg_startgame.png", allow_stretch=True, keep_ratio=False)
        self.add_widget(self.background)


        self.layout = BoxLayout(orientation="vertical", padding=(50, 0))
        self.add_widget(self.layout)

      
        self.title_label = Label(
            text="Tower Defense Game of truck-san",
            size_hint=(1, 0.7),
            font_size=100,
            bold=True,
            color=(0, 0, 0, 1) 
        )
        self.layout.add_widget(self.title_label)

        self.start_button = Button(
            # text="Start Game",
        size_hint=(0.4, 0.4),
        size=(1000, 1000),
        font_size=30,
        background_normal="Picture/start_button.png", 
        pos_hint={"center_x": 0.5}
        )
        self.start_button.bind(on_press=self.start_game)
        self.layout.add_widget(self.start_button)

    def start_game(self, instance):
        self.manager.current = "game"

class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.game_widget = GameWidget()
        self.add_widget(self.game_widget)


class TowerDefenseApp(App):
    def build(self):
        Window.fullscreen = "auto"
        self.screen_manager = ScreenManager()
        self.title_screen = TitleScreen(name="title")
        self.game_screen = GameScreen(name="game")
        self.screen_manager.add_widget(self.title_screen)
        self.screen_manager.add_widget(self.game_screen)
        return self.screen_manager
class MyApp(App):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_music = SoundLoader.load('Sound/BGM1.mp3')
        if self.background_music:
            self.background_music.loop = True
            self.background_music.volume = 0.02

    def build(self):
        Window.fullscreen = "auto"
        game_widget = GameWidget()
        if self.background_music:
            self.background_music.play()
        return game_widget

    def on_stop(self):
        if self.background_music:
            self.background_music.stop()


if __name__ == "__main__":
    TowerDefenseApp().run()
