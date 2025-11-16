from pico2d import *

class Idle:
    def __init__(self, player):
        self.player = player

    def enter(self,e):
        self.player.frame =0
        self.player.frame_time = get_time()




    def exit(self,e):
        pass

    def do(self):
        now = get_time()
        delta = now - self.player.frame_time

        if delta >= self.player.idle_frame_delay:
            self.player.frame = (self.player.frame + 1) % self.player.idle_total_frames
            self.player.frame_time = now

    def draw(self):
        p = self.player
        col = p.frame % p.idle_cols
        row = p.frame // p.idle_cols
        sx = col * p.idle_frame_w
        sy = row * p.idle_frame_h
        dw = p.idle_frame_w * p.scale
        dh = p.idle_frame_h * p.scale

        if p.facing ==1:
            p.idle_image.clip_draw(sx, sy, p.idle_frame_w, p.idle_frame_h, p.x, p.y, dw, dh)
        else:
            p.idle_image.clip_composite_draw(sx, sy, p.idle_frame_w, p.idle_frame_h, 0, 'h', p.x, p.y, dw, dh)
# -----------------------------------------------------------------
class Move:
    def __init__(self, player):
        self.player = player

    def enter(self,e):
        self.player.frame =0
        self.player.frame_time = get_time()


    def exit(self,e):
        pass

    def do(self):
        p=self.player
        now = get_time()
        delta = now - p.frame_time

        if delta >= p.move_frame_delay:
            p.frame = (p.frame + 1) % p.move_total_frames
            p.frame_time = now



            # 방향은 x축 기준으로만 갱신 (좌우 반전용)
            if p.dir_x != 0:
                p.facing = p.dir_x

    def draw(self):
        p = self.player
        col = p.frame % p.move_cols
        row = p.frame // p.move_cols
        sx = col * p.move_frame_w
        sy = row * p.move_frame_h
        dw = p.move_frame_w * p.scale
        dh = p.move_frame_h * p.scale

        if p.facing >= 0:
            p.move_image.clip_draw(sx, sy, p.move_frame_w, p.move_frame_h, p.x, p.y, dw, dh)
        else:
            p.move_image.clip_composite_draw(sx, sy, p.move_frame_w, p.move_frame_h, 0, 'h', p.x, p.y, dw, dh)

# ---------------------------------------------------
class Attack:
    def __init__(self, player):
        self.player = player
        self.finished = False

    def enter(self,e):
        self.player.attack_frame = 0
        self.player.frame_time = get_time()
        self.finished = False



    def exit(self,e):
        pass

    def do(self):
        p = self.player
        now = get_time()
        delta = now - p.frame_time

        if delta >= p.attack_frame_delay:
            p.attack_frame += 1
            p.frame_time = now

            if p.attack_frame >= p.attack_total_frames:
                self.finished = True

    def draw(self):
        p = self.player
        col = p.attack_frame % p.attack_cols
        row = p.attack_frame // p.attack_cols
        sx = col * p.attack_frame_w
        sy = row * p.attack_frame_h
        dw = p.attack_frame_w * p.scale
        dh = p.attack_frame_h * p.scale

        if p.facing == 1:
            p.attack_image.clip_draw(sx, sy, p.attack_frame_w, p.attack_frame_h,
                                     p.x + 30, p.y + 10, dw, dh)
        else:
            p.attack_image.clip_composite_draw(sx, sy, p.attack_frame_w, p.attack_frame_h,
                                               0, 'h', p.x - 30, p.y + 10, dw, dh)



# ------------------------------------
class Player:
    def __init__(self):
        self.x, self.y = 400, 200
        self.speed = 4
        self.dir_x = 0
        self.dir_y = 0
        self.facing=1
        self.scale = 2.0
        self.hp = 10
        self.last_hit_time = 0.0
        self.life_pills = 0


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
        self.attack_frame = 0
        self.frame_time = get_time()

        # 상태 객체
        self.idle = Idle(self)
        self.move = Move(self)
        self.attack = Attack(self)


        # 현재 상태는 Idle부터 시작
        self.cur_state = self.idle
        self.cur_state.enter(None)


    def update(self):
        self.cur_state.do()

        # 상태 전환 관리
        if self.cur_state == self.attack and self.cur_state.finished:
            self.change_state(self.idle)
        elif self.cur_state == self.move and self.dir_x == 0 and self.dir_y == 0:
            self.change_state(self.idle)
        elif self.cur_state == self.idle and (self.dir_x != 0 or self.dir_y != 0):
            self.change_state(self.move)




    def draw(self):
        self.cur_state.draw()

    def change_state(self, new_state):
        if self.cur_state != new_state:
            self.cur_state.exit(None)
            self.cur_state = new_state
            self.cur_state.enter(None)

    def get_hit(self):
        self.hp -=1
        self.last_hit_time = get_time()
        print(f"Player got hit! HP: {self.hp}")

        if self.hp <= 0:
            print("Player is dead!")
            pass

    def get_bb(self):
        box_width = 40
        box_height = 80
        half_w = box_width / 2
        half_h = box_height / 2
        return self.x - half_w, self.y - half_h, self.x + half_w, self.y + half_h

    def collect_life_pill(self):
        self.life_pills += 1
        self.hp += 1
        print(f"코인 획득! 총 {self.life_pills}개")


    #입력 처리 함수
    # ---------------------------------------------------
    def move_left(self):
        self.dir_x = -1
        self.facing = -1

    def move_right(self):
        self.dir_x = 1
        self.facing = 1

    def move_up(self):
        self.dir_y = 1

    def move_down(self):
        self.dir_y = -1

    def stop_left_right(self):
        self.dir_x = 0

    def stop_up_down(self):
        self.dir_y = 0

    def attack_action(self):
        self.change_state(self.attack)

    def get_attack_bb(self):
        p = self
        hit_box_width =20  # 공격 범위 가로 크기
        hit_box_height = 10
        half_w= hit_box_width / 2
        half_h= hit_box_height/2

        if p.facing == 1:
            center_x = p.x +30
        else:
            center_x = p.x -30

        center_y = p.y + 10

        return center_x - half_w, center_y - half_h,center_x + half_w, center_y + half_h








