import arcade

from startView import StartView

WINDOW_WIDTH = 640
WINDOW_HEIGHT = 400
WINDOW_TITLE = "Game"


class Window(arcade.Window):
    def on_key_press(self, symbol, modifiers):
        if symbol == arcade.key.F11:
            self.set_fullscreen(fullscreen=not self.fullscreen)
        return super().on_key_press(symbol, modifiers)


def main():
    window = Window(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE, resizable=True)

    window.show_view(StartView())
    window.run()


if __name__ == "__main__":
    main()
