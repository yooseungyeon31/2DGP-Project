from pico2d import *
import random
import gameworld

class Zombie:
    def __init__(self, x=None, y=None,stage=None):
        self.image = load_image('zombie1.png')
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


    def update(self):
        self.world_x += self.dir * self.speed

        self.frame_time += 0.03
        if self.frame_time >= self.frame_delay:
            self.frame = (self.frame + 1) % self.total_frames
            self.frame_time = 0



        if self.stage is None:
            return
        scroll_x = self.stage.scroll_x

        screen_x = self.world_x - scroll_x


        if screen_x < -50:
            gameworld.remove_object(self)

    def draw(self):
        if self.stage is None:
            return


        scroll_x = self.stage.scroll_x
        screen_x = self.world_x - scroll_x


        self.image.clip_draw(self.frame * self.frame_width, 0,
                             self.frame_width, self.frame_height,
                             screen_x, self.world_y,  # self.x -> screen_x, self.y -> self.world_y
                             self.frame_width * self.scale, self.frame_height * self.scale)