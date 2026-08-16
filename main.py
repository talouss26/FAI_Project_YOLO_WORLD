from manim import *

# Nhập các class từ 3 file vừa tạo
from scenes.contrastive import Scene_3_1
from scenes.architecture import Scene_3_2_Fixed
from scenes.repvl_pan import Scene_3_3_RepVLPAN

class CombinedScene(Scene):
    def construct(self):
        # Chạy liên tiếp các scene
        Scene_3_1.construct(self)
        Scene_3_2_Fixed.construct(self)
        Scene_3_3_RepVLPAN.construct(self)