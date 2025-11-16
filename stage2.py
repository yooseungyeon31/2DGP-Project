from pico2d import *
import random
import gameworld
from boss import Boss  # (보스 파일 준비되면 사용)
from pill import LifePill
import game_framework
import title_mode



class Background:
    def __init__(self):

        self.image = load_image('background2.png')
        self.width = get_canvas_width()
        self.height = get_canvas_height()

    def draw(self, scroll_x=0):

        self.image.draw(self.width // 2, self.height // 2, self.width, self.height)

    def update(self):
        pass





# -----------------------------------------------------------------

class Stage2:
    def __init__(self):
        self.background = Background()


        self.scroll_x = 0
        self.max_scroll_x = 0  # (보스전은 스크롤 없음)
        self.player = None
        self.boss = None
        self.life_pills = []

        self.is_cleared = False


        # self.boss = Boss()
        # gameworld.add_object(self.boss, 1)

    def set_player(self, player):
        self.player = player

    def report_death(self, zombie=None):
        pass  # (임시)

    def update(self):
        if self.player:
            # X축 이동 (화면 밖으로 못 나가게)
            self.player.x += self.player.dir_x * self.player.speed
            self.player.x = max(20, min(self.player.x, get_canvas_width() - 20))

            # Y축 이동 (바닥 높이(150)와 천장(600) 제한)
            self.player.y += self.player.dir_y * self.player.speed

           # 새 배경 이미지의 바닥 높이에 맞게 150 값을 조절해야 할 수 있습니다!
            self.player.y = max(150, min(self.player.y, 600))



    def cleanup(self):

        # if self.boss:
        #     gameworld.remove_object(self.boss)
        for p in self.life_pills:
            gameworld.remove_object(p)
        self.life_pills.clear()

    def draw(self):
        # 1. 배경 그리기
        self.background.draw(self.scroll_x)

