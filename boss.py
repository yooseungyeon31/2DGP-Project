# boss.py

from pico2d import *
import gameworld
import random


# from obstacle import Obstacle

class BossState:
    IDLE, ATTACK, DEAD = range(3)


# ---------------------------------------------------

class Boss:
    def __init__(self):
        # --- 기본 설정
        self.image = load_image('boss_attack.png')
        self.dead_image = load_image('boss_dead.png')
        self.x, self.y = 500, 400
        self.scale = 5
        self.frame_width = 152
        self.frame_height = 114
        self.animations = {
            BossState.IDLE: [(0, 0, self.frame_width, self.frame_height)],
            BossState.ATTACK: [
                (0, 0, self.frame_width, self.frame_height),
                (self.frame_width, 0, self.frame_width, self.frame_height),
                (self.frame_width * 2, 0, self.frame_width, self.frame_height)
            ]
        }
        self.cur_state = BossState.IDLE
        self.frame_index = 0
        self.frame_time = get_time()
        self.animation_speed = 0.1
        self.start_time = get_time()
        self.player = None
        self.move_speed = 2.0
        self.stage = None

        # 죽은 시간 기록용 변수
        self.dead_start_time = 0

        # --- 체력 관련 설정 ---
        self.max_hp = 18
        self.hp = self.max_hp


        self.hp_frame_image = load_image('boss_hp_frame.png')
        self.hp_red_bar_image = load_image('boss_hp.png')

        self.ui_scale = 0.7

        # 화면에 그려질 프레임 크기 설정
        self.frame_draw_w = int(self.hp_frame_image.w * self.ui_scale)
        self.frame_draw_h = int(self.hp_frame_image.h * self.ui_scale)

        self.bar_max_draw_w = int(self.frame_draw_w * 0.9)  # 프레임 너비의 90%
        self.bar_draw_h = int(self.frame_draw_h * 0.7)  # 프레임 높이의 70%

        # 프레임 중앙 대비 빨간색 바의 위치 오프셋
        self.bar_offset_x = 0
        self.bar_offset_y = 0

        # 체력바 UI의 화면 고정 Y 위치
        self.hp_bar_fixed_y = get_canvas_height() - 60

    def set_stage(self, stage):
        self.stage = stage

    def get_bb(self):

        if self.cur_state == BossState.DEAD:
            return -1000, -1000, -1000, -1000

        half_w = (self.frame_width * self.scale) / 2 - 340
        half_h = (self.frame_height * self.scale) / 2 - 180

        bb_offset_x = -30
        bb_offset_y = 0

        center_x = self.x + bb_offset_x
        center_y = self.y + bb_offset_y

        return center_x - half_w, center_y - half_h, center_x + half_w, center_y + half_h

    def get_hit(self):

        # 이미 죽어있으면 맞지 않음
        if self.cur_state == BossState.DEAD:
            return
        if self.hp > 0:
            self.hp -= 1
            # print(f"Boss Hit! HP: {self.hp}")
            if self.hp <= 0:
                self.die()

    def die(self):
        # 바로 삭제하지 않고 DEAD 상태로 변경
        if self.cur_state != BossState.DEAD:
            self.cur_state = BossState.DEAD
            self.dead_start_time = get_time()  # 죽은 시간 기록

    def change_state(self, new_state):
        if self.cur_state != new_state:
            self.cur_state = new_state
            self.frame_index = 0
            self.frame_time = get_time()

    def update(self):

        if self.cur_state == BossState.DEAD:
            # 죽은지 3초가 지나면 완전히 제거
            if get_time() - self.dead_start_time > 3.0:
                if self.stage:
                    self.stage.report_death()
                gameworld.remove_object(self)
            return

        if self.cur_state == BossState.IDLE and get_time() - self.start_time > 3.0:
            self.change_state(BossState.ATTACK)

        current_animation_frames = self.animations[self.cur_state]
        if get_time() - self.frame_time > self.animation_speed:
            self.frame_index = (self.frame_index + 1) % len(current_animation_frames)
            self.frame_time = get_time()

        if self.cur_state == BossState.ATTACK:
            if self.player:
                distance = self.player.x - self.x
                if distance > 10:
                    self.x += self.move_speed
                elif distance < -10:
                    self.x -= self.move_speed

            self.x = max(20, min(self.x, get_canvas_width() - 20))




    def draw_hp_bar(self):
        if self.hp < 0: return

        screen_width = get_canvas_width()

        frame_draw_x = screen_width // 2
        frame_draw_y = self.hp_bar_fixed_y

        # 회색 프레임 그리기
        self.hp_frame_image.draw(
            frame_draw_x, frame_draw_y,
            self.frame_draw_w, self.frame_draw_h
        )

        # 빨간색 바 그리기

        rate = self.hp / self.max_hp
        if rate < 0: rate = 0

        current_bar_draw_w = int(self.bar_max_draw_w * rate)

        if current_bar_draw_w > 0:
            bar_draw_x = (frame_draw_x - self.bar_max_draw_w / 2) + (current_bar_draw_w / 2) + self.bar_offset_x
            bar_draw_y = frame_draw_y + self.bar_offset_y

            self.hp_red_bar_image.draw(
                bar_draw_x, bar_draw_y,
                current_bar_draw_w, self.bar_draw_h
            )

    def draw(self):
        if self.cur_state == BossState.DEAD:

            self.dead_image.draw(self.x, self.y - 50, self.dead_image.w * self.scale, self.dead_image.h * self.scale)
        else:
            # 살아있을 때만 애니메이션과 HP바 그림
            x_offset, y_offset, w, h = self.animations[self.cur_state][self.frame_index]
            self.image.clip_draw(
                x_offset, y_offset, w, h,
                self.x, self.y,
                self.frame_width * self.scale, self.frame_height * self.scale
            )
            # draw_rectangle(*self.get_bb()) # 충돌박스 확인용
            self.draw_hp_bar()

    def set_player(self, player):
        self.player = player