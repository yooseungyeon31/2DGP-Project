from pico2d import *
import random
import gameworld
from zombie import Zombie

# 충돌판정
def collide(a,b):
    left_a, bottom_a, right_a, top_a = a
    left_b, bottom_b, right_b, top_b = b

    if left_a > right_b: return False
    if right_a < left_b: return False
    if top_a < bottom_b: return False
    if bottom_a > top_b: return False

    return True

class Background:
    def __init__(self):
        self.image = load_image('background1.png')
        self.width = get_canvas_width()
        self.height = get_canvas_height()

        # 배경 축소 비율 (1/2로 축소)
        self.bg_width = self.image.w*4
        self.bg_height = self.image.h*4

        self.scroll_speed_ratio=0.3 # 배경 스크롤 속도 비율

    def draw(self,scroll_x=0):
        slow_scroll_x = int(scroll_x * self.scroll_speed_ratio)

        # 배경을 한 줄로만 이어서 출력
        for x in range(-slow_scroll_x % self.bg_width - self.bg_width,
                       get_canvas_width(),
                       self.bg_width):
            self.image.clip_draw_to_origin(
                0, 0, self.image.w, self.image.h,
                x, self.height - self.bg_height + 50,
                self.bg_width, self.bg_height
            )


class Tile:
    image = None

    def __init__(self, x, y, size):
        if Tile.image is None:
            Tile.image = load_image('tile1.png')
        self.x = x
        self.y = y
        self.size = size  # 타일 크기

    def draw(self, scroll_x=0):
        screen_x = self.x - scroll_x
       # 왼쪽 아래 기준으로 정확히 이어짐
        Tile.image.clip_draw_to_origin(0, 0, Tile.image.w, Tile.image.h,
                                       screen_x, self.y, self.size, self.size)


class Stage1:
    def __init__(self):
        self.background = Background()
        self.tiles = []

        tile_size = 250  # 타일 크기
        for i in range(0, 3000, tile_size):
            self.tiles.append(Tile(i, 0, tile_size))

        #스크롤 위치
        self.scroll_x = 0
        self.max_scroll_x = 3000 - get_canvas_width()

        #좀비 관련
        self.last_spawn_time = get_time()
        self.spawn_interval = 1.0
        self.zombie_count = 0
        self.max_zombies = 10
        self.player = None
        self.zombies = []

    def set_player(self, player):
        self.player = player

    def update(self):

        if self.player:
            #플레이어의 x좌표를 화면의 특정 위치
            scroll_lock_x = 400
            self.player.x = scroll_lock_x


            if self.player.dir_x > 0:  # 오른쪽으로 이동
                if self.scroll_x < self.max_scroll_x:
                    self.scroll_x += self.player.speed
            elif self.player.dir_x < 0:  # 왼쪽으로 이동
                if self.scroll_x > 0:
                    self.scroll_x -= self.player.speed

            # 스크롤 값 범위 고정
            self.scroll_x = max(0, min(self.scroll_x, self.max_scroll_x))

            #Y축 이동은 스크롤이 없으므로 플레이어의 y좌표를 직접 변경
            self.player.y += self.player.dir_y * self.player.speed

            # Y축 캔버스 이탈 방지
            self.player.y = max(150, min(self.player.y, 600))

        # 충돌 처리 로직
        if self.player and self.player.cur_state == self.player.attack:
            player_attack_box = self.player.get_attack_bb()

        #     좀비 순회 충돌 검사
            for zombie in self.zombies[:]:
                zombie_body_box = zombie.get_bb()

                if collide(player_attack_box, zombie_body_box):
                    zombie.die()

        #일정 간격으로 좀비 스폰
        if self.zombie_count < self.max_zombies and get_time() - self.last_spawn_time > self.spawn_interval:

            spawn_world_x = (get_canvas_width() - 100) + self.scroll_x + random.randint(0, 100)
            start_y = random.randint(150, 300)


            zombie = Zombie(spawn_world_x, start_y, self)
            gameworld.add_object(zombie, 1)
            self.zombies.append(zombie)
            self.zombie_count += 1
            self.last_spawn_time = get_time()

    def draw(self):
        self.background.draw(self.scroll_x)
        for tile in self.tiles:
            tile.draw(self.scroll_x)


