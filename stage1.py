from pico2d import *
import random
import gameworld
from zombie import Zombie, ZombieState
from heart import HeartItem
import game_framework
import title_mode


# 충돌판정
def collide(a, b):
    left_a, bottom_a, right_a, top_a = a
    left_b, bottom_b, right_b, top_b = b

    if left_a > right_b: return False
    if right_a < left_b: return False
    if top_a < bottom_b: return False
    if bottom_a > top_b: return False

    return True


class Background:
    # ... (수정 없음) ...
    def __init__(self):
        self.image = load_image('background1.png')
        self.width = get_canvas_width()
        self.height = get_canvas_height()
        self.bg_width = self.image.w * 4
        self.bg_height = self.image.h * 4
        self.scroll_speed_ratio = 0.3

    def draw(self, scroll_x=0):
        slow_scroll_x = int(scroll_x * self.scroll_speed_ratio)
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
        self.size = size

    def draw(self, scroll_x=0):
        screen_x = self.x - scroll_x
        Tile.image.clip_draw_to_origin(0, 0, Tile.image.w, Tile.image.h,
                                       screen_x, self.y, self.size, self.size)


class Stage1:
    def __init__(self):
        self.background = Background()
        self.tiles = []

        tile_size = 250
        for i in range(0, 3000, tile_size):
            self.tiles.append(Tile(i, 0, tile_size))

        self.scroll_x = 0
        self.max_scroll_x = 3000 - get_canvas_width()

        # 좀비/알약 관련
        self.last_spawn_time = get_time()
        self.spawn_interval = 1.0
        self.zombie_count = 0
        self.max_zombies = 10
        self.player = None
        self.zombies = []
        self.life_pills = []

        self.total_spawned_count = 0
        self.total_zombies_required = 30
        self.zombies_defeated_count = 0
        self.drop_indices = random.sample(range(self.total_zombies_required), 7)

        #  클리어 상태 플래그
        self.stage_cleared = False
        self.clear_time = 0.0  # 클리어한 시간을 기록
        self.is_cleared = False # 스테이지 클리어 여부

        self.mission_finished = False  # 좀비는 다 잡았는데, 아직 대기 중인 상태
        self.completion_time = 0.0

    def set_player(self, player):
        self.player = player
        self.player.is_boss_stage = False
        self.player.stage = self

    def report_death(self, zombie=None):
        if self.stage_cleared:
            self.zombies_defeated_count += 1
            return

        if self.zombies_defeated_count in self.drop_indices:
            # [수정] HeartItem 생성
            heart = HeartItem(zombie.world_x, zombie.world_y, self)
            gameworld.add_object(heart, 1)
            self.life_pills.append(heart)
            print(f"체력(하트) 드랍!")

        self.zombies_defeated_count += 1
        print(f"처치: {self.zombies_defeated_count} / {self.total_zombies_required}")


    def update(self):
        if self.player:

            scroll_lock_x = 400
            self.player.x = scroll_lock_x
            if self.player.dir_x > 0:
                if self.scroll_x < self.max_scroll_x:
                    self.scroll_x += self.player.speed
            elif self.player.dir_x < 0:
                if self.scroll_x > 0:
                    self.scroll_x -= self.player.speed
            self.scroll_x = max(0, min(self.scroll_x, self.max_scroll_x))
            self.player.y += self.player.dir_y * self.player.speed
            min_y = 80
            max_y = 270

            self.player.y = max(min_y, min(self.player.y, max_y))


        # 1. 플레이어 공격 <-> 좀비
        if self.player and self.player.cur_state == self.player.attack:
            player_attack_box = self.player.get_attack_bb()
            for zombie in self.zombies[:]:
                zombie_body_box = zombie.get_bb()
                if collide(player_attack_box, zombie_body_box):
                    zombie.die()



        # 3. 플레이어 몸 <-> 알약

        if self.player:
            player_body_box = self.player.get_bb()
            for heart in self.life_pills[:]:
                if collide(player_body_box, heart.get_bb()):
                    self.player.collect_heart()
                    self.life_pills.remove(heart)
                    gameworld.remove_object(heart)
                    break  # 알약은 한 번에 하나만 먹기

        # 좀비 스폰 로직
        if not self.stage_cleared and \
                self.total_spawned_count < self.total_zombies_required and \
                self.zombie_count < self.max_zombies and \
                get_time() - self.last_spawn_time > self.spawn_interval:
            spawn_world_x = (get_canvas_width() - 100) + self.scroll_x + random.randint(0, 100)
            start_y = random.randint(150, 300)

            zombie = Zombie(spawn_world_x, start_y, self)
            gameworld.add_object(zombie, 1)
            self.zombies.append(zombie)
            self.zombie_count += 1
            self.last_spawn_time = get_time()
            self.total_spawned_count += 1
            print(f"스폰: {self.total_spawned_count} / {self.total_zombies_required}")  # (테스트용 출력)

        #스테이지 클리어 로직
            #좀비 처치 목표 달성 시점 체크
        if not self.mission_finished and self.zombies_defeated_count >= self.total_zombies_required:
            print("목표 달성! 아이템 획득 시간 3초 대기...")
            self.mission_finished = True  # 목표 달성 플래그 켜기
            self.completion_time = get_time()  # 달성 시각 기록
            self.stage_cleared = True  # 스폰 중지

            #목표 달성 후 3초가 지났는지 체크
        if self.mission_finished and not self.is_cleared:
            if get_time() - self.completion_time > 3.0:  # 3초 경과
                print("3초 경과 -> 클리어 창 띄우기!")
                self.is_cleared = True  # 이제 play_mode로 넘어가도록 신호 보냄


    def cleanup(self):
        for z in self.zombies:
            gameworld.remove_object(z)
        for p in self.life_pills:
            gameworld.remove_object(p)
        self.zombies.clear()
        self.life_pills.clear()

    def draw(self):
        self.background.draw(self.scroll_x)
        for tile in self.tiles:
            tile.draw(self.scroll_x)