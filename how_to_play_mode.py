from pico2d import *
import game_framework
import title_mode


def init():
    global image
    image = load_image('howtoplay.png')


def finish():
    global image
    del image


def update():
    pass


def draw():
    clear_canvas()

    # 1. 뒷배경 그리기 (title_mode의 함수 빌려쓰기)

    if len(game_framework.stack) > 1:

        game_framework.stack[-2].draw_world_only()

    # 2. 조작법 이미지 그리기

    cw = get_canvas_width()
    ch = get_canvas_height()


    image.draw(cw // 2, ch // 2, cw * 0.8, ch * 0.8)

    update_canvas()


def handle_events():
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_ESCAPE:
                game_framework.pop_mode()
            elif event.key == SDLK_SPACE:
                game_framework.pop_mode()
        elif event.type == SDL_MOUSEBUTTONDOWN:
            game_framework.pop_mode()


def pause(): pass


def resume(): pass