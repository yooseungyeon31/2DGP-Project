from pico2d import *
import game_framework
import gameworld
import gameclear_mode
import stage_clear_mode
from player import Player
from stage1 import Stage1
from stage2 import Stage2
from ui import UI
import title_mode

# ---------------------------------------------------------
# 전역 변수 초기화
# ---------------------------------------------------------
player = None
stage = None
ui = None
current_stage_level = 1


def handle_events():
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_ESCAPE:
                game_framework.quit()

            if player and player.cur_state != player.dead:
                if event.key == SDLK_RIGHT:
                    player.move_right()
                elif event.key == SDLK_LEFT:
                    player.move_left()
                elif event.key == SDLK_UP:
                    player.move_up()
                elif event.key == SDLK_DOWN:
                    player.move_down()
                elif event.key == SDLK_a:
                    player.attack_action()

        elif event.type == SDL_KEYUP:
            if player and player.cur_state != player.dead:
                if event.key in (SDLK_LEFT, SDLK_RIGHT):
                    player.stop_left_right()
                elif event.key in (SDLK_UP, SDLK_DOWN):
                    player.stop_up_down()


def init():
    global player, stage, ui, current_stage_level

    gameworld.clear()

    # 1. 플레이어 생성
    player = Player()
    gameworld.add_object(player, 1)


    gameworld.add_object(player, 1)

    # 2. UI 생성
    ui = UI(player)

    # 3. 스테이지 1 설정
    current_stage_level = 1
    stage = Stage1()
    gameworld.add_object(stage, 0)
    stage.set_player(player)


def finish():
    global player, stage, ui
    gameworld.clear()


    player = None
    ui = None
    stage = None


def update():
    global stage, current_stage_level, ui

    gameworld.update()


    if ui:
        ui.update()

    # --- 스테이지 클리어 로직 ---
    if stage and stage.is_cleared:
        if current_stage_level == 1:
            print("PlayMode: Stage 1 클리어! 클리어 창 띄우기")

            # 1. 클리어 창을 띄우기 여기서 플레이어가 스페이스 누를 때까지 멈춤)
            game_framework.push_mode(stage_clear_mode)

            # push_mode가 끝나고  돌아오면, 바로 Stage 2로 교체합니다.
            stage.cleanup()
            gameworld.remove_object(stage)

            current_stage_level = 2
            stage = Stage2()
            gameworld.add_object(stage, 0)
            stage.set_player(player)
            print("PlayMode: Stage 2(보스전) 시작!")

        elif current_stage_level == 2:
            print("PlayMode: Stage 2 클리어! 엔딩으로...")
            game_framework.push_mode(gameclear_mode)



# 순수하게 게임 화면만 그리는 함수
def draw_world():
    gameworld.render()
    if ui:
        ui.draw()

# 실제 플레이 모드에서 호출되는 함수
def draw():
    clear_canvas()
    draw_world()   # 위에서 만든 함수를 호출
    update_canvas()


def pause(): pass


def resume(): pass