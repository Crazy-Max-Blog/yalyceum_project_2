import arcade

from arcade.gui import UIBoxLayout, UILabel, UIView, UIAnchorLayout


class VictoryView(UIView):
    def __init__(
        self,
        selectGameView: arcade.View,
        path,
        num_of_level,
        num_of_levels,
        coins,
        time,
        LevelView,
        view,
    ):
        super().__init__()
        self.selectGameView = selectGameView
        self.path = path
        self.num_of_level = num_of_level
        self.num_of_levels = num_of_levels
        self.coins = coins
        self.time = time
        self.view = view

        self.LevelView = LevelView

        self.won_game = self.num_of_level == self.num_of_levels

        center_layout = self.add_widget(UIAnchorLayout())
        vertical_layout = center_layout.add(
            UIBoxLayout(vertical=True, space_between=10)
        )

        vertical_layout.add(
            UILabel(
                text=f"You won the {'level' if not self.won_game else 'game!'}",
                font_size=20,
                text_color=arcade.color.BLACK,
            )
        )

        vertical_layout.add(
            UILabel(
                text=f"You collected {self.coins} coins",
                font_size=20,
                text_color=arcade.color.BLACK,
            )
        )

        vertical_layout.add(
            UILabel(
                text="Used time: " + "{:02}:{:02}".format(*divmod(self.time, 60)),
                font_size=20,
                text_color=arcade.color.BLACK,
            )
        )

        vertical_layout.add(
            UILabel(
                text=f"You are on level {self.num_of_level} of {self.num_of_levels}",
                font_size=20,
                text_color=arcade.color.BLACK,
            )
        )

        vertical_layout.add(
            UILabel(
                text=f"Press any key to {'continue' if not self.won_game else 'select the game'}",
                font_size=20,
                text_color=arcade.color.BLACK,
            )
        )

    def on_key_press(self, symbol, modifiers):
        if self.num_of_level + 1 <= self.num_of_levels:
            self.window.show_view(
                self.LevelView(
                    self.selectGameView,
                    self.path,
                    self.num_of_level + 1,
                    self.num_of_levels,
                    self.view,
                )
            )
        else:
            self.window.show_view(self.selectGameView)
        return super().on_key_press(symbol, modifiers)
