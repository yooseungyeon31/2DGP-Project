# from pico2d import *
# import game_framework
# import play_mode
#
# open_canvas(800, 600)
# game_framework.run(play_mode)
# close_canvas()


from pico2d import *

from player import Player


open_canvas(800, 600)

player = Player()

running = True
while running:
    clear_canvas()

    #  상태 업데이트 & 그리기
    player.update()
    player.draw()

    update_canvas()

    #  입력 처리
    events = get_events()
    for e in events:
        if e.type == SDL_QUIT:
            running = False
        elif e.type == SDL_KEYDOWN and e.key == SDLK_ESCAPE:
            running = False

    delay(0.03)

close_canvas()
