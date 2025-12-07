from pico2d import *
import game_framework
import title_mode


def init():
    global image
    image = load_image('gameover.png')

    if title_mode.bgm:
        title_mode.bgm.stop()


def finish():
    global image
    del image


def update():
    pass


def draw():
    clear_canvas()

    # 배경(플레이 화면) 먼저 그리기
    game_framework.stack[-2].draw_world()

    # 화면 중앙 좌표 계산
    cx, cy = get_canvas_width() // 2, get_canvas_height() // 2

    # 게임오버 이미지 그리기
    image.draw(cx, cy)

    update_canvas()


def handle_events():
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_ESCAPE:
                game_framework.quit()
            # -스페이스바를 누르면 타이틀 화면으로 이동
            elif event.key == SDLK_SPACE:
                game_framework.change_mode(title_mode)


def pause(): pass


def resume(): pass