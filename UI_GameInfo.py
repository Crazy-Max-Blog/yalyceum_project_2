import arcade

from arcade.gui import UIBoxLayout, UILabel, UIManager


class UI_GameInfo(UIManager):
    def __init__(self):
        super().__init__()

        self.enable()

        self.ui_box = self.add(UIBoxLayout(x=10, vertical=True, space_between=10))

        self.ui_coins = self.ui_box.add(
            UILabel(text="Coins: 0", font_size=20, text_color=arcade.color.BLACK)
        )

        self.ui_time = self.ui_box.add(
            UILabel(text="Time: 00:00", font_size=20, text_color=arcade.color.BLACK)
        )

    @property
    def coins(self):
        return int(self.ui_coins.text.split(": ")[1])

    @coins.setter
    def coins(self, value):
        self.ui_coins.text = f"Coins: {value}"

    @property
    def time(self):
        return int(self.ui_time.text.split(": ")[1])

    @time.setter
    def time(self, value):
        self.ui_time.text = "Time: " + "{:02}:{:02}".format(*divmod(value, 60))

    def draw(self):
        self.camera.use()

        arcade.draw_rect_filled(
            arcade.XYWH(0, 0, 150, 75, arcade.types.AnchorPoint.BOTTOM_LEFT), arcade.types.Color(255, 255, 255, 100)
        )

        return super().draw()
