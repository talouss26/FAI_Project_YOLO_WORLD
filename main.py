import os
import subprocess

from manim import tempconfig

# ============================================================
# IMPORT CÁC SCENE
# ============================================================

from scenes import (
    Scene1_ObjectDetection,
    Scene2_TraditionalYOLO,
    Scene3_FixedVocabulary,
    Scene4_OpenVocabulary,
    Scene5_YOLOWorld,
    Scene6_Connection,
)


# ============================================================
# DANH SÁCH SCENE THEO ĐÚNG THỨ TỰ
# ============================================================

ALL_SCENES = [
    Scene1_ObjectDetection,
    Scene2_TraditionalYOLO,
    Scene3_FixedVocabulary,
    Scene4_OpenVocabulary,
    Scene5_YOLOWorld,
    Scene6_Connection,
]


# ============================================================
# CẤU HÌNH
# ============================================================

MEDIA_DIR = "./media"

# High Quality = 1920x1080, 60 FPS
QUALITY = "high_quality"

VIDEO_DIR = os.path.join(
    MEDIA_DIR,
    "videos",
    "1080p60"
)

FINAL_VIDEO = os.path.join(
    VIDEO_DIR,
    "YOLO-World_Final.mp4"
)

CONCAT_FILE = os.path.join(
    VIDEO_DIR,
    "concat.txt"
)


# ============================================================
# KIỂM TRA FFMPEG
# ============================================================

def check_ffmpeg():
    try:
        result = subprocess.run(
            ["ffmpeg", "-version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        return result.returncode == 0

    except FileNotFoundError:
        return False


# ============================================================
# RENDER MỘT SCENE
# ============================================================

def render_scene(scene_class):

    scene_name = scene_class.__name__

    print()
    print("=" * 60)
    print(f"ĐANG RENDER: {scene_name}")
    print("=" * 60)

    output_file = os.path.join(
        VIDEO_DIR,
        f"{scene_name}.mp4"
    )

    try:

        # Mỗi Scene có output_file riêng
        with tempconfig({
            "media_dir": MEDIA_DIR,
            "quality": QUALITY,
            "preview": False,
            "output_file": scene_name,
        }):

            scene = scene_class()
            scene.render()

        if os.path.exists(output_file):

            print()
            print(f"[✓] Hoàn tất: {scene_name}")
            print(f"    {output_file}")

            return output_file

        print()
        print(f"[✗] Không tìm thấy video của {scene_name}")

        return None

    except Exception as e:

        print()
        print(f"[✗] Lỗi render {scene_name}:")
        print(e)

        return None


# ============================================================
# TẠO FILE CONCAT.TXT
# ============================================================

def create_concat_file(video_files):

    with open(
        CONCAT_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        for video in video_files:

            filename = os.path.basename(video)

            f.write(
                f"file '{filename}'\n"
            )

    print()
    print("[✓] Đã tạo concat.txt")


# ============================================================
# GHÉP 6 SCENE THÀNH VIDEO HOÀN CHỈNH
# ============================================================

def merge_videos(video_files):

    print()
    print("=" * 60)
    print("ĐANG GHÉP 6 SCENE")
    print("=" * 60)

    if not check_ffmpeg():

        print()
        print("[✗] Không tìm thấy FFmpeg.")
        print("Hãy cài FFmpeg và thêm vào PATH.")

        return False

    create_concat_file(video_files)

    # Xóa video cũ nếu tồn tại
    if os.path.exists(FINAL_VIDEO):
        os.remove(FINAL_VIDEO)

    command = [
        "ffmpeg",

        "-y",

        "-f",
        "concat",

        "-safe",
        "0",

        "-i",
        "concat.txt",

        "-c",
        "copy",

        "YOLO-World_Final.mp4"
    ]

    print()
    print("FFmpeg đang ghép video...")
    print()

    result = subprocess.run(
        command,
        cwd=VIDEO_DIR
    )

    if result.returncode == 0 and os.path.exists(FINAL_VIDEO):

        print()
        print("=" * 60)
        print("[✓] GHÉP VIDEO THÀNH CÔNG")
        print("=" * 60)

        print()
        print(f"VIDEO HOÀN CHỈNH:")
        print(FINAL_VIDEO)

        return True

    print()
    print("[✗] Ghép video thất bại.")

    return False


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    print()
    print("=" * 60)
    print("       YOLO-WORLD MANIM VIDEO RENDER")
    print("=" * 60)

    print()
    print("Quality    : HIGH")
    print("Resolution : 1920 x 1080")
    print("FPS        : 60")
    print()

    # Tạo thư mục output
    os.makedirs(
        VIDEO_DIR,
        exist_ok=True
    )

    # ========================================================
    # BƯỚC 1: RENDER TỪNG SCENE
    # ========================================================

    rendered_videos = []

    for index, scene_class in enumerate(
        ALL_SCENES,
        start=1
    ):

        print()
        print(
            f"[{index}/{len(ALL_SCENES)}] "
            f"{scene_class.__name__}"
        )

        video = render_scene(scene_class)

        if video is None:

            print()
            print("[✗] Dừng chương trình vì Scene bị lỗi.")

            exit(1)

        rendered_videos.append(video)


    # ========================================================
    # BƯỚC 2: KIỂM TRA ĐỦ 6 SCENE
    # ========================================================

    print()
    print("=" * 60)
    print("TẤT CẢ SCENE ĐÃ RENDER XONG")
    print("=" * 60)

    for video in rendered_videos:
        print(
            f"[✓] {os.path.basename(video)}"
        )


    # ========================================================
    # BƯỚC 3: GHÉP VIDEO
    # ========================================================

    merge_videos(rendered_videos)


    # ========================================================
    # KẾT THÚC
    # ========================================================

    print()
    print("=" * 60)
    print("HOÀN TẤT TOÀN BỘ QUÁ TRÌNH")
    print("=" * 60)

    print()
    print("Các Scene:")
    print(f"    {VIDEO_DIR}")

    print()
    print("Video hoàn chỉnh:")
    print(f"    {FINAL_VIDEO}")

    print()