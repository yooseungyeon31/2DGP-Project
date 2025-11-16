# coin.py

from pico2d import *


class LifePill:
    image = None

    def __init__(self, x, y, stage):
        if LifePill.image is None:
            LifePill.image = load_image('Pill.png')
        self.world_x, self.world_y = x, y
        self.stage = stage
        self.size = 40  # 알약 크기

    def update(self):
        # 코인은 그냥 제자리에 떠 있습니다.
        pass

    def draw(self):
        # 스크롤을 반영한 화면 좌표
        screen_x = self.world_x - self.stage.scroll_x

        # 30x30 크기로 그리기
        self.image.draw(screen_x, self.world_y, self.size, self.size)

    def get_bb(self):
        screen_x = self.world_x - self.stage.scroll_x
        half = self.size / 2
        return screen_x - half, self.world_y - half, screen_x + half, self.world_y + half


class Pill:
    pass