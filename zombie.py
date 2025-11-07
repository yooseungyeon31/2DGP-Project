from pico2d import *
import random

class Zombie:
    def __init__(self, x=None, y=None):
        self.image = load_image('zombie1.png')
        self.x = x if x is not None else random.randint(700, 900)
        self.y = y if y is not None else random.randint(100, 300)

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
        self.x += self.dir * self.speed

        self.frame_time += 0.03
        if self.frame_time >= self.frame_delay:
            self.frame = (self.frame + 1) % self.total_frames
            self.frame_time = 0

        if self.x < -50:
            import game_world
            game_world.remove_object(self)

    def draw(self):
        self.image.clip_draw(self.frame * self.frame_width, 0,
                             self.frame_width, self.frame_height,
                             self.x, self.y, self.frame_width * self.scale,self.frame_height * self.scale)
