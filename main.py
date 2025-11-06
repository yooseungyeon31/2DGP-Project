from pico2d import *

from player import Player
from stage1 import Stage1
import gameworld

open_canvas(1000, 700)

stage = Stage1()
player = Player()


gameworld.add_object(stage, 0)   # 배경
gameworld.add_object(player, 1)

running = True
while running:
    clear_canvas()

    gameworld.update()
    gameworld.render()


    update_canvas()

    for e in get_events():
        if e.type == SDL_QUIT:
            running = False

        elif e.type == SDL_KEYDOWN:
            if e.key == SDLK_ESCAPE:
                running = False

            elif e.key == SDLK_RIGHT:
                player.move_right()
            elif e.key == SDLK_LEFT:
                player.move_left()
            elif e.key == SDLK_UP:
                player.move_up()
            elif e.key == SDLK_DOWN:
                player.move_down()

            elif e.key == SDLK_a:
                player.attack_action()

        elif e.type == SDL_KEYUP:
            if e.key in (SDLK_LEFT, SDLK_RIGHT):
                player.stop_left_right()
            elif e.key in (SDLK_UP, SDLK_DOWN):
                player.stop_up_down()

    delay(0.03)

close_canvas()
