import arcade

from pathlib import Path

import math

from pauseView import PauseView
from UI_GameInfo import UI_GameInfo
from victoryView import VictoryView

CAMERA_LERP = 0.15


def limit_value(value, min_value, max_value):
    return max(min(value, max_value), min_value)


V2D = 0
V3D = 1


class LevelView(arcade.View):
    def __init__(
        self, selectGameView: arcade.View, path, num_of_level, num_of_levels, view=V2D
    ):
        super().__init__()
        self.selectGameView = selectGameView

        self.num_of_level = num_of_level
        self.num_of_levels = num_of_levels

        arcade.set_background_color(arcade.color.DARK_GREEN)

        self.world_camera = arcade.camera.Camera2D()
        self.gui_camera = arcade.camera.Camera2D()

        self.player_list = arcade.SpriteList()

        self.path = Path(path)
        self.tile_map = arcade.load_tilemap(self.path / f"levels/{num_of_level}.tmx")

        self.wall_list = self.tile_map.sprite_lists["walls"]
        self.coin_list = self.tile_map.sprite_lists["coins"]
        self.exit_list = self.tile_map.sprite_lists["exit"]

        self.map_width = self.tile_map.width * self.tile_map.tile_width
        self.map_height = self.tile_map.height * self.tile_map.tile_height

        self.player = arcade.Sprite(
            "player.png",
            1,  # Scale
        )

        self.player.center_x = int(self.tile_map.tile_width * 1.5)
        self.player.center_y = int(self.tile_map.tile_height * 1.5)
        self.player_list.append(self.player)

        self.physics_engine = arcade.PhysicsEngineSimple(self.player, self.wall_list)

        self.keys_pressed = set()

        # GUI
        self.ui_info = UI_GameInfo()

        # Time
        self.time = 0

        # Настройки
        self.view = view
        self.move_speed = 5
        self.rotation_speed = 0.05

        # Настройки 2.5D
        self.fov = 90 / 180 * 3.1415
        self.max_distance = 100
        self.cell_size = 70

        # Загужаем слои карты двумерными списками

        layers = self.tile_map.tiled_map.layers
        layers_ids = {
            i.name: i.id - 1 for i in layers
        }  # Сопоставление имён слоёв к их номерам

        self.walls_map = self.tile_map.tiled_map.layers[layers_ids["walls"]].data[::-1]
        self.coins_map = self.tile_map.tiled_map.layers[layers_ids["coins"]].data[::-1]
        self.exit_map = self.tile_map.tiled_map.layers[layers_ids["exit"]].data[::-1]

        # Sound
        self.background_music = arcade.load_sound(":resources:/music/funkyrobot.mp3")
        self.backgound_music_player = self.background_music.play(loop=True, volume=0.5)

        self.coin_sound = arcade.load_sound(":resources:/sounds/coin2.wav")

        self.won_sound = arcade.load_sound(":resources:/sounds/upgrade1.wav")
    
    def on_show_view(self):
        self.backgound_music_player.play()
        super().on_show_view()
    
    def on_hide_view(self):
        self.backgound_music_player.pause()
        super().on_hide_view()

    def __del__(self):
        self.ui_info.disable()
        self.ui_info.remove_handlers()
        self.on_hide_view()
        for i in self.__dict__.values():
            del i

    def pause(self):
        self.window.show_view(PauseView(self, self.selectGameView))

    def on_key_press(self, key, modifiers):
        if key == arcade.key.ESCAPE:
            self.gui_camera.use()
            self.pause()
        if key == arcade.key.TAB:
            self.view = V3D if self.view == V2D else V2D
        self.keys_pressed.add(key)

    def on_key_release(self, key, modifiers):
        if key in self.keys_pressed:
            self.keys_pressed.remove(key)
        if key == arcade.key.UP or key == arcade.key.DOWN:
            self.player.change_y = 0
            self.player.change_x = 0

    def on_draw(self):
        self.clear()

        if self.view == V2D:
            self.world_camera.use()
            self.wall_list.draw()
            self.exit_list.draw()
            self.coin_list.draw()
            self.player_list.draw()
        else:
            self.gui_camera.use()
            self.draw_2_5d()

        self.ui_info.draw()

    def on_update(self, delta_time):
        self.physics_engine.update()

        if arcade.key.W in self.keys_pressed or arcade.key.UP in self.keys_pressed:
            self.player.change_x = math.sin(self.player.radians) * self.move_speed
            self.player.change_y = math.cos(self.player.radians) * self.move_speed
        elif arcade.key.S in self.keys_pressed or arcade.key.DOWN in self.keys_pressed:
            self.player.change_x = -math.sin(self.player.radians) * self.move_speed
            self.player.change_y = -math.cos(self.player.radians) * self.move_speed

        if arcade.key.A in self.keys_pressed or arcade.key.LEFT in self.keys_pressed:
            self.player.radians -= self.rotation_speed
        elif arcade.key.D in self.keys_pressed or arcade.key.RIGHT in self.keys_pressed:
            self.player.radians += self.rotation_speed

        position = (
            limit_value(
                self.player.center_x,
                self.window.width // 2,
                self.map_width - self.window.width // 2,
            ),
            limit_value(
                self.player.center_y,
                self.window.height // 2,
                self.map_height - self.window.height // 2,
            ),
        )

        self.world_camera.position = arcade.math.lerp_2d(
            self.world_camera.position,
            position,
            CAMERA_LERP,
        )

        # Time
        new_time = self.time + delta_time
        if int(self.time) < int(new_time):
            self.ui_info.time = int(self.time)
        self.time = new_time

        # Coins
        for coin in self.coin_list:
            coin: arcade.Sprite
            if arcade.check_for_collision(self.player, coin):
                self.ui_info.coins += 1
                self.coins_map[
                    int(
                        (coin.center_y - self.tile_map.tile_height // 2)
                        / self.tile_map.tile_height
                    )
                ][
                    int(
                        (coin.center_x - self.tile_map.tile_width // 2)
                        / self.tile_map.tile_width
                    )
                ] = 0
                coin.remove_from_sprite_lists()
                self.coin_sound.play()

        # Exit
        for exit in self.exit_list:
            if arcade.check_for_collision(self.player, exit):
                self.window.show_view(
                    VictoryView(
                        self.selectGameView,
                        self.path,
                        self.num_of_level,
                        self.num_of_levels,
                        self.ui_info.coins,
                        int(self.time),
                        LevelView,
                        self.view,
                    )
                )
                self.won_sound.play()
                self.__del__()

        return super().on_update(delta_time)

    def on_resize(self, width: int, height: int):
        super().on_resize(width, height)

        self.world_camera.match_window()
        self.gui_camera.match_window()
        self.ui_info.on_resize(width, height)

    def draw_2_5d(self):
        """2.5D вид (вид от первого лица)"""
        screen_width = self.window.width
        screen_height = self.window.height

        # Рисуем пол и потолок
        floor_height = screen_height // 2
        arcade.draw_rect_filled(
            arcade.XYWH(
                screen_width // 2,
                floor_height // 2,
                screen_width,
                floor_height,
            ),
            arcade.color.DARK_GRAY,
        )
        arcade.draw_rect_filled(
            arcade.XYWH(
                screen_width // 2,
                screen_height - floor_height // 2,
                screen_width,
                floor_height,
            ),
            arcade.color.DARK_SLATE_BLUE,
        )

        # Количество лучей для ray casting
        num_rays = screen_width // 5
        ray_angle_step = self.fov / num_rays

        # Начинаем с левого края поля зрения
        current_angle = self.player.radians - self.fov / 2

        for ray in range(num_rays):
            # Вычисляем вектор направления луча
            ray_dir_y = math.cos(current_angle)
            ray_dir_x = math.sin(current_angle)

            # Позиция для проверки столкновений
            ray_x = self.player.center_x
            ray_y = self.player.center_y

            # Длина луча
            distance = 0

            def draw_column(distance, ray, color):
                """Рисует вертикальную полоску стены"""

                # Ограничиваем максимальную дистанцию
                distance = min(distance, self.max_distance * self.cell_size)

                # Вычисляем высоту стены на экране
                wall_height = min(
                    screen_height, (self.cell_size * screen_height) / distance
                )

                # Цвет стены в зависимости от дистанции
                intensity = max(
                    0.3, 1.0 - distance / (self.max_distance * self.cell_size)
                )

                color = (
                    int(color[0] * intensity),
                    int(color[1] * intensity),
                    int(color[2] * intensity),
                    255 if len(color) == 3 else color[3],
                )

                strip_width = screen_width / num_rays
                strip_x = ray * strip_width

                arcade.draw_rect_filled(
                    arcade.XYWH(
                        strip_x + strip_width / 2,
                        screen_height / 2,
                        strip_width,
                        wall_height,
                    ),
                    color,
                )

            money_distance = 0
            exit_distance = 0

            # Проверяем столкновения с помощью DDA алгоритма
            while distance < self.max_distance * self.cell_size:
                ray_x += ray_dir_x
                ray_y += ray_dir_y
                distance += 1

                # Проверяем, попали ли в стену
                map_x = int(ray_x / self.cell_size)
                map_y = int(ray_y / self.cell_size)

                # Проверяем границы карты
                if (
                    map_x < 0
                    or map_y < 0
                    or map_y >= len(self.walls_map)
                    or map_x >= len(self.walls_map[0])
                ):
                    distance = self.max_distance * self.cell_size
                    break

                if self.walls_map[map_y][map_x] != 0:
                    # Корректируем дистанцию для изометрии
                    distance *= math.cos(current_angle - self.player.radians)
                    break

                if self.coins_map[map_y][map_x] != 0 and money_distance == 0:
                    # Корректируем дистанцию для изометрии
                    money_distance = distance * math.cos(
                        current_angle - self.player.radians
                    )

                if self.exit_map[map_y][map_x] != 0 and exit_distance == 0:
                    # Корректируем дистанцию для изометрии
                    exit_distance = distance * math.cos(
                        current_angle - self.player.radians
                    )

            draw_column(distance, ray, (100, 150, 255))
            if money_distance != 0:
                draw_column(money_distance, ray, (255, 255, 0, 100))
            if exit_distance != 0:
                draw_column(exit_distance, ray, (0, 255, 0, 100))

            # Переходим к следующему лучу
            current_angle += ray_angle_step