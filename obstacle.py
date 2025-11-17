from pico2d import*
import gameworld

class Obstacle:
    image = None

    def __init__(self, x, stage):
        if Obstacle.image is None:
            Obstacle.image = load_image('position.png')

        self.stage = stage
        self.x = x
        self.y = 700
        self.speed = 10.0

        self.frame_width = 32
        self.frame_height = 32
        self.clip_x = 32 * 10  #11번째 프레임 X 위치
        self.clip_y = 0  #  첫 번째 줄
        self.scale = 2.0

    def update(self):
        self.y -=self.speed

        if self.y < 150:
            self.remove()


    def draw(self):
        self.image.clip_draw(
            self.clip_x, self.clip_y, self.frame_width, self.frame_height,
            self.x, self.y,
            self.frame_width * self.scale, self.frame_height * self.scale
        )
        draw_rectangle(*self.get_bb())

    def get_bb(self):
        half_w = (self.frame_width * self.scale) / 2
        half_h = (self.frame_height * self.scale) / 2
        return self.x - half_w, self.y - half_h, self.x + half_w, self.y + half_h

    def remove(self):
        # Stage2의 관리 목록에서 제거
        self.stage.remove_obstacle(self)

        gameworld.remove_object(self)