from pico2d import *
import game_framework
from player import Player

player = None

def handle_events():
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            game_framework.quit()
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            game_framework.quit()
        else:
            player.handle_event(event)

def init():
    global player
    player = Player()

def finish():
    global player
    del player

def update():
    player.update()

def draw():
    clear_canvas()
    player.draw()
    update_canvas()

def pause(): pass
def resume(): pass
