from pico2d import *
import random
import gameworld
from boss import Boss
from heart import HeartItem
from obstacle import Obstacle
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
        self.max_scroll_x = 0
        self.player = None
        self.boss = Boss()
        gameworld.add_object(self.boss, 1)
        self.boss.set_stage(self)
        self.life_pills = []
        self.obstacles = []
        self.is_cleared = False

        # 타이틀(메인)에서 흘러나오던 음악 끄기
        if title_mode.bgm:
            title_mode.bgm.stop()

        # 보스전 음악 로드 및 재생
        #
        self.bgm = load_music('boss.mp3')
        self.bgm.set_volume(64)
        self.bgm.repeat_play()

        # 장애물 타이머
        self.burst_count = 5
        self.burst_interval = 5.0
        self.initial_delay = 3.0
        self.burst_timer = get_time()
        self.spawn_started = False




    def spawn_burst(self):



        screen_width = get_canvas_width()
        num_slots = self.burst_count
        slot_width = screen_width // num_slots


        padding = 80

        for i in range(num_slots):

            zone_start = i * slot_width
            zone_end = (i + 1) * slot_width

            #구역 안에서만 무작위 X좌표 선택

            try:
                spawn_x = random.randint(zone_start + padding, zone_end - padding)
            except:
                # (padding이 너무 커서 randint 범위가 잘못될 경우 대비)
                spawn_x = zone_start + (slot_width // 2)

            obs = Obstacle(spawn_x, self)
            self.add_obstacle(obs)


    def add_obstacle(self, obs):
        self.obstacles.append(obs)
        gameworld.add_object(obs, 1)

    def remove_obstacle(self, obs):
        if obs in self.obstacles:
            self.obstacles.remove(obs)



    def set_player(self, player):
        self.player = player


        self.player.is_boss_stage = True

        if self.boss:
            self.boss.set_player(player)

    def report_death(self, zombie=None):
        self.is_cleared = True

    def update(self):
        if self.player:
            # X축 이동
            self.player.x += self.player.dir_x * self.player.speed
            self.player.x = max(20, min(self.player.x, get_canvas_width() - 20))
            # Y축 이동
            limit_y_top = get_canvas_height() // 2+50
            limit_y_bottom = 80

            self.player.y = max(limit_y_bottom, min(self.player.y, limit_y_top))
            #  플레이어 공격 <-> 보스
            if self.player.cur_state == self.player.attack and self.boss and self.boss.hp > 0:

                if self.player.attack.already_hit == False:

                    player_attack_box = self.player.get_attack_bb()
                    boss_body_box = self.boss.get_bb()

                    if collide(player_attack_box, boss_body_box):
                        self.boss.get_hit()  # 보스 체력 감소
                        self.player.attack.already_hit = True

            #  보스 <-> 플레이어
            invincibility_duration = 1.0
            if self.player.hp > 0 and self.boss and self.boss.hp > 0 and \
                    (get_time() - self.player.last_hit_time > invincibility_duration):
                player_body_box = self.player.get_bb()
                boss_body_box = self.boss.get_bb()
                if collide(player_body_box, boss_body_box):
                    self.player.get_hit()

            # 장애물 <-> 플레이어 충돌
            if self.player.hp > 0 and (get_time() - self.player.last_hit_time > invincibility_duration):
                player_body_box = self.player.get_bb()

                for obs in self.obstacles[:]:
                    if collide(player_body_box, obs.get_bb()):

                        self.player.get_hit()
                        obs.remove()
                        break  # (무적시간 적용을 위해 한 번만)

        #장애물 스폰 타이머
        now = get_time()
        if not self.spawn_started:
            if now - self.burst_timer > self.initial_delay:

                self.spawn_started = True
                self.burst_timer = now
                self.spawn_burst()
        else:
            if now - self.burst_timer > self.burst_interval:

                self.spawn_burst()
                self.burst_timer = now


    def cleanup(self):

        self.bgm.stop()
        if self.boss:
            gameworld.remove_object(self.boss)
            self.boss = None
        for p in self.life_pills:
            gameworld.remove_object(p)
        for obs in self.obstacles[:]:
            gameworld.remove_object(obs)
        self.obstacles.clear()

        if self.player:
            self.player.is_boss_stage = False

    def draw(self):
        self.background.draw(self.scroll_x)