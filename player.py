from pico2d import *


class Player:
    def __init__(self):
        self.x, self.y = 400, 90
        self.frame = 0
        self.face_dir = 1
        self.dir =0
        self.image = load_image('player.png')

    def update(self):
        pass

    def handle_event(self, event):
        pass

    def draw(self):
        pass




