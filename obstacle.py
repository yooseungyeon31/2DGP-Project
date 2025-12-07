# obstacle.py

from pico2d import *
import gameworld


class Obstacle:
    image = None

    STATE_FALLING = 0

    def __init__(self, x, stage):
        if Obstacle.image is None:

            Obstacle.image = load_image('obstacle.png')

        self.stage = stage
        self.x = x
        self.y = 700
        self.speed = 7.0


        self.frame_width = 28
        self.frame_height = 29
        self.scale = 3.0
        # 애니메이션 프레임 정보
        self.animations = {
            Obstacle.STATE_FALLING: [
                (self.frame_width * i, 0, self.frame_width, self.frame_height)
                for i in range(4)
            ]
        }

        self.cur_state = Obstacle.STATE_FALLING
        self.frame_index = 0
        self.frame_time = get_time()


        self.animation_speed = 0.15




    def update(self):
        current_animation_frames = self.animations[self.cur_state]

        # 떨어지는 애니메이션 업데이트
        if get_time() - self.frame_time > self.animation_speed:
            self.frame_index = (self.frame_index + 1) % len(current_animation_frames)
            self.frame_time = get_time()

        self.y -= self.speed


        if self.y < 150:
            self.remove()

    def draw(self):
        x_offset, y_offset, w, h = self.animations[self.cur_state][self.frame_index]

        self.image.clip_draw(
            x_offset, y_offset, w, h,
            self.x, self.y,
            self.frame_width * self.scale,
            self.frame_height * self.scale
        )
        # draw_rectangle(*self.get_bb())

    def get_bb(self):

        half_w = (self.frame_width * self.scale) / 3.5
        half_h = (self.frame_height * self.scale) / 3.5
        return self.x - half_w, self.y - half_h, self.x + half_w, self.y + half_h

    def remove(self):
        self.stage.remove_obstacle(self)
        gameworld.remove_object(self)