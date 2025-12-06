import game_framework
from pico2d import *

import instruction_mode

image = None

def pause():
    pass

def resume():
    pass

def init():
    global image

    image = load_image('title.png')


def finish():
    global image
    del image
    pass

def update():
    pass


def draw():
    clear_canvas()
    # 캔버스 크기 가져오기
    canvas_w = get_canvas_width()
    canvas_h = get_canvas_height()


    image.draw(canvas_w // 2, canvas_h // 2, canvas_w, canvas_h)

    update_canvas()


def handle_events():
    events= get_events()
    for event in events:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()
        elif (event.type, event.key) == (SDL_KEYDOWN, SDLK_SPACE):
            game_framework.change_mode(instruction_mode)


