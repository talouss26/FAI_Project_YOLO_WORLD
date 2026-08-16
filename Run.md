chạy hàm voice
cd /d E:\1.ANH\yolo_world_video
"C:\Users\LENOVO\AppData\Local\Programs\Python\Python312\python.exe" generate_voice.py

"C:\Users\LENOVO\AppData\Local\Programs\Python\Python312\python.exe" generate_voice_fit_code 


chạy scenes
manim -pql scenes/scene_3_1.py Scene_3_1
manim -pql scenes/scene_3_2.py Scene_3_2
manim -pql scenes/scene_3_3.py Scene_3_3

manim -qh main.py CombinedScene