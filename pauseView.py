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

import UI_textures


class PauseView(UIView):
    def __init__(self, gameView: arcade.Window, selectGameView: arcade.Window):
        super().__init__()
        self.gameView = gameView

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

        start_button.on_click = lambda event: self.window.show_view(selectGameView)

        return_btn = vertical_layout.add(
            UITextureButton(
                text="Return to game",
                texture=UI_textures.RED_BUTTON_NORMAL,
                texture_hovered=UI_textures.RED_BUTTON_HOVER,
                texture_pressed=UI_textures.RED_BUTTON_PRESS,
            )
        )

        @return_btn.event("on_click")
        def on_click(event):
            self.window.show_view(self.gameView)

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

    def on_key_press(self, key, modifiers):
        if key == arcade.key.P or key == arcade.key.ESCAPE:
            self.window.show_view(self.gameView)

    def on_draw(self):
        self.gameView.on_draw()
        arcade.draw_rect_filled(
            arcade.types.XYWH(
                0,
                0,
                self.window.width,
                self.window.height,
                anchor=arcade.types.AnchorPoint.BOTTOM_LEFT,
            ),
            arcade.types.Color(255, 255, 255, 100),
        )
        self.ui.draw()

    def on_resize(self, width: int, height: int):
        self.gameView.on_resize(width, height)
