# main.py

from pico2d import *
import game_framework
import title_mode as start_mode

open_canvas(1000, 650)

bgm = load_music('game_bgm.mp3')
bgm.set_volume(64)
bgm.repeat_play()
game_framework.run(start_mode)
close_canvas()