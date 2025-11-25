from pico2d import *
import gameworld
import random
from obstacle import Obstacle


class BossState:
    IDLE, ATTACK = range(2)


# ---------------------------------------------------

class Boss:
    def __init__(self):
        self.image = load_image('boss_attack.png')

        self.x, self.y = 500, 400
        self.scale = 4
        self.frame_width = 152
        self.frame_height = 114

        # 애니메이션 프레임 정보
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

        # [수정] 최대 체력 변수 추가 (비율 계산용)
        self.max_hp = 20
        self.hp = self.max_hp
        self.stage = None

        self.start_time = get_time()
        self.player = None
        self.move_speed = 2.0

        # [체력바 이미지 로드]
        self.hp_bar_frame_image = load_image('boss_hp_bar_frame.png')  # 612x408
        self.hp_bar_fill_image = load_image('boss_hp_bar_fill.png')  # 417x52

        # [설정] 화면에 보여질 크기 조정 (이미지가 너무 커서 축소함)
        # 프레임(612x408) -> 화면에서는 약 절반 크기로 (300x200)
        self.ui_scale = 0.5
        self.frame_draw_w = int(612 * self.ui_scale)
        self.frame_draw_h = int(408 * self.ui_scale)

        # 초록색 바(417x52) -> 화면 크기
        self.fill_max_w = int(417 * self.ui_scale)
        self.fill_h = int(52 * self.ui_scale)

        # 초록색 바의 원본 이미지 크기
        self.fill_src_w = 417
        self.fill_src_h = 52

        # 위치 보정 (보스 머리 위)
        self.hp_bar_y_offset = 150

    def set_stage(self, stage):
        self.stage = stage

    def get_bb(self):
        half_w = (self.frame_width * self.scale) / 2 - 80  # 박스 크기 미세 조정
        half_h = (self.frame_height * self.scale) / 2 - 50
        return self.x - half_w, self.y - half_h, self.x + half_w, self.y + half_h

    def get_hit(self):
        # [수정] hasattr 체크 제거 (init에서 초기화하므로 불필요)
        self.hp -= 1
        print(f"Boss HP: {self.hp}/{self.max_hp}")  # 디버깅용 출력
        if self.hp <= 0:
            self.die()

    def die(self):
        if self.stage:
            self.stage.report_death()
        gameworld.remove_object(self)

    def change_state(self, new_state):
        if self.cur_state != new_state:
            self.cur_state = new_state
            self.frame_index = 0
            self.frame_time = get_time()

    def update(self):
        if self.cur_state == BossState.IDLE and get_time() - self.start_time > 3.0:
            self.change_state(BossState.ATTACK)

        # 애니메이션 업데이트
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
        screen_height = get_canvas_height()

        bar_x = screen_width // 2  # 화면 가로 중앙
        bar_y = screen_height - 50  # 화면 위쪽에서 50픽셀 아래



            #프레임그리기
        self.hp_bar_frame_image.draw(
            bar_x, bar_y,
            self.frame_draw_w, self.frame_draw_h
        )

            # 초록색 바 채우기
        rate = self.hp / self.max_hp
        if rate < 0: rate = 0

        current_src_w = int(self.fill_src_w * rate)
        current_draw_w = int(self.fill_max_w * rate)

            # 왼쪽 정렬 계산
        left_edge_x = bar_x - (self.fill_max_w / 2)
        draw_pos_x = left_edge_x + (current_draw_w / 2)

        if current_src_w > 0:
            self.hp_bar_fill_image.clip_draw(
                0, 0, current_src_w, self.fill_src_h,
                draw_pos_x, bar_y,
                current_draw_w, self.fill_h
            )

    def draw(self):
        x_offset, y_offset, w, h = self.animations[self.cur_state][self.frame_index]

        self.image.clip_draw(
            x_offset, y_offset, w, h,
            self.x, self.y,
            self.frame_width * self.scale, self.frame_height * self.scale
        )

        draw_rectangle(*self.get_bb())  # 충돌박스 확인용


        self.draw_hp_bar()

    def set_player(self, player):
        self.player = player