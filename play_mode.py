

from pico2d import *
import game_framework
import gameworld
from player import Player
from stage1 import Stage1
from zombie import Zombie
from ui import UI
import title_mode

player = None
stage = None
ui = None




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
    global player, stage, ui

    stage = Stage1()
    player = Player()
    ui = UI(player)

    gameworld.add_object(stage, 0)  # 배경
    gameworld.add_object(player, 1)

    stage.set_player(player)

    heart_image = load_image('heart.png')

def finish():
    gameworld.clear()  # 게임 월드를 비웁니다.
    global player, stage, ui
    del player
    del stage
    del ui


def update():
    gameworld.update()
    ui.update()


def draw():
    clear_canvas()
    gameworld.render()
    ui.draw()
    update_canvas()



def pause(): pass


def resume(): pass