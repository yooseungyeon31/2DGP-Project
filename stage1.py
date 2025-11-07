from pico2d import *
import random
import gameworld
from zombie import Zombie

class Background:
    def __init__(self):
        self.image = load_image('background1.png')
        self.width = get_canvas_width()
        self.height = get_canvas_height()

        # 배경 축소 비율 (1/2로 축소)
        self.bg_width = self.image.w*4
        self.bg_height = self.image.h*4

    def draw(self):
        # 배경을 한 줄로만 이어서 출력
        for x in range(0, self.width, self.bg_width):
            self.image.clip_draw_to_origin(
                0, 0, self.image.w, self.image.h,
                x, self.height - self.bg_height+50, self.bg_width, self.bg_height
            )


class Tile:
    image = None

    def __init__(self, x, y, size):
        if Tile.image is None:
            Tile.image = load_image('tile1.png')
        self.x = x
        self.y = y
        self.size = size  # 타일 크기

    def draw(self):
       # 왼쪽 아래 기준으로 정확히 이어짐
        Tile.image.clip_draw_to_origin(0, 0, Tile.image.w, Tile.image.h,
                                       self.x, self.y, self.size, self.size)


class Stage1:
    def __init__(self):
        self.background = Background()
        self.tiles = []

        tile_size = 250
        for i in range(0, 1280, tile_size):
            self.tiles.append(Tile(i, 0, tile_size))

        #좀비 관련
        self.last_spawn_time = get_time()
        self.spawn_interval = 1.0
        self.zombie_count = 0
        self.max_zombies = 10

    def update(self):
        #일정 간격으로 좀비 스폰
        if self.zombie_count < self.max_zombies and get_time() - self.last_spawn_time > self.spawn_interval:
            start_x = 900 + self.zombie_count * 50
            start_y = random.randint(150, 300)
            zombie = Zombie(start_x, start_y)
            gameworld.add_object(zombie, 1)
            self.zombie_count += 1
            self.last_spawn_time = get_time()

    def draw(self):
        self.background.draw()
        for tile in self.tiles:
            tile.draw()
