from pico2d import *
import game_framework
import title_mode


def init():
    global image

    global image
    image = load_image('gameover.png')


def finish():
    global image
    del image


def update():
    pass


def draw():
    clear_canvas()

    game_framework.stack[-2].draw_world()
    # 화면 중앙 좌표 계산
    cx, cy = get_canvas_width() // 2, get_canvas_height() // 2

    # 이미지 그리기
    image.draw(cx, cy)

    update_canvas()


def handle_events():
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()

        # 마우스 클릭 처리
        elif event.type == SDL_MOUSEBUTTONDOWN:

            click_x, click_y = event.x, get_canvas_height() - 1 - event.y

            # 버튼 영역 확인 및 처리
            if is_click_on_button(click_x, click_y):
                game_framework.change_mode(title_mode)


def is_click_on_button(x, y):
    # 화면 크기
    cw, ch = get_canvas_width(), get_canvas_height()



    # 버튼의 중심점
    button_center_x = cw // 2
    button_center_y = ch // 2 - 80
    # 버튼의 크기
    button_width = 300  # 너비
    button_height = 60  # 높이

    # --- 클릭 판정 로직 ---
    left = button_center_x - button_width // 2
    right = button_center_x + button_width // 2
    top = button_center_y + button_height // 2
    bottom = button_center_y - button_height // 2



    if left <= x <= right and bottom <= y <= top:
        return True
    return False


def pause():
    pass


def resume():
    pass