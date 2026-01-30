import arcade

from arcade.gui import (
    UIAnchorLayout,
    UITextureButton,
    UIView,
    UIBoxLayout,
    UIManager,
    UIMessageBox,
    UIOnActionEvent,
)

from selectGameView import SelectGameView

import UI_textures


class StartView(UIView):
    def __init__(self):
        super().__init__()
        arcade.set_background_color(arcade.color.GRAY)

        center_layout = self.add_widget(UIAnchorLayout())
        vertical_layout = center_layout.add(
            UIBoxLayout(vertical=True, space_between=10)
        )

        start_button = vertical_layout.add(
            UITextureButton(
                text="New game",
                texture=UI_textures.RED_BUTTON_NORMAL,
                texture_hovered=UI_textures.RED_BUTTON_HOVER,
                texture_pressed=UI_textures.RED_BUTTON_PRESS,
            )
        )

        start_button.on_click = lambda event: self.window.show_view(
            SelectGameView(self)
        )

        #  TODO: Options (Sound, Resolution, Fullscreen...), Info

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
            msg_exit = self.ui.add(
                UIMessageBox(
                    width=300,
                    height=200,
                    title="",
                    buttons=("Ok", "Cancel"),
                    message_text="Do you want to exit the game?",
                ),
                layer=UIManager.OVERLAY_LAYER,
            )

            @msg_exit.event("on_action")
            def on_action(event: UIOnActionEvent):
                if event.action == "Ok":
                    arcade.exit()

    def on_show_view(self):
        super().on_show_view()
        self.window.set_size(self.window.width, self.window.height)
