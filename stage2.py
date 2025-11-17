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

# 충돌판정
def collide(a, b):
    left_a, bottom_a, right_a, top_a = a
    left_b, bottom_b, right_b, top_b = b

    if left_a > right_b: return False
    if right_a < left_b: return False
    if top_a < bottom_b: return False
    if bottom_a > top_b: return False

    return True


class Stage2:
    def __init__(self):
        self.background = Background()


        self.scroll_x = 0
        self.max_scroll_x = 0  # (보스전은 스크롤 없음)
        self.player = None

        self.boss = Boss()
        gameworld.add_object(self.boss, 1)
        self.boss.set_stage(self)

        self.life_pills = []
        self.is_cleared = False




    def set_player(self, player):
        self.player = player
        #보스에게 정보 남기기
        if self.boss:
            self.boss.set_player(player)

    def report_death(self, zombie=None):
        self.is_cleared = True

    def update(self):
        if self.player:
            # X축 이동 (화면 밖으로 못 나가게)
            self.player.x += self.player.dir_x * self.player.speed
            self.player.x = max(20, min(self.player.x, get_canvas_width() - 20))

            # Y축 이동 (바닥 높이(150)와 천장(600) 제한)
            self.player.y += self.player.dir_y * self.player.speed

           # 새 배경 이미지의 바닥 높이에 맞게 150 값을 조절해야 할 수 있습니다!
            self.player.y = max(150, min(self.player.y, 600))

            # 1. 플레이어 공격 <-> 보스
            if self.player and self.player.cur_state == self.player.attack and self.boss and self.boss.hp > 0:
                player_attack_box = self.player.get_attack_bb()
                boss_body_box = self.boss.get_bb()
                if collide(player_attack_box, boss_body_box):
                    self.boss.get_hit()

            # 2. 보스 <-> 플레이어
            invincibility_duration = 1.0
            if self.player and self.player.hp > 0 and self.boss and self.boss.hp > 0 and \
                    (get_time() - self.player.last_hit_time > invincibility_duration):
                player_body_box = self.player.get_bb()
                boss_body_box = self.boss.get_bb()  # (보스의 공격 범위에 따라 변경)
                if collide(player_body_box, boss_body_box):
                    self.player.get_hit()


    def cleanup(self):

        if self.boss:  #보스가 남아있으면 제거
            gameworld.remove_object(self.boss)
            self.boss = None
        for p in self.life_pills:
            gameworld.remove_object(p)
        self.life_pills.clear()

    def draw(self):
        # 1. 배경 그리기
        self.background.draw(self.scroll_x)

