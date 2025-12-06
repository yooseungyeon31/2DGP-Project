from pico2d import *
import random
import gameworld

class ZombieState:
    IDLE = 0
    MOVING = 1
    HIT = 2
    DYING = 3

class Zombie:
    def __init__(self, x=None, y=None,stage=None):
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
        self.speed = 1
        self.frame_time = 0
        self.frame_delay = 0.3
        self.dead = False
        # 죽는 애니메이션 관련 변수
        self.cur_state = ZombieState.MOVING  # 초기 상태는 움직이는 중
        self.die_frame = 0  # 죽는 애니메이션 프레임
        self.die_total_frames = 4  # 스프라이트 시트의 총 프레임 수
        self.die_frame_w = self.die_image.w // self.die_total_frames  # 각 프레임 너비
        self.die_frame_h = self.die_image.h
        self.die_frame_delay = 0.15  # 죽는 애니메이션 프레임 간 딜레이
        self.die_start_time = 0.0


    def update(self):

        if self.cur_state == ZombieState.DYING:
            # 죽는 애니메이션 프레임 업데이트
            if get_time() - self.die_start_time >= self.die_frame_delay:
                self.die_frame += 1
                self.die_start_time = get_time()

                # 애니메이션이 끝나면 객체 제거
                if self.die_frame >= self.die_total_frames:

                    if self.stage:
                        self.stage.report_death(self)

                    gameworld.remove_object(self)
                    if self.stage and self in self.stage.zombies:
                        self.stage.zombies.remove(self)
                        self.stage.zombie_count -= 1
            return

        if self.dead:
            return

        if self.stage:
            # 현재 좀비의 화면상 위치 계산
            screen_x = self.world_x - self.stage.scroll_x

            # 플레이어의 위치
            player_x = self.stage.player.x

            # 좀비가 플레이어보다 왼쪽에 있으면 -> 오른쪽(1)으로 이동 (뒤쫓아옴)
            if screen_x < player_x:
                self.dir = 1
            # 좀비가 플레이어보다 오른쪽에 있으면 -> 왼쪽(-1)으로 이동 (마주보고 옴)
            else:
                self.dir = -1



        self.world_x += self.dir * self.speed

        self.frame_time += 0.03
        if self.frame_time >= self.frame_delay:
            self.frame = (self.frame + 1) % self.total_frames
            self.frame_time = 0



    def draw(self):

        if self.cur_state == ZombieState.DYING:
            if self.die_frame < self.die_total_frames:  # 애니메이션 프레임 범위 내에서만 그림
                # 쓰러지는 애니메이션 그리기
                sx = self.die_frame * self.die_frame_w
                sy = 0  # 단일 행 스프라이트 시트


                draw_y = self.world_y - 20

                if self.dir == 1:  # 오른쪽으로 가는 좀비는 기본 이미지
                    self.die_image.clip_draw(sx, sy, self.die_frame_w, self.die_frame_h,
                                             self.world_x - self.stage.scroll_x, draw_y,
                                             self.die_frame_w * self.scale, self.die_frame_h * self.scale)
                else:  # 왼쪽으로 가는 좀비는 반전
                    self.die_image.clip_composite_draw(sx, sy, self.die_frame_w, self.die_frame_h,
                                                       0, 'h', self.world_x - self.stage.scroll_x, draw_y,
                                                       self.die_frame_w * self.scale, self.die_frame_h * self.scale)
            return

        if self.dead:
            return

        if self.stage is None:
            return
        scroll_x = self.stage.scroll_x
        screen_x = self.world_x - scroll_x



        self.image.clip_draw(self.frame * self.frame_width, 0,
                             self.frame_width, self.frame_height,
                             screen_x, self.world_y,  # self.x -> screen_x, self.y -> self.world_y
                             self.frame_width * self.scale, self.frame_height * self.scale)

    def get_bb(self):
        if self.cur_state == ZombieState.DYING:
            return 0, 0, 0, 0

        if self.stage is None:
            return (0, 0, 0, 0)

        scroll_x = self.stage.scroll_x
        screen_x = self.world_x - scroll_x



        #원래 전체 크기 계산
        full_w = (self.frame_width * self.scale)
        full_h = (self.frame_height * self.scale)

        #겹침을 쉽게 하도록 박스를

        padding_x_ratio = 0.40  # 40%
        padding_y_ratio = 0.20  # 20%

        #실제 판정 박스 크기 계산
        box_width = full_w * (1.0 - padding_x_ratio)  # (159 * 0.6 = 약 95)
        box_height = full_h * (1.0 - padding_y_ratio)  # (171 * 0.8 = 약 137)

        #절반 크기 계산
        half_w = box_width / 2
        half_h = box_height / 2

        return (screen_x - half_w, self.world_y - half_h,
                screen_x + half_w, self.world_y + half_h)

    def die(self):
        if self.dead or self.cur_state == ZombieState.DYING:
            return

        self.dead = True  # 죽음 플래그
        self.cur_state = ZombieState.DYING  # 상태를 죽는 중으로 변경
        self.die_frame = 0  #죽는 애니메이션 프레임 초기화
        self.die_start_time = get_time()