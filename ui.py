from pico2d import *

# UI 클래스
class UI:
    def __init__(self, player):
        self.player = player  # UI가 플레이어의 HP를 참고하기 위해
        self.heart_image = load_image('heart.png')

        # 하트 그리기 계산니다.
        self.heart_draw_size = 40
        self.heart_spacing = self.heart_draw_size + 10
        self.start_x = 30 + self.heart_draw_size // 2
        self.start_y = get_canvas_height() - 30

    def draw(self):
        # 플레이어의 HP만큼 하트를 그림
        for i in range(max(0, self.player.hp)):
            x_pos = self.start_x + (i * self.heart_spacing)
            self.heart_image.draw(x_pos, self.start_y, self.heart_draw_size, self.heart_draw_size)

    def update(self):
        # 나중에 점수판이나 다른 UI 애니메이션이 필요하면 여기에 로직 추가
        pass

    def __del__(self):
        del self.heart_image

