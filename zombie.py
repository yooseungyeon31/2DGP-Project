from pico2d import *
import random
import gameworld


class ZombieState:
    IDLE = 0
    MOVING = 1
    HIT = 2
    DYING = 3


class Zombie:
    def __init__(self, x=None, y=None, stage=None):
        self.image = load_image('zombie1.png')
        self.die_image = load_image('zombie1dead.png')
        self.world_x = x if x is not None else random.randint(700, 900)
        self.world_y = y if y is not None else random.randint(100, 300)
        self.stage = stage
        self.frame = 0
        self.total_frames = 5
        self.frame_width = 264 // self.total_frames
        self.frame_height = 57
        self.scale = 3
        self.dir = -1
        self.facing = -1
        self.speed = 1
        self.frame_time = 0
        self.frame_delay = 0.3
        self.dead = False

        # 죽는 애니메이션 관련 변수
        self.cur_state = ZombieState.MOVING
        self.die_frame = 0
        self.die_total_frames = 4
        self.die_frame_w = self.die_image.w // self.die_total_frames
        self.die_frame_h = self.die_image.h
        self.die_frame_delay = 0.15
        self.die_start_time = 0.0

    def update(self):
        # 1. 죽는 중일 때 업데이트
        if self.cur_state == ZombieState.DYING:
            if get_time() - self.die_start_time >= self.die_frame_delay:
                self.die_frame += 1
                self.die_start_time = get_time()

                if self.die_frame >= self.die_total_frames:
                    if self.stage:
                        self.stage.report_death(self)

                    gameworld.remove_object(self)
                    if self.stage and self in self.stage.zombies:
                        self.stage.zombies.remove(self)
                        self.stage.zombie_count -= 1
            return

        # 2. 이미 죽은 상태
        if self.dead:
            return

        # 3. 추적 AI (플레이어 위치에 따라 방향 결정)
        if self.stage:
            screen_x = self.world_x - self.stage.scroll_x
            player_x = self.stage.player.x

            # 플레이어와의 거리 차이 계산
            dist = player_x - screen_x

            # 거리가 10픽셀 이내면 멈춤 (진동 방지)
            if abs(dist) < 10:
                self.dir = 0

            elif dist > 0:
                self.dir = 1
                self.facing = 1  # 바라보는 방향 갱신

            else:
                self.dir = -1
                self.facing = -1  # 바라보는 방향 갱신

        # 4. 이동 및 애니메이션
        self.world_x += self.dir * self.speed

        self.frame_time += 0.03
        if self.frame_time >= self.frame_delay:
            self.frame = (self.frame + 1) % self.total_frames
            self.frame_time = 0

    def draw(self):
        # 1. 죽는 모션 그리기
        if self.cur_state == ZombieState.DYING:
            if self.die_frame < self.die_total_frames:
                sx = self.die_frame * self.die_frame_w
                sy = 0
                draw_y = self.world_y - 20

                # 죽을 때도 방향에 맞춰서 반전 처리
                if self.dir == 1:
                    # 오른쪽 보고 죽을 때 (반전)
                    self.die_image.clip_composite_draw(sx, sy, self.die_frame_w, self.die_frame_h,
                                                       0, 'h', self.world_x - self.stage.scroll_x, draw_y,
                                                       self.die_frame_w * self.scale, self.die_frame_h * self.scale)
                else:
                    # 왼쪽 보고 죽을 때 (기존)
                    self.die_image.clip_draw(sx, sy, self.die_frame_w, self.die_frame_h,
                                             self.world_x - self.stage.scroll_x, draw_y,
                                             self.die_frame_w * self.scale, self.die_frame_h * self.scale)
            return

        # 2. 예외 처리
        if self.dead:
            return
        if self.stage is None:
            return

        # 3. 좌표 계산
        scroll_x = self.stage.scroll_x
        screen_x = self.world_x - scroll_x

        # 4. 방향에 따른 그리기
        if self.facing < 0:
            # 왼쪽(-1)을 보고 있을 때
            self.image.clip_draw(
                self.frame * self.frame_width, 0,
                self.frame_width, self.frame_height,
                screen_x, self.world_y,
                self.frame_width * self.scale, self.frame_height * self.scale
            )
        else:
            # 오른쪽(1)을 보고 있을 때
            self.image.clip_composite_draw(
                self.frame * self.frame_width, 0,
                self.frame_width, self.frame_height,
                0, 'h',
                screen_x, self.world_y,
                self.frame_width * self.scale, self.frame_height * self.scale
            )

        draw_rectangle(*self.get_bb())
    def get_bb(self):
        if self.cur_state == ZombieState.DYING:
            return 0, 0, 0, 0

        if self.stage is None:
            return (0, 0, 0, 0)

        scroll_x = self.stage.scroll_x
        screen_x = self.world_x - scroll_x

        full_w = (self.frame_width * self.scale)
        full_h = (self.frame_height * self.scale)

        padding_x_ratio = 0.80
        padding_y_ratio = 0.50

        box_width = full_w * (1.0 - padding_x_ratio)
        box_height = full_h * (1.0 - padding_y_ratio)

        half_w = box_width / 2
        half_h = box_height / 2

        return (screen_x - half_w, self.world_y - half_h,
                screen_x + half_w, self.world_y + half_h)

    def die(self):
        if self.dead or self.cur_state == ZombieState.DYING:
            return

        self.dead = True
        self.cur_state = ZombieState.DYING
        self.die_frame = 0
        self.die_start_time = get_time()