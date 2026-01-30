import arcade

from arcade.gui import UIView, UIAnchorLayout, UIBoxLayout, UITextureButton
import UI_textures

from gameView import LevelView


class SelectGameView(UIView):
    """Main application class."""

    def __init__(self, startView):
        super().__init__()
        self.startView = startView

        arcade.set_background_color(arcade.color.BLUE_GRAY)

        center_layout = self.add_widget(UIAnchorLayout())
        vertical_layout = center_layout.add(
            UIBoxLayout(vertical=True, space_between=10)
        )

        def addButton(i: tuple[str, str]):
            game_button = vertical_layout.add(
                UITextureButton(
                    text=i[0],
                    texture=UI_textures.RED_BUTTON_NORMAL,
                    texture_hovered=UI_textures.RED_BUTTON_HOVER,
                    texture_pressed=UI_textures.RED_BUTTON_PRESS,
                )
            )

            @game_button.event("on_click")
            def on_click(event):
                self.window.show_view(LevelView(self, i[1], 1, i[2]))

        # TODO: Add autoscanning folder "games"

        # (name, path, levels)
        for i in [("test", "games/test", 2), ("test1", "games/test1", 1)]:
            addButton(i)

        exit_button = vertical_layout.add(
            UITextureButton(
                text="Exit",
                texture=UI_textures.RED_BUTTON_NORMAL,
                texture_hovered=UI_textures.RED_BUTTON_HOVER,
                texture_pressed=UI_textures.RED_BUTTON_PRESS,
            )
        )

        @exit_button.event("on_click")
        def on_click(event):
            self.window.show_view(self.startView)

    def on_show_view(self):
        super().on_show_view()
        self.window.set_size(self.window.width, self.window.height)
