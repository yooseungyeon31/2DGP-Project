from pico2d import *
import game_framework
import title_mode

def init():
    global image, win_sound
    image = load_image('gameclear.png')

    if title_mode.bgm:
        title_mode.bgm.stop()

    win_sound = load_wav('win.wav')
    win_sound.set_volume(80)  # 소리 크기 조절 (0~128)
    win_sound.play()

def finish():
    global image, win_sound
    del image
    del win_sound

def update():
    pass

def draw():
    clear_canvas()

    # 배경(플레이 화면) 먼저 그리기
    game_framework.stack[-2].draw_world()

    # 화면 중앙 좌표
    cx, cy = get_canvas_width() // 2, get_canvas_height() // 2

    # 게임 클리어 이미지 그리기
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
            # [수정] 스페이스바를 누르면 타이틀 화면으로 이동
            elif event.key == SDLK_SPACE:
                game_framework.change_mode(title_mode)

def pause(): pass
def resume(): pass