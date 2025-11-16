from pico2d import *
import random
import gameworld
from zombie import Zombie, ZombieState
from pill import LifePill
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
    # ... (수정 없음) ...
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

        # ⭐️ [추가] 클리어 상태 플래그
        self.stage_cleared = False
        self.clear_time = 0.0  # 클리어한 시간을 기록

    def set_player(self, player):
        self.player = player

    def report_death(self, zombie=None):
        # ⭐️ [수정] 좀비가 죽어도, 스테이지가 클리어된 상태면 코인 드랍 안 함
        if self.stage_cleared:
            self.zombies_defeated_count += 1
            print(f"클리어 후 처치: {self.zombies_defeated_count} / {self.total_zombies_required}")
            return

        if self.zombies_defeated_count in self.drop_indices:
            coin = LifePill(zombie.world_x, zombie.world_y, self)
            gameworld.add_object(coin, 1)
            self.life_pills.append(coin)
            print(f"{self.zombies_defeated_count + 1}번째 좀비, 코인 드랍!")

        self.zombies_defeated_count += 1
        print(f"처치: {self.zombies_defeated_count} / {self.total_zombies_required}")

    def update(self):
        if self.player:
            # ... (플레이어 이동/스크롤/Y축 제한 코드는 수정 없음) ...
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
            self.player.y = max(150, min(self.player.y, 600))
            # (Y축 이동 코드가 두 번 중복되어 있었는데, 하나는 지워도 됩니다.
            # 지금은 그냥 두어도 큰 문제는 없습니다.)

        # 1. 플레이어 공격 <-> 좀비 (수정 없음)
        if self.player and self.player.cur_state == self.player.attack:
            player_attack_box = self.player.get_attack_bb()
            for zombie in self.zombies[:]:
                zombie_body_box = zombie.get_bb()
                if collide(player_attack_box, zombie_body_box):
                    zombie.die()

        # 2. 좀비가 플레이어와 부딪혔는지 검사 (수정 없음)
        invincibility_duration = 1.0
        if self.player and self.player.hp > 0 and \
                (get_time() - self.player.last_hit_time > invincibility_duration):
            player_body_box = self.player.get_bb()
            for zombie in self.zombies:
                if zombie.cur_state != ZombieState.DYING:
                    zombie_body_box = zombie.get_bb()
                    if collide(player_body_box, zombie_body_box):
                        self.player.get_hit()
                        break

        # 3. ⭐️ [수정] 플레이어 몸 <-> 알약 (들여쓰기 수정!)
        # (이전 코드는 좀비 루프 안에 있어서 비효율적이었습니다)
        if self.player and self.player.hp > 0:
            player_body_box = self.player.get_bb()
            for pill in self.life_pills[:]:
                if collide(player_body_box, pill.get_bb()):
                    self.player.collect_life_pill()
                    self.life_pills.remove(pill)
                    gameworld.remove_object(pill)
                    break  # 알약은 한 번에 하나만 먹기

        # ⭐️ [수정] 좀비 스폰 (스테이지 클리어 시 스폰 중지)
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

        # ⭐️ [수정] 스테이지 클리어 로직 (5초 지연)

        # 1. "클리어했는지" 감지
        if self.zombies_defeated_count == self.total_zombies_required and not self.stage_cleared:
            print("===== STAGE CLEAR!=====")
            self.stage_cleared = True  # 1. 플래그를 켠다
            self.clear_time = get_time()  # 2. 현재 시간을 기록한다

        # 2. "클리어했다면" 5초 후에 모드를 변경
        if self.stage_cleared:
            if get_time() - self.clear_time > 5.0:
                print("5초가 지나 타이틀 화면으로 이동합니다...")
                game_framework.change_mode(title_mode)
                self.stage_cleared = False  # (리셋)
                self.zombies_defeated_count = -1  # (다시 실행 안 되게)

    def draw(self):
        self.background.draw(self.scroll_x)
        for tile in self.tiles:
            tile.draw(self.scroll_x)