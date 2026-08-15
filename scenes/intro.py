from manim import *

class Scene1_ObjectDetection(Scene):
    def construct(self):
        # 1. Âm thanh thuyết minh
        self.add_sound("voice/01_intro.mp3")

        # 2. Tiêu đề
        title = Text("Object Detection", font_size=48)
        self.play(Write(title), run_time=1.2)
        self.wait(0.6)

        self.play(
            title.animate.scale(0.65).to_edge(UP, buff=0.35),
            run_time=1.0
        )

        # 3. Khung chứa ảnh
        image_frame = RoundedRectangle(
            width=8.0, height=4.5, corner_radius=0.15, stroke_width=3
        )
        image_frame.shift(DOWN * 0.2)
        self.play(Create(image_frame), run_time=0.8)

        # 4. Hiển thị ảnh con chó
        dog = ImageMobject("assets/dog.png")
        dog.set_height(3.3)
        dog.move_to(image_frame.get_center())
        self.play(FadeIn(dog, scale=0.9), run_time=1.0)

        # 5. Hiệu ứng Focus
        focus = SurroundingRectangle(dog, buff=0.12, stroke_width=2)
        self.play(Create(focus), run_time=0.6)
        self.play(focus.animate.scale(1.08), run_time=0.4)
        self.play(FadeOut(focus), run_time=0.3)

        # 6. Bounding Box
        bounding_box = SurroundingRectangle(
            dog, buff=0.05, stroke_width=4, color=YELLOW
        )
        self.play(Create(bounding_box), run_time=0.8)

        # 7. Nhãn "dog"
        label_box = RoundedRectangle(
            width=1.25, height=0.45, corner_radius=0.08,
            stroke_width=2, color=YELLOW, fill_color=YELLOW, fill_opacity=1
        )
        label = Text("dog", font_size=24, color=BLACK)
        label.move_to(label_box)
        label_group = VGroup(label_box, label)

        label_group.next_to(bounding_box, UP, buff=0.05)
        self.add(label_group)
        self.play(FadeIn(label_group, shift=DOWN), run_time=0.7)
        self.bring_to_front(label_group)

        # 8. Câu hỏi "WHERE?"
        where = Text("Where?", font_size=34)
        where.to_edge(LEFT, buff=0.5)
        where_arrow = Arrow(
            where.get_right(), bounding_box.get_left(),
            buff=0.2, stroke_width=3
        )
        self.play(
            FadeIn(where, shift=RIGHT),
            GrowArrow(where_arrow),
            run_time=0.8
        )

        # 9. Câu hỏi "WHAT?"
        what = Text("What?", font_size=34)
        what.to_edge(RIGHT, buff=0.5)
        what_arrow = Arrow(
            what.get_left(), label_group.get_right(),
            buff=0.2, stroke_width=3
        )
        self.play(
            FadeIn(what, shift=LEFT),
            GrowArrow(what_arrow),
            run_time=0.8
        )
        self.bring_to_front(label_group)

        # 10. Dọn dẹp & hiển thị Object Detector
        self.play(
            FadeOut(where), FadeOut(what),
            FadeOut(where_arrow), FadeOut(what_arrow),
            run_time=0.5
        )

        detector_box = RoundedRectangle(
            width=4.0, height=1.3, corner_radius=0.2, stroke_width=3
        )
        detector_text = Text("Object Detector", font_size=34)
        detector_text.move_to(detector_box)
        detector = VGroup(detector_box, detector_text)

        self.play(
            FadeOut(dog), FadeOut(image_frame),
            FadeOut(bounding_box), FadeOut(label_group),
            run_time=0.6
        )
        self.play(FadeIn(detector, scale=0.8), run_time=0.8)
        self.wait(0.3)


class Scene2_TraditionalYOLO(Scene):
    def construct(self):
        self.add_sound("voice/02_yolo.mp3")

        title = Text("Traditional YOLO", font_size=46)
        self.play(Write(title), run_time=0.9)
        self.play(
            title.animate.scale(0.65).to_edge(UP, buff=0.35),
            run_time=0.6
        )

        image_frame = RoundedRectangle(
            width=6.5, height=3.7, corner_radius=0.15, stroke_width=3
        )
        image_frame.shift(LEFT * 2.7 + DOWN * 0.2)

        dog = ImageMobject("assets/dog.png")
        dog.set_height(2.8)
        dog.move_to(image_frame.get_center())

        self.play(
            Create(image_frame),
            FadeIn(dog, scale=0.9),
            run_time=1.0
        )

        yolo_box = RoundedRectangle(
            width=3.4, height=1.4, corner_radius=0.2, stroke_width=3
        )
        yolo_box.shift(RIGHT * 2.6 + DOWN * 0.2)
        yolo_text = Text("YOLO", font_size=42)
        yolo_text.move_to(yolo_box)
        yolo = VGroup(yolo_box, yolo_text)

        arrow_in = Arrow(
            image_frame.get_right(), yolo_box.get_left(),
            buff=0.2, stroke_width=3
        )

        self.play(
            GrowArrow(arrow_in),
            FadeIn(yolo, scale=0.8),
            run_time=0.8
        )

        bounding_box = SurroundingRectangle(
            dog, buff=0.05, stroke_width=4, color=YELLOW
        )
        self.play(Create(bounding_box), run_time=0.7)

        output_box = RoundedRectangle(
            width=3.8, height=1.1, corner_radius=0.15, stroke_width=2
        )
        output_box.shift(RIGHT * 2.6 + UP * 1.65)
        output_text = Text("Bounding Box", font_size=28)
        output_text.move_to(output_box)
        output = VGroup(output_box, output_text)

        arrow_box = Arrow(
            yolo_box.get_top(), output_box.get_bottom(),
            buff=0.15, stroke_width=3
        )

        self.play(
            GrowArrow(arrow_box),
            FadeIn(output, shift=DOWN),
            run_time=0.8
        )

        class_box = RoundedRectangle(
            width=3.8, height=1.1, corner_radius=0.15, stroke_width=2
        )
        class_box.shift(RIGHT * 2.6 + DOWN * 2.05)
        class_text = Text("Object Class", font_size=28)
        class_text.move_to(class_box)
        class_group = VGroup(class_box, class_text)

        arrow_class = Arrow(
            yolo_box.get_bottom(), class_box.get_top(),
            buff=0.15, stroke_width=3
        )

        self.play(
            GrowArrow(arrow_class),
            FadeIn(class_group, shift=UP),
            run_time=0.8
        )

        dog_class = Text("dog", font_size=32, color=YELLOW)
        dog_class.move_to(class_box)

        self.play(Transform(class_text, dog_class), run_time=0.6)

        vocabulary = Text("Predefined Vocabulary", font_size=34)
        vocabulary.to_edge(DOWN, buff=0.35)

        vocab_line = Line(LEFT * 2.8, RIGHT * 2.8, stroke_width=2)
        vocab_line.next_to(vocabulary, UP, buff=0.15)

        self.play(
            FadeIn(vocabulary, shift=UP),
            Create(vocab_line),
            run_time=0.9
        )
        self.wait(0.5)


class Scene3_FixedVocabulary(Scene):
    def construct(self):
        self.add_sound("voice/03_fixed_vocab.mp3")

        title = Text("Fixed Vocabulary", font_size=42)
        title.to_edge(UP, buff=0.35)
        self.play(Write(title), run_time=0.7)

        intro = Text("YOLO has been trained to recognize:", font_size=30)
        intro.next_to(title, DOWN, buff=0.45)
        self.play(FadeIn(intro), run_time=0.6)

        def create_object(image_path, label_text, image_height=1.4):
            image = ImageMobject(image_path)
            image.set_height(image_height)
            label = Text(label_text, font_size=25)
            label.next_to(image, DOWN, buff=0.12)
            return Group(image, label)

        dog_group = create_object("assets/dog.png", "dog", 1.40)
        cat_group = create_object("assets/cat.png", "cat", 1.40)
        car_group = create_object("assets/car.png", "car", 1.25)
        person_group = create_object("assets/person.png", "person", 1.40)

        objects = Group(dog_group, cat_group, car_group, person_group)
        objects.arrange(RIGHT, buff=0.55)
        objects.move_to(DOWN * 0.65)

        self.play(FadeIn(dog_group, shift=UP * 0.25), run_time=0.5)
        self.play(FadeIn(cat_group, shift=UP * 0.25), run_time=0.5)
        self.play(FadeIn(car_group, shift=UP * 0.25), run_time=0.5)
        self.play(FadeIn(person_group, shift=UP * 0.25), run_time=0.5)

        vocabulary_box = SurroundingRectangle(objects, buff=0.30, stroke_width=2)
        vocabulary_text = Text("What YOLO knows", font_size=28)
        vocabulary_text.next_to(vocabulary_box, DOWN, buff=0.22)

        self.play(
            Create(vocabulary_box),
            FadeIn(vocabulary_text),
            run_time=0.8
        )
        self.wait(0.5)

        self.play(
            FadeOut(vocabulary_box), FadeOut(vocabulary_text),
            FadeOut(intro), FadeOut(objects),
            run_time=0.7
        )

        question = Text("But what happens if we ask it to detect", font_size=30)
        question2 = Text("something outside this vocabulary?", font_size=30)
        question_group = VGroup(question, question2).arrange(DOWN, buff=0.25)
        question_group.move_to(ORIGIN)

        self.play(FadeIn(question_group, shift=DOWN), run_time=1.0)
        self.wait(0.5)
        self.play(FadeOut(question_group), run_time=0.5)

        kite = ImageMobject("assets/kite.png")
        kite.set_height(2.60)
        kite_label = Text("kite", font_size=30)
        kite_label.next_to(kite, DOWN, buff=0.18)

        kite_group = Group(kite, kite_label)
        kite_group.move_to(UP * 0.45)

        self.play(FadeIn(kite_group, scale=0.7), run_time=1.0)
        self.play(kite_group.animate.scale(1.06), run_time=0.4)
        self.play(kite_group.animate.scale(1 / 1.06), run_time=0.3)

        detector_box = RoundedRectangle(
            width=4.8, height=1.15, corner_radius=0.15, stroke_width=2.5
        )
        detector_box.move_to(DOWN * 2.35)
        detector_text = Text("Traditional Detector", font_size=29)
        detector_text.move_to(detector_box)
        detector = Group(detector_box, detector_text)

        self.play(kite_group.animate.shift(UP * 0.45), run_time=0.5)

        arrow = Arrow(
            kite_group.get_bottom(), detector_box.get_top(),
            buff=0.18, stroke_width=2.5, max_tip_length_to_length_ratio=0.15
        )

        self.play(GrowArrow(arrow), run_time=0.5)
        self.play(FadeIn(detector, scale=0.85), run_time=0.7)

        unavailable = Text("Class not available", font_size=34)
        unavailable.next_to(detector_box, DOWN, buff=0.25)

        self.play(FadeIn(unavailable, shift=UP), run_time=0.8)

        cross = Cross(kite, stroke_width=3)
        self.play(Create(cross), run_time=0.6)
        self.wait(0.8)