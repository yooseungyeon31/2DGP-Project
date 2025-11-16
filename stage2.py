from pico2d import *
import random
import gameworld
from boss import Boss
from pill import LifePill
import game_framework
import title_mode




# Stage 2용 타일 클래스
class Tile:
    image = None

    def __init__(self, x, y, size):
        if Tile.image is None:
            Tile.image = load_image('tile2.png')
        self.x = x
        self.y = y
        self.size = size

    def draw(self, scroll_x=0):
        screen_x = self.x
        Tile.image.clip_draw_to_origin(0, 0, Tile.image.w, Tile.image.h,
                                       screen_x, self.y, self.size, self.size)

    def update(self):
        pass


# -----------------------------------------------------------------

class Stage2:
    def __init__(self):

        self.tiles = []

        tile_size = 250
        for i in range(0, get_canvas_width() + tile_size, tile_size):
            self.tiles.append(Tile(i, 0, tile_size))

        self.scroll_x = 0
        self.max_scroll_x = 0
        self.player = None
        self.boss = None
        self.life_pills = []


        self.is_cleared = False

    def set_player(self, player):
        self.player = player

    def report_death(self, zombie=None):
        pass  # (임시)

    def update(self):
        if self.player:
            # (플레이어 이동 로직은 그대로 둬도 됩니다)
            self.player.x += self.player.dir_x * self.player.speed
            self.player.x = max(20, min(self.player.x, get_canvas_width() - 20))
            self.player.y += self.player.dir_y * self.player.speed
            self.player.y = max(150, min(self.player.y, 600))


    def cleanup(self):

        for p in self.life_pills:
            gameworld.remove_object(p)
        self.life_pills.clear()

    def draw(self):
         # self.background.draw(self.scroll_x)


        for tile in self.tiles:
            tile.draw(self.scroll_x)