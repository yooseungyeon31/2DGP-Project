import game_framework
from pico2d import *
import instruction_mode
import how_to_play_mode


BUTTON_X = 900
BUTTON_Y = 50
BUTTON_W = 150
BUTTON_H = 100

bgm = None


def init():
    global image, button_image,bgm

    image = load_image('title.png')

    try:
        button_image = load_image('help_button.png')
    except:
        button_image = None

        # [2] 음악 로드 및 재생
    if bgm is None:  # 처음 실행될 때만 로드
        bgm = load_music('game_bgm.mp3')  # 파일명 확인!
        bgm.set_volume(64)

    bgm.repeat_play()


def finish():
    global image, button_image
    del image
    if button_image:
        del button_image


def update():
    pass


# 배경과 버튼만 그리는 함수
def draw_world_only():
    canvas_w = get_canvas_width()
    canvas_h = get_canvas_height()

    # 배경 그리기
    image.draw(canvas_w // 2, canvas_h // 2, canvas_w, canvas_h)

    # 버튼 그리기 [수정됨]
    if button_image:

        button_image.draw(BUTTON_X, BUTTON_Y, BUTTON_W, BUTTON_H)


def draw():
    clear_canvas()
    draw_world_only()
    update_canvas()


def handle_events():
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()
        elif (event.type, event.key) == (SDL_KEYDOWN, SDLK_SPACE):
            game_framework.change_mode(instruction_mode)

        # 마우스 클릭 이벤트 처리
        elif event.type == SDL_MOUSEBUTTONDOWN:
            # 마우스 Y좌표 변환
            click_x, click_y = event.x, get_canvas_height() - 1 - event.y


            left = BUTTON_X - BUTTON_W // 2
            right = BUTTON_X + BUTTON_W // 2
            top = BUTTON_Y + BUTTON_H // 2
            bottom = BUTTON_Y - BUTTON_H // 2

            if left <= click_x <= right and bottom <= click_y <= top:
                print("조작법 버튼 클릭됨!")  # 확인용 출력
                game_framework.push_mode(how_to_play_mode)


def pause(): pass


def resume(): pass