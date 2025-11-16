from pico2d import *
import random
import gameworld
from zombie import Zombie, ZombieState
from pill import LifePill
import game_framework
import title_mode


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
        self.spawn_interval = 1.0  # 스폰 간격은 1초
        self.zombie_count = 0  # 1. 현재 화면에 있는 좀비 수
        self.max_zombies = 10  # 2. 화면에 동시에 있을 수 있는 최대 좀비 수
        self.player = None
        self.zombies = []
        self.life_pills = []

        self.total_spawned_count = 0  # 3. 지금까지 스폰된 좀비 수
        self.total_zombies_required = 30  # 4. 목표 스폰 수
        self.zombies_defeated_count = 0  # 5. 총 처치한 좀비 수
        self.drop_indices = random.sample(range(self.total_zombies_required), 7)


    def set_player(self, player):
        self.player = player

    def report_death(self, zombie=None):
        if self.zombies_defeated_count in self.drop_indices:
            # 좀비가 죽은 위치에 코인 생성
            coin = LifePill(zombie.world_x, zombie.world_y, self)
            gameworld.add_object(coin, 1)
            self.life_pills.append(coin)
            print(f"{self.zombies_defeated_count + 1}번째 좀비, 코인 드랍!")

        self.zombies_defeated_count += 1  #처치 카운트를 여기서 올립니다.
        print(f"처치: {self.zombies_defeated_count} / {self.total_zombies_required}")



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
            self.scroll_x = max(0, min(self.scroll_x, self.max_scroll_x))
            self.player.y += self.player.dir_y * self.player.speed
            self.player.y = max(150, min(self.player.y, 600))

            # 스크롤 값 범위 고정
            self.scroll_x = max(0, min(self.scroll_x, self.max_scroll_x))

            #Y축 이동은 스크롤이 없으므로 플레이어의 y좌표를 직접 변경
            self.player.y += self.player.dir_y * self.player.speed

            # Y축 캔버스 이탈 방지
            self.player.y = max(150, min(self.player.y, 600))

        # 충돌 처리 로직
        if self.player and self.player.cur_state == self.player.attack:
            player_attack_box = self.player.get_attack_bb()
            for zombie in self.zombies[:]:
                zombie_body_box = zombie.get_bb()
                if collide(player_attack_box, zombie_body_box):
                    zombie.die()

        # 2. 좀비가 플레이어와 부딪혔는지 검사
        invincibility_duration = 1.0  # 1초 무적 시간

        if self.player and self.player.hp > 0 and \
                (get_time() - self.player.last_hit_time > invincibility_duration):

            player_body_box = self.player.get_bb()  # 플레이어 몸통 박스

            for zombie in self.zombies:
                # 살아있는 좀비만 충돌 검사
                if zombie.cur_state != ZombieState.DYING:
                    zombie_body_box = zombie.get_bb()

                    if collide(player_body_box, zombie_body_box):
                        # 부딪혔다면 플레이어 피격 함수 호출
                        self.player.get_hit()
                        # 한 대 맞으면 이번 프레임의 충돌 검사는 중지
                        break
                # 플레이어 몸 <-> 코인
                if self.player and self.player.hp > 0:
                    player_body_box = self.player.get_bb()
                    for pill in self.life_pills[:]:  # (리스트 복사본 순회)
                        if collide(player_body_box, pill.get_bb()):
                            self.player.collect_life_pill()  # 1. 플레이어 주머니에 추가
                            self.life_pills.remove(pill)  # 2. 맵 목록에서 제거
                            gameworld.remove_object(pill)  # 3. 게임 월드에서 제거


        #일정 간격으로 좀비 스폰
        if self.total_spawned_count < self.total_zombies_required and \
                self.zombie_count < self.max_zombies and \
                get_time() - self.last_spawn_time > self.spawn_interval:
            spawn_world_x = (get_canvas_width() - 100) + self.scroll_x + random.randint(0, 100)
            start_y = random.randint(150, 300)

            zombie = Zombie(spawn_world_x, start_y, self)
            gameworld.add_object(zombie, 1)
            self.zombies.append(zombie)
            self.zombie_count += 1
            self.last_spawn_time = get_time()
            self.total_spawned_count += 1  #총 스폰 카운트 증가

        if self.zombies_defeated_count == self.total_zombies_required:
            print("===== STAGE CLEAR!=====")
            self.zombies_defeated_count = -1



    def draw(self):
        self.background.draw(self.scroll_x)
        for tile in self.tiles:
            tile.draw(self.scroll_x)


