from pico2d import *


# UI 클래스
class UI:
    def __init__(self, player):
        self.player = player
        self.heart_image = load_image('heart.png')

        self.font = load_font('ENCR10B.TTF', 30)



        # 하트 그리기 설정
        self.heart_draw_size = 40
        self.heart_spacing = self.heart_draw_size + 10
        self.heart_start_x = 30 + self.heart_draw_size // 2
        self.heart_start_y = get_canvas_height() - 30


    def draw(self):
        # 플레이어의 HP만큼 하트를 그림

        for i in range(max(0, self.player.hp)):
            x_pos = self.heart_start_x + (i * self.heart_spacing)
            self.heart_image.draw(x_pos, self.heart_start_y, self.heart_draw_size, self.heart_draw_size)
            #  처치 정보 표시 (우측 상단)
            # 플레이어에게 stage 정보가 연결되어 있는지 확인
        if hasattr(self.player, 'stage') and self.player.stage:
            current_stage = self.player.stage

            # 보스 스테이지가 아닐 때 좀비 텍스트
            if self.player.is_boss_stage == False:

                if hasattr(current_stage, 'zombies_defeated_count') and hasattr(current_stage,
                                                                                'total_zombies_required'):
                    kill_count = current_stage.zombies_defeated_count
                    total_req = current_stage.total_zombies_required

                    text_content = f'Zombies: {kill_count} / {total_req}'

                    tx = get_canvas_width() - 300
                    ty = get_canvas_height() - 50
                    offset = 2

                    # 테두리 그리기
                    self.font.draw(tx - offset, ty, text_content, (255, 255, 255))
                    self.font.draw(tx + offset, ty, text_content, (255, 255, 255))
                    self.font.draw(tx, ty - offset, text_content, (255, 255, 255))
                    self.font.draw(tx, ty + offset, text_content, (255, 255, 255))

                    # 글자 그리기
                    self.font.draw(tx, ty, text_content, (255, 0, 0))



    def update(self):
        pass

    def __del__(self):
        del self.heart_image
