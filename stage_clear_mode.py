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

    # ---------------------------------------------------------
    # [핵심] 바로 아래에 깔려있는 PlayMode(Stage 1)를 먼저 그립니다.
    # 이렇게 하면 게임 화면이 그대로 멈춘 상태로 배경에 깔립니다.
    # ---------------------------------------------------------
    game_framework.stack[-2].draw_world()

    # 캔버스 크기 가져오기
    cw = get_canvas_width()
    ch = get_canvas_height()

    # 그 위에 클리어 이미지를 덮어씌웁니다.
    # (이미지가 투명 배경(.png)이라면 게임 화면이 비쳐서 더 멋질 겁니다!)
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