from pico2d import *

class Background:
    def __init__(self):
        self.image = load_image('background1.png')
        self.width = get_canvas_width()
        self.height = get_canvas_height()

        # 배경 축소 비율 (1/2로 축소)
        self.bg_width = self.image.w * 2
        self.bg_height = self.image.h * 2

    def draw(self):
        # 배경을 한 줄로만 이어서 출력
        for x in range(0, self.width, self.bg_width):
            self.image.clip_draw_to_origin(
                0, 0, self.image.w, self.image.h,
                x, 0, self.bg_width, self.bg_height
            )


class Tile:
    image = None

    def __init__(self, x, y, size):
        if Tile.image is None:
            Tile.image = load_image('tile1.png')
        self.x = x
        self.y = y
        self.size = size  # 타일 크기 (한 변의 길이)

    def draw(self):
        # draw_to_origin → 왼쪽 아래 기준으로 정확히 이어짐
        Tile.image.clip_draw_to_origin(0, 0, Tile.image.w, Tile.image.h,
                                       self.x, self.y, self.size, self.size)


class Stage1:
    def __init__(self):
        self.background = Background()
        self.tiles = []

        tile_size = 320  # 타일 크기
        # 타일들을 이어붙이기 (왼쪽 기준)
        for i in range(0, 1280, tile_size):
            self.tiles.append(Tile(i, 0, tile_size))

    def draw(self):
        self.background.draw()
        for tile in self.tiles:
            tile.draw()

    def update(self):
        pass
