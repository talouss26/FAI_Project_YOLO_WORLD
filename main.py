import os
import sys
from manim import config

# Import tất cả các Scene từ package scenes
from scenes import (
    Scene1_ObjectDetection,
    Scene2_TraditionalYOLO,
    Scene3_FixedVocabulary,
    Scene4_OpenVocabulary,
    Scene5_YOLOWorld,
    Scene6_Connection,
)

# Danh sách toàn bộ Scene theo đúng thứ tự kịch bản
ALL_SCENES = [
    Scene1_ObjectDetection,
    Scene2_TraditionalYOLO,
    Scene3_FixedVocabulary,
    Scene4_OpenVocabulary,
    Scene5_YOLOWorld,
    Scene6_Connection,
]

if __name__ == "__main__":
    print("==================================================")
    print("      RENDER DỰ ÁN ANIMATION YOLO-WORLD (MANIM)   ")
    print("==================================================")
    
    # Thiết lập thư mục lưu trữ media mặc định
    config.media_dir = "./media"
    config.quality = "medium_quality"  # Các chế độ: low_quality, medium_quality, high_quality, 4k_quality
    config.preview = False

    for idx, scene_class in enumerate(ALL_SCENES, start=1):
        print(f"\n[{idx}/{len(ALL_SCENES)}] Đang render: {scene_class.__name__}...")
        try:
            scene = scene_class()
            scene.render()
            print(f" -> Hoàn tất {scene_class.__name__}")
        except Exception as e:
            print(f" -> [Lỗi] Không thể render {scene_class.__name__}: {e}")

    print("\n==================================================")
    print("[✓] Hoàn thành render toàn bộ các Scene!")
    print(" Video đầu ra được lưu tại thư mục: ./media/videos/")
    print("==================================================")