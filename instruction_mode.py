from pico2d import *
import game_framework
import play_mode


def init():
    global image

    image = load_image('paper.png')


def finish():
    global image
    del image


def update():
    pass


def draw():
    clear_canvas()

    # 화면 중앙 좌표 계산
    cx, cy = get_canvas_width() // 2, get_canvas_height() // 2

    image.draw(cx, cy, get_canvas_width(), get_canvas_height())

    update_canvas()


def handle_events():
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_ESCAPE:
                game_framework.quit()
            elif event.key == SDLK_SPACE:

                game_framework.change_mode(play_mode)


def pause(): pass


def resume(): pass