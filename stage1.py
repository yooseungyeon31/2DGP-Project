from pico2d import *

class Background:
    def __init__(self):
        self.image = load_image('background1.png')
        self.width = get_canvas_width()
        self.height = get_canvas_height()

    def draw(self):
        self.image.clip_draw_to_origin(0, 0, self.image.w, self.image.h,
                                       0, 0, self.width, self.height)


class Tile:
    image = None

    def __init__(self, x, y):
        if Tile.image is None:
            Tile.image = load_image('tile1.png')
        self.x = x
        self.y = y

    def draw(self):
        Tile.image.draw(self.x, self.y)

class Stage1:
    def __init__(self):
        self.background = Background()
        self.tiles = []
        # 화면 너비만큼 바닥 타일 생성
        for i in range(0, 1280, 64):
            self.tiles.append(Tile(i + 32, 32))

    def draw(self):
        self.background.draw()
        for tile in self.tiles:
            tile.draw()

    def update(self):
        pass
