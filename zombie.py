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
        self.dead = False


    def update(self):
        if self.dead:
            return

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

            if self in self.stage.zombies:
                self.stage.zombies.remove(self)
                self.stage.zombie_count -=1

    def draw(self):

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

        if self.stage is None:
            return (0, 0, 0, 0)
        scroll_x = self.stage.scroll_x
        screen_x = self.world_x - scroll_x

        half_w = (self.frame_width * self.scale) / 2
        half_h = (self.frame_height * self.scale) / 2
        return (screen_x - half_w, self.world_y - half_h,
                screen_x + half_w, self.world_y + half_h)

    def die(self):
        if self.dead: return  # 이미 죽었으면 또 죽지 않음
        self.dead = True

        # 게임 월드에서 즉시 제거
        gameworld.remove_object(self)

        # 스테이지 관리 리스트에서도 제거
        if self.stage and self in self.stage.zombies:
            self.stage.zombies.remove(self)
            self.stage.zombie_count -= 1