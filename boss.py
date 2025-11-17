from pico2d import *
import gameworld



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

        #애니메이션 프레임 정보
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

        self.hp = 20
        self.stage = None

        self.start_time = get_time()
        self.player = None
        self.move_speed = 2.0

    def set_stage(self, stage):  # Stage2에서 보스를 만들 때 이 함수를 호출해야 함
        self.stage = stage

    def get_bb(self):
        # 충돌 박스 크기 조절
        half_w = (self.frame_width * self.scale) / 2 - 240  # 20은 충돌박스 여유
        half_h = (self.frame_height * self.scale) / 2 - 120
        return self.x - half_w, self.y - half_h, self.x + half_w, self.y + half_h

    def get_hit(self):
        if not hasattr(self, 'hp'): self.hp = 20
        self.hp -= 1
        print(f"BOSS HIT! 남은 HP: {self.hp}")
        if self.hp <= 0:
            self.die()

    def die(self):
        print("보스가 죽었습니다!")

        if self.stage:
            self.stage.report_death()  # Stage2에 클리어 신호
        gameworld.remove_object(self)

    def change_state(self, new_state):
        if self.cur_state != new_state:
            self.cur_state = new_state
            self.frame_index = 0  # 상태 변경 시 애니메이션 첫 프레임으로
            self.frame_time = get_time()

    def update(self):

        if self.cur_state == BossState.IDLE and get_time() - self.start_time >3.0:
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

            self.x = max(20, min(self.x, get_canvas_width()-20))



    def draw(self):
        #현재 상태에 맞는 애니메이션 프레임 그리기
        x_offset, y_offset, w, h = self.animations[self.cur_state][self.frame_index]

        self.image.clip_draw(
            x_offset, y_offset, w, h,
            self.x, self.y,
            self.frame_width * self.scale, self.frame_height * self.scale
        )


        draw_rectangle(*self.get_bb())

    def set_player(self, player):
        self.player = player
