from pico2d import *
import gameworld

class HeartItem:
    image = None

    def __init__(self, x, y, stage):
        if HeartItem.image is None:

            HeartItem.image = load_image('heart.png') 
        self.world_x, self.world_y = x, y
        self.stage = stage
        self.size = 40 

    def update(self):
        pass

    def draw(self):
        screen_x = self.world_x - self.stage.scroll_x
        self.image.draw(screen_x, self.world_y, self.size, self.size)

    def get_bb(self):
        screen_x = self.world_x - self.stage.scroll_x
        half = self.size / 2
        return screen_x - half, self.world_y - half, screen_x + half, self.world_y + half