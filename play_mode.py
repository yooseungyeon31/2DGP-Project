

from pico2d import *
import game_framework
import gameworld
from player import Player
from stage1 import Stage1
from stage2 import Stage2
from zombie import Zombie
from ui import UI
import title_mode

player = None
stage = None
ui = None
current_stage_level = 1




def handle_events():
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_ESCAPE:
                game_framework.change_mode(title_mode)

            if player.cur_state != player.dead:
                if event.key == SDLK_RIGHT:
                    player.move_right()
                elif event.key == SDLK_LEFT:
                    player.move_left()
                elif event.key == SDLK_UP:
                    player.move_up()
                elif event.key == SDLK_DOWN:
                    player.move_down()
                elif event.key == SDLK_a:
                    player.attack_action()

        elif event.type == SDL_KEYUP:
            if player.cur_state != player.dead:
                if event.key in (SDLK_LEFT, SDLK_RIGHT):
                    player.stop_left_right()
                elif event.key in (SDLK_UP, SDLK_DOWN):
                    player.stop_up_down()



def init():
    global player, stage, ui,current_stage_level


    player = Player()
    ui = UI(player)

    current_stage_level = 2
    stage = Stage1()
    gameworld.add_object(stage, 0)  # 배경

    gameworld.add_object(player, 1)

    stage.set_player(player)



def finish():
    gameworld.clear()  # 게임 월드를 비웁니다.
    global player, stage, ui
    del player

    del ui


def update():
    gameworld.update()
    ui.update()

    global stage, current_stage_level

    if stage.is_cleared:
        if current_stage_level == 1:
            print("PlayMode: Stage 1 클리어 감지! Stage 2로 전환합니다.")

            stage.cleanup()  #Stage 1의 좀비/알약 청소
            gameworld.remove_object(stage)  #  Stage 1 객체 제거

            current_stage_level = 2  # 레벨 변경
            stage = Stage2()  # Stage 2 객체 생성

            gameworld.add_object(stage, 0)  # Stage 2 객체 추가
            stage.set_player(player)  #살아있는 player를 넘겨줌

        elif current_stage_level == 2:
            #Stage 2가 클리어되면 엔딩으로
            print("PlayMode: Stage 2 클리어 감지! 엔딩으로...")
            game_framework.change_mode(title_mode)  # (임시로 타이틀로)


def draw():
    clear_canvas()
    gameworld.render()
    ui.draw()
    update_canvas()



def pause(): pass


def resume(): pass