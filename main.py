from pico2d import *

from player import Player
from stage1 import Stage1
from zombie import Zombie
import gameworld

open_canvas(1000, 700)

stage = Stage1()
player = Player()
zombie = Zombie()


gameworld.add_object(stage, 0)   # 배경
gameworld.add_object(player, 1)
gameworld.add_object(zombie, 1)  # 적

running = True
frame_time = 0.03
while running:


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
    gameworld.update()

    clear_canvas()
    gameworld.render()
    update_canvas()
    delay(frame_time)

close_canvas()
