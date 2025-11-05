from pico2d import*

class Background:
    def __init__(self):
        self.image = load_image('background1.png')
        self.width = get_canvas_width()
        self.height = get_canvas_height()

    def draw(self):
        self.image.draw(self.width // 2, self.height // 2)

    def update(self):
        pass