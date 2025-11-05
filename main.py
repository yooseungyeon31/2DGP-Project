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
        elif e.type == SDL_KEYDOWN:
            if e.key == SDLK_ESCAPE:
                running = False
            elif e.key == SDLK_RIGHT:
                player.move_right()  #오른쪽 이동 시작
            elif e.key == SDLK_LEFT:
                player.move_left()  # 왼쪽 이동 시작
            elif e.key == SDLK_SPACE:
                player.attack_action()  # 공격 시작
        elif e.type == SDL_KEYUP:
            if e.key in (SDLK_LEFT, SDLK_RIGHT):
                player.stop()


    delay(0.03)

close_canvas()
