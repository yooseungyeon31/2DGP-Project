from pico2d import *

class Idle:
    def __init__(self, player):
        self.player = player

    def enter(self):
        pass

    def exit(self):
        pass

    def do(self):
        pass

    def draw(self):
        pass
# ---------------------------------------------------
class Player:
    def __init__(self):
        self.x, self.y = 400, 200
        self.speed = 5
        self.dir =0
        self.facing=1
        self.scale = 2.0


        # 이미지 로드
        self.move_image = load_image('player_move.png')
        self.idle_image = load_image('player_idle.png')
        self.attack_image = load_image('player_attack1.png')

        #스프라이트 시트 정의
        self.move_cols, self.move_rows = 6, 2
        self.idle_cols, self.idle_rows = 4, 1
        self.attack_cols, self.attack_rows = 6, 1

        # 각 이미지별 프레임 크기 계산
        # move
        self.move_frame_w = self.move_image.w // self.move_cols
        self.move_frame_h = self.move_image.h // self.move_rows
        self.move_total_frames = self.move_cols * self.move_rows

        # idle
        self.idle_frame_w = self.idle_image.w // self.idle_cols
        self.idle_frame_h = self.idle_image.h // self.idle_rows
        self.idle_total_frames = self.idle_cols * self.idle_rows

        # attack
        self.attack_frame_w = self.attack_image.w // self.attack_cols
        self.attack_frame_h = self.attack_image.h // self.attack_rows
        self.attack_total_frames = self.attack_cols * self.attack_rows


        #프레임 전환 속도
        self.move_frame_delay = 0.05
        self.idle_frame_delay = 0.15
        self.attack_frame_delay = 0.08

        self.frame =0
        self.frame_time = get_time()

    def update(self):
        pass

    def draw(self):
        pass

    def change_state(self, new_state):
        pass







