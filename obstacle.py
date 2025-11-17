from pico2d import*
import gameworld

class Obstacle:
    image = None

    def __init__(self, x, stage):
        if Obstacle.image is None:
            Obstacle.image = load_image('position.png')

        self.stage = stage
        self.x = x