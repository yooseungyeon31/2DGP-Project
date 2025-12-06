from pico2d import *
import game_framework


def init():
    global image

    image = load_image('stage1clear.png')


def finish():
    global image
    del image


def update():
    pass


def draw():
    clear_canvas()

    # 캔버스(화면) 크기 가져오기
    cw = get_canvas_width()
    ch = get_canvas_height()


    image.draw(cw // 2, ch // 2, cw, ch)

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
                # 스페이스바 누르면 다시 play_mode로 복귀 (Stage 2 시작)
                game_framework.pop_mode()


def pause(): pass


def resume(): pass