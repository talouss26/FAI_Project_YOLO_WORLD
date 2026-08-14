from manim import *


class Scene1_ObjectDetection(Scene):

    def construct(self):

        # ==========================================================
        # VOICE
        # ==========================================================

        self.add_sound("voice/01_intro.mp3")

        # ==========================================================
        # 1. TITLE
        # ==========================================================

        title = Text(
            "Object Detection",
            font_size=48
        )

        self.play(
            Write(title),
            run_time=1.2
        )

        self.wait(0.6)

        # Đưa title lên trên
        self.play(
            title.animate
            .scale(0.65)
            .to_edge(UP, buff=0.35),
            run_time=1.0
        )

        # ==========================================================
        # 2. IMAGE FRAME
        # ==========================================================

        # ==========================
        # CHỈNH KÍCH THƯỚC KHUNG Ở ĐÂY
        # ==========================

        image_frame = RoundedRectangle(
            width=8.0,
            height=4.5,
            corner_radius=0.15,
            stroke_width=3
        )

        # Đẩy khung xuống một chút để không đụng title
        image_frame.shift(DOWN * 0.2)

        self.play(
            Create(image_frame),
            run_time=0.8
        )

        # ==========================================================
        # 3. DOG IMAGE
        # ==========================================================

        dog = ImageMobject(
            "assets/dog.png"
        )

        # ==========================
        # CHỈNH KÍCH THƯỚC ẢNH Ở ĐÂY
        # ==========================

        dog.set_height(3.3)

        # Đặt ảnh vào giữa khung
        dog.move_to(
            image_frame.get_center()
        )

        self.play(
            FadeIn(
                dog,
                scale=0.9
            ),
            run_time=1.0
        )

        # ==========================================================
        # 4. FOCUS ON DOG
        # ==========================================================

        focus = SurroundingRectangle(
            dog,
            buff=0.12,
            stroke_width=2
        )

        self.play(
            Create(focus),
            run_time=0.6
        )

        self.play(
            focus.animate.scale(1.08),
            run_time=0.4
        )

        self.play(
            FadeOut(focus),
            run_time=0.3
        )

        # ==========================================================
        # 5. BOUNDING BOX
        # ==========================================================

        bounding_box = SurroundingRectangle(
            dog,
            buff=0.05,
            stroke_width=4,
            color=YELLOW
        )

        self.play(
            Create(bounding_box),
            run_time=0.8
        )

        # ==========================================================
        # 6. "dog" LABEL
        # ==========================================================

        label_box = RoundedRectangle(
            width=1.25,
            height=0.45,
            corner_radius=0.08,
            stroke_width=2,
            color=YELLOW,
            fill_color=YELLOW,
            fill_opacity=1
        )

        label = Text(
            "dog",
            font_size=24,
            color=BLACK
        )

        label.move_to(label_box)

        label_group = VGroup(
            label_box,
            label
        )

        # ==========================================================
        # QUAN TRỌNG:
        # Đặt label lên TRÊN bounding box
        # ==========================================================

        label_group.next_to(
            bounding_box,
            UP,
            buff=0.05
        )

        # Đưa label lên layer trên cùng
        self.add(label_group)

        self.play(
            FadeIn(
                label_group,
                shift=DOWN
            ),
            run_time=0.7
        )

        # Đảm bảo label không bị bounding box che
        self.bring_to_front(label_group)

        # ==========================================================
        # 7. "WHERE?"
        # ==========================================================

        where = Text(
            "Where?",
            font_size=34
        )

        where.to_edge(
            LEFT,
            buff=0.5
        )

        where_arrow = Arrow(
            where.get_right(),
            bounding_box.get_left(),
            buff=0.2,
            stroke_width=3
        )

        self.play(
            FadeIn(
                where,
                shift=RIGHT
            ),
            GrowArrow(where_arrow),
            run_time=0.8
        )

        # ==========================================================
        # 8. "WHAT?"
        # ==========================================================

        what = Text(
            "What?",
            font_size=34
        )

        what.to_edge(
            RIGHT,
            buff=0.5
        )

        what_arrow = Arrow(
            what.get_left(),
            label_group.get_right(),
            buff=0.2,
            stroke_width=3
        )

        self.play(
            FadeIn(
                what,
                shift=LEFT
            ),
            GrowArrow(what_arrow),
            run_time=0.8
        )

        # Đảm bảo label vẫn ở trên cùng
        self.bring_to_front(label_group)

        # ==========================================================
        # 9. REMOVE WHERE / WHAT
        # ==========================================================

        self.play(
            FadeOut(where),
            FadeOut(what),
            FadeOut(where_arrow),
            FadeOut(what_arrow),
            run_time=0.5
        )

        # ==========================================================
        # 10. OBJECT DETECTOR
        # ==========================================================

        detector_box = RoundedRectangle(
            width=4.0,
            height=1.3,
            corner_radius=0.2,
            stroke_width=3
        )

        detector_text = Text(
            "Object Detector",
            font_size=34
        )

        detector_text.move_to(
            detector_box
        )

        detector = VGroup(
            detector_box,
            detector_text
        )

        # Xóa phần ảnh để chuyển sang detector
        self.play(
            FadeOut(dog),
            FadeOut(image_frame),
            FadeOut(bounding_box),
            FadeOut(label_group),
            run_time=0.6
        )

        self.play(
            FadeIn(
                detector,
                scale=0.8
            ),
            run_time=0.8
        )

        self.wait(0.3)

class Scene2_TraditionalYOLO(Scene):

    def construct(self):

        # ==========================================================
        # VOICE
        # 02_yolo.mp3 = 11.208 seconds
        # ==========================================================

        self.add_sound("voice/02_yolo.mp3")

        # ==========================================================
        # 1. TITLE
        # ==========================================================

        title = Text(
            "Traditional YOLO",
            font_size=46
        )

        self.play(
            Write(title),
            run_time=0.9
        )

        self.play(
            title.animate
            .scale(0.65)
            .to_edge(UP, buff=0.35),
            run_time=0.6
        )

        # ==========================================================
        # 2. INPUT IMAGE
        # ==========================================================

        image_frame = RoundedRectangle(
            width=6.5,
            height=3.7,
            corner_radius=0.15,
            stroke_width=3
        )

        image_frame.shift(LEFT * 2.7 + DOWN * 0.2)

        dog = ImageMobject(
            "assets/dog.png"
        )

        # Chỉnh kích thước ảnh tại đây
        dog.set_height(2.8)

        dog.move_to(
            image_frame.get_center()
        )

        self.play(
            Create(image_frame),
            FadeIn(dog, scale=0.9),
            run_time=1.0
        )

        # ==========================================================
        # 3. YOLO BOX
        # ==========================================================

        yolo_box = RoundedRectangle(
            width=3.4,
            height=1.4,
            corner_radius=0.2,
            stroke_width=3
        )

        yolo_box.shift(
            RIGHT * 2.6 + DOWN * 0.2
        )

        yolo_text = Text(
            "YOLO",
            font_size=42
        )

        yolo_text.move_to(yolo_box)

        yolo = VGroup(
            yolo_box,
            yolo_text
        )

        # Arrow image → YOLO
        arrow_in = Arrow(
            image_frame.get_right(),
            yolo_box.get_left(),
            buff=0.2,
            stroke_width=3
        )

        self.play(
            GrowArrow(arrow_in),
            FadeIn(yolo, scale=0.8),
            run_time=0.8
        )

        # ==========================================================
        # 4. BOUNDING BOX
        # ==========================================================

        bounding_box = SurroundingRectangle(
            dog,
            buff=0.05,
            stroke_width=4,
            color=YELLOW
        )

        self.play(
            Create(bounding_box),
            run_time=0.7
        )

        # ==========================================================
        # 5. OUTPUTS
        # ==========================================================

        output_box = RoundedRectangle(
            width=3.8,
            height=1.1,
            corner_radius=0.15,
            stroke_width=2
        )

        output_box.shift(
            RIGHT * 2.6 + UP * 1.65
        )

        output_text = Text(
            "Bounding Box",
            font_size=28
        )

        output_text.move_to(output_box)

        output = VGroup(
            output_box,
            output_text
        )

        arrow_box = Arrow(
            yolo_box.get_top(),
            output_box.get_bottom(),
            buff=0.15,
            stroke_width=3
        )

        self.play(
            GrowArrow(arrow_box),
            FadeIn(output, shift=DOWN),
            run_time=0.8
        )

        # ==========================================================
        # 6. OBJECT CLASS
        # ==========================================================

        class_box = RoundedRectangle(
            width=3.8,
            height=1.1,
            corner_radius=0.15,
            stroke_width=2
        )

        class_box.shift(
            RIGHT * 2.6 + DOWN * 2.05
        )

        class_text = Text(
            "Object Class",
            font_size=28
        )

        class_text.move_to(class_box)

        class_group = VGroup(
            class_box,
            class_text
        )

        arrow_class = Arrow(
            yolo_box.get_bottom(),
            class_box.get_top(),
            buff=0.15,
            stroke_width=3
        )

        self.play(
            GrowArrow(arrow_class),
            FadeIn(class_group, shift=UP),
            run_time=0.8
        )

        # ==========================================================
        # 7. SHOW "dog"
        # ==========================================================

        dog_class = Text(
            "dog",
            font_size=32,
            color=YELLOW
        )

        dog_class.move_to(class_box)

        self.play(
            Transform(
                class_text,
                dog_class
            ),
            run_time=0.6
        )

        # ==========================================================
        # 8. PREDEFINED VOCABULARY
        # ==========================================================

        vocabulary = Text(
            "Predefined Vocabulary",
            font_size=34
        )

        vocabulary.to_edge(
            DOWN,
            buff=0.35
        )

        vocab_line = Line(
            LEFT * 2.8,
            RIGHT * 2.8,
            stroke_width=2
        )

        vocab_line.next_to(
            vocabulary,
            UP,
            buff=0.15
        )

        self.play(
            FadeIn(
                vocabulary,
                shift=UP
            ),
            Create(vocab_line),
            run_time=0.9
        )

        # ==========================================================
        # 9. END
        # ==========================================================

        self.wait(0.5) 

 

class Scene3_FixedVocabulary(Scene):

    def construct(self):

        # ==========================================================
        # VOICE
        # ==========================================================

        self.add_sound("voice/03_fixed_vocab.mp3")

        # ==========================================================
        # TITLE
        # ==========================================================

        title = Text(
            "Fixed Vocabulary",
            font_size=42
        )

        title.to_edge(
            UP,
            buff=0.35
        )

        self.play(
            Write(title),
            run_time=0.7
        )

        # ==========================================================
        # INTRO
        # ==========================================================

        intro = Text(
            "YOLO has been trained to recognize:",
            font_size=30
        )

        intro.next_to(
            title,
            DOWN,
            buff=0.45
        )

        self.play(
            FadeIn(intro),
            run_time=0.6
        )

        # ==========================================================
        # FUNCTION CREATE OBJECT
        # ==========================================================

        def create_object(image_path, label_text, image_height=1.4):

            image = ImageMobject(
                image_path
            )

            image.set_height(
                image_height
            )

            label = Text(
                label_text,
                font_size=25
            )

            label.next_to(
                image,
                DOWN,
                buff=0.12
            )

            # IMPORTANT:
            # ImageMobject không phải VMobject
            # nên phải dùng Group thay vì VGroup
            group = Group(
                image,
                label
            )

            return group

        # ==========================================================
        # CREATE OBJECTS
        # ==========================================================

        dog_group = create_object(
            "assets/dog.png",
            "dog",
            1.40
        )

        cat_group = create_object(
            "assets/cat.png",
            "cat",
            1.40
        )

        car_group = create_object(
            "assets/car.png",
            "car",
            1.25
        )

        person_group = create_object(
            "assets/person.png",
            "person",
            1.40
        )

        # ==========================================================
        # ARRANGE OBJECTS
        # ==========================================================

        objects = Group(
            dog_group,
            cat_group,
            car_group,
            person_group
        )

        objects.arrange(
            RIGHT,
            buff=0.55
        )

        # Căn toàn bộ cụm vào giữa
        objects.move_to(
            DOWN * 0.65
        )

        # ==========================================================
        # SHOW OBJECTS
        # ==========================================================

        self.play(
            FadeIn(
                dog_group,
                shift=UP * 0.25
            ),
            run_time=0.5
        )

        self.play(
            FadeIn(
                cat_group,
                shift=UP * 0.25
            ),
            run_time=0.5
        )

        self.play(
            FadeIn(
                car_group,
                shift=UP * 0.25
            ),
            run_time=0.5
        )

        self.play(
            FadeIn(
                person_group,
                shift=UP * 0.25
            ),
            run_time=0.5
        )

        # ==========================================================
        # VOCABULARY BOX
        # ==========================================================

        vocabulary_box = SurroundingRectangle(
            objects,
            buff=0.30,
            stroke_width=2
        )

        vocabulary_text = Text(
            "What YOLO knows",
            font_size=28
        )

        vocabulary_text.next_to(
            vocabulary_box,
            DOWN,
            buff=0.22
        )

        self.play(
            Create(vocabulary_box),
            FadeIn(vocabulary_text),
            run_time=0.8
        )

        self.wait(0.5)

        # ==========================================================
        # TRANSITION
        # ==========================================================

        self.play(
            FadeOut(vocabulary_box),
            FadeOut(vocabulary_text),
            FadeOut(intro),
            FadeOut(objects),
            run_time=0.7
        )

        # ==========================================================
        # PART 3
        # ==========================================================

        question = Text(
            "But what happens if we ask it to detect",
            font_size=30
        )

        question2 = Text(
            "something outside this vocabulary?",
            font_size=30
        )

        question_group = VGroup(
            question,
            question2
        ).arrange(
            DOWN,
            buff=0.25
        )

        question_group.move_to(
            ORIGIN
        )

        self.play(
            FadeIn(
                question_group,
                shift=DOWN
            ),
            run_time=1.0
        )

        self.wait(0.5)

        self.play(
            FadeOut(question_group),
            run_time=0.5
        )

        # ==========================================================
        # PART 4 - KITE
        # ==========================================================

        kite = ImageMobject(
            "assets/kite.png"
        )

        kite.set_height(
            2.60
        )

        kite_label = Text(
            "kite",
            font_size=30
        )

        kite_label.next_to(
            kite,
            DOWN,
            buff=0.18
        )

        kite_group = Group(
            kite,
            kite_label
        )

        kite_group.move_to(
            UP * 0.45
        )

        self.play(
            FadeIn(
                kite_group,
                scale=0.7
            ),
            run_time=1.0
        )

        # ==========================================================
        # EMPHASIZE KITE
        # ==========================================================

        self.play(
            kite_group.animate.scale(1.06),
            run_time=0.4
        )

        self.play(
            kite_group.animate.scale(1 / 1.06),
            run_time=0.3
        )

        # ==========================================================
        # DETECTOR BOX
        # ==========================================================

        detector_box = RoundedRectangle(
            width=4.8,
            height=1.15,
            corner_radius=0.15,
            stroke_width=2.5
        )

        detector_box.move_to(
            DOWN * 2.35
        )

        detector_text = Text(
            "Traditional Detector",
            font_size=29
        )

        detector_text.move_to(
            detector_box
        )

        detector = Group(
            detector_box,
            detector_text
        )

        # ==========================================================
        # MOVE KITE UP
        # ==========================================================

        self.play(
            kite_group.animate.shift(
                UP * 0.45
            ),
            run_time=0.5
        )

        # ==========================================================
        # ARROW
        # ==========================================================

        arrow = Arrow(
            kite_group.get_bottom(),
            detector_box.get_top(),
            buff=0.18,
            stroke_width=2.5,
            max_tip_length_to_length_ratio=0.15
        )

        self.play(
            GrowArrow(arrow),
            run_time=0.5
        )

        # ==========================================================
        # DETECTOR
        # ==========================================================

        self.play(
            FadeIn(
                detector,
                scale=0.85
            ),
            run_time=0.7
        )

        # ==========================================================
        # UNAVAILABLE TEXT
        # ==========================================================

        unavailable = Text(
            "Class not available",
            font_size=34
        )

        unavailable.next_to(
            detector_box,
            DOWN,
            buff=0.25
        )

        self.play(
            FadeIn(
                unavailable,
                shift=UP
            ),
            run_time=0.8
        )

        # ==========================================================
        # CROSS KITE
        # ==========================================================

        cross = Cross(
            kite,
            stroke_width=3
        )

        self.play(
            Create(cross),
            run_time=0.6
        )

        # ==========================================================
        # FINAL HOLD
        # ==========================================================

        self.wait(0.8)


class Scene4_OpenVocabulary(Scene):

    def construct(self):

        # ==========================================================
        # VOICE
        # ==========================================================
        self.add_sound("voice/04_open_vocab.mp3")

        # ==========================================================
        # TITLE
        # ==========================================================
        title = Text(
            "Open Vocabulary",
            font_size=42,
            weight=BOLD,
        )
        title.to_edge(UP, buff=0.28)

        underline = Line(
            LEFT * 2.05,
            RIGHT * 2.05,
            stroke_width=2,
        )
        underline.next_to(title, DOWN, buff=0.10)

        self.play(
            Write(title),
            Create(underline),
            run_time=0.60,
        )

        # ==========================================================
        # PART 1
        # "So what if we could tell the detector what we want to
        #  find using language?"
        # ==========================================================
        question = Text(
            "What if we tell the detector what to find?",
            font_size=29,
        )
        question.move_to(UP * 1.15)

        language_box = RoundedRectangle(
            width=2.65,
            height=0.90,
            corner_radius=0.15,
            stroke_width=2.5,
        )
        language_text = Text(
            "language",
            font_size=27,
        )
        language_text.move_to(language_box)
        language = VGroup(language_box, language_text)
        language.move_to(LEFT * 3.15 + DOWN * 0.35)

        detector_box = RoundedRectangle(
            width=3.25,
            height=1.05,
            corner_radius=0.16,
            stroke_width=2.5,
        )
        detector_text = Text(
            "Object Detector",
            font_size=26,
        )
        detector_text.move_to(detector_box)
        detector = VGroup(detector_box, detector_text)
        detector.move_to(RIGHT * 1.25 + DOWN * 0.35)

        language_arrow = Arrow(
            language.get_right(),
            detector.get_left(),
            buff=0.20,
            stroke_width=2.5,
        )

        self.play(
            FadeIn(question, shift=UP * 0.10),
            run_time=0.55,
        )
        self.play(
            FadeIn(language, shift=RIGHT * 0.12),
            FadeIn(detector, scale=0.90),
            run_time=0.65,
        )
        self.play(
            GrowArrow(language_arrow),
            run_time=0.55,
        )
        self.wait(1.15)

        self.play(
            FadeOut(question),
            FadeOut(language),
            FadeOut(detector),
            FadeOut(language_arrow),
            run_time=0.45,
        )

        # ==========================================================
        # PART 2
        # "Instead of fixing the classes in advance..."
        # ==========================================================
        fixed_heading = Text(
            "Classes are fixed in advance",
            font_size=30,
        )
        fixed_heading.move_to(UP * 1.15)

        class_names = ["dog", "cat", "car", "person"]
        class_boxes = VGroup()

        for name in class_names:
            box = RoundedRectangle(
                width=1.60,
                height=0.70,
                corner_radius=0.12,
                stroke_width=2.2,
            )
            label = Text(name, font_size=22)
            label.move_to(box)
            class_boxes.add(VGroup(box, label))

        class_boxes.arrange(RIGHT, buff=0.25)
        class_boxes.move_to(DOWN * 0.10)

        fixed_label = Text(
            "fixed in advance",
            font_size=23,
        )
        fixed_label.next_to(class_boxes, DOWN, buff=0.40)

        cross = Cross(
            class_boxes,
            stroke_width=3.0,
        )

        self.play(
            FadeIn(fixed_heading),
            run_time=0.50,
        )
        self.play(
            LaggedStart(
                *[
                    FadeIn(item, shift=UP * 0.12)
                    for item in class_boxes
                ],
                lag_ratio=0.10,
            ),
            run_time=0.85,
        )
        self.play(
            FadeIn(fixed_label),
            run_time=0.40,
        )
        self.play(
            Create(cross),
            run_time=0.45,
        )
        self.wait(0.45)

        self.play(
            FadeOut(fixed_heading),
            FadeOut(class_boxes),
            FadeOut(fixed_label),
            FadeOut(cross),
            run_time=0.40,
        )

        # ==========================================================
        # PART 3
        # "we provide a text prompt, such as kite or backpack."
        # ==========================================================
        prompt_heading = Text(
            "We provide a text prompt",
            font_size=31,
        )
        prompt_heading.move_to(UP * 1.15)

        # IMPORTANT: no quotation marks, so there are no extra
        # characters around the word.
        kite_prompt_box = RoundedRectangle(
            width=2.50,
            height=0.90,
            corner_radius=0.15,
            stroke_width=2.5,
        )
        kite_prompt_text = Text(
            "kite",
            font_size=29,
        )
        kite_prompt_text.move_to(kite_prompt_box)
        kite_prompt = VGroup(kite_prompt_box, kite_prompt_text)

        backpack_prompt_box = RoundedRectangle(
            width=3.10,
            height=0.90,
            corner_radius=0.15,
            stroke_width=2.5,
        )
        backpack_prompt_text = Text(
            "backpack",
            font_size=29,
        )
        backpack_prompt_text.move_to(backpack_prompt_box)
        backpack_prompt = VGroup(
            backpack_prompt_box,
            backpack_prompt_text,
        )

        prompts = VGroup(
            kite_prompt,
            backpack_prompt,
        )
        prompts.arrange(RIGHT, buff=0.70)
        prompts.move_to(DOWN * 0.15)

        self.play(
            FadeIn(prompt_heading, shift=UP * 0.10),
            run_time=0.50,
        )
        self.play(
            FadeIn(kite_prompt, scale=0.80),
            FadeIn(backpack_prompt, scale=0.80),
            run_time=0.70,
        )
        self.play(
            kite_prompt.animate.scale(1.06),
            run_time=0.25,
        )
        self.play(
            kite_prompt.animate.scale(1 / 1.06),
            run_time=0.20,
        )
        self.wait(0.55)

        self.play(
            FadeOut(prompt_heading),
            FadeOut(prompts),
            run_time=0.40,
        )

        # ==========================================================
        # PART 4
        # "The detector can then use this prompt to search for the
        #  corresponding objects in the image."
        # ==========================================================

        # A short sentence stays at the top and does NOT overlap
        # with the diagram below.
        explanation = Text(
            "The prompt tells the detector what to search for",
            font_size=25,
        )
        explanation.move_to(UP * 1.45)

        # ----------------------------------------------------------
        # THREE-COLUMN LAYOUT
        # ----------------------------------------------------------
        # LEFT  = image
        # CENTER = detector
        # RIGHT = text prompt
        # ----------------------------------------------------------

        # IMAGE
        image_frame = RoundedRectangle(
            width=3.65,
            height=2.75,
            corner_radius=0.15,
            stroke_width=2.2,
        )
        image_frame.move_to(LEFT * 3.65 + DOWN * 0.55)

        kite_image = ImageMobject(
            "assets/kite.png"
        )
        kite_image.set_height(2.15)
        kite_image.move_to(image_frame.get_center())

        image_group = Group(
            image_frame,
            kite_image,
        )

        image_caption = Text(
            "image",
            font_size=21,
        )
        image_caption.next_to(
            image_frame,
            DOWN,
            buff=0.12,
        )

        # DETECTOR
        final_detector_box = RoundedRectangle(
            width=2.75,
            height=1.05,
            corner_radius=0.16,
            stroke_width=2.5,
        )
        final_detector_text = Text(
            "Object Detector",
            font_size=24,
        )
        final_detector_text.move_to(final_detector_box)

        final_detector = VGroup(
            final_detector_box,
            final_detector_text,
        )
        final_detector.move_to(
            DOWN * 0.55
        )

        # PROMPT
        final_prompt_box = RoundedRectangle(
            width=2.25,
            height=0.90,
            corner_radius=0.15,
            stroke_width=2.5,
        )
        final_prompt_text = Text(
            "kite",
            font_size=29,
        )
        final_prompt_text.move_to(final_prompt_box)

        final_prompt = VGroup(
            final_prompt_box,
            final_prompt_text,
        )
        final_prompt.move_to(
            RIGHT * 3.70 + DOWN * 0.05
        )

        prompt_caption = Text(
            "text prompt",
            font_size=21,
        )
        prompt_caption.next_to(
            final_prompt,
            DOWN,
            buff=0.12,
        )

        # ----------------------------------------------------------
        # ARROWS
        # ----------------------------------------------------------
        # Prompt -> Detector
        prompt_arrow = Arrow(
            final_prompt.get_left(),
            final_detector.get_right(),
            buff=0.18,
            stroke_width=2.5,
        )

        # Detector -> Image
        detector_arrow = Arrow(
            final_detector.get_left(),
            image_frame.get_right(),
            buff=0.18,
            stroke_width=2.5,
        )

        # ----------------------------------------------------------
        # DETECTION BOX
        # ----------------------------------------------------------
        detection_box = SurroundingRectangle(
            kite_image,
            buff=0.08,
            stroke_width=3.0,
        )

        detection_label = Text(
            "kite",
            font_size=20,
        )
        detection_label.next_to(
            image_frame,
            UP,
            buff=0.10,
        )
        detection_label.align_to(
            image_frame,
            LEFT,
        )

        # ----------------------------------------------------------
        # SHOW DIAGRAM IN ORDER
        # ----------------------------------------------------------
        self.play(
            FadeIn(explanation, shift=UP * 0.08),
            run_time=0.50,
        )

        # 1. Image
        self.play(
            FadeIn(image_group, scale=0.92),
            FadeIn(image_caption),
            run_time=0.65,
        )

        # 2. Detector
        self.play(
            FadeIn(final_detector, scale=0.90),
            run_time=0.60,
        )

        # 3. Prompt
        self.play(
            FadeIn(final_prompt, scale=0.85),
            FadeIn(prompt_caption),
            run_time=0.60,
        )

        # 4. Prompt -> Detector
        self.play(
            GrowArrow(prompt_arrow),
            run_time=0.55,
        )

        # 5. Detector -> Image
        self.play(
            GrowArrow(detector_arrow),
            run_time=0.55,
        )

        # 6. Detect the kite
        self.play(
            Create(detection_box),
            FadeIn(detection_label, shift=UP * 0.08),
            run_time=0.65,
        )

        self.wait(3.00)

        # ==========================================================
        # PART 5
        # "This is the idea behind open vocabulary object detection."
        # ==========================================================

        # Remove only temporary explanatory labels.
        self.play(
            FadeOut(explanation),
            FadeOut(image_caption),
            FadeOut(prompt_caption),
            FadeOut(detection_label),
            run_time=0.35,
        )

        final_title = Text(
            "Open Vocabulary Object Detection",
            font_size=30,
            weight=BOLD,
        )
        final_title.to_edge(
            DOWN,
            buff=0.28,
        )

        self.play(
            FadeIn(final_title, shift=UP * 0.12),
            run_time=0.65,
        )

        self.play(
            detection_box.animate.scale(1.05),
            run_time=0.25,
        )
        self.play(
            detection_box.animate.scale(1 / 1.05),
            run_time=0.20,
        )

        self.wait(1.80)


class Scene5_YOLOWorld(Scene):

    def construct(self):

        # ==========================================================
        # VOICE
        # ==========================================================

        self.add_sound("voice/05_yoloworld.mp3")

        # ==========================================================
        # MAIN TITLE
        # ==========================================================

        title = Text(
            "YOLO-World",
            font_size=42,
            weight=BOLD
        )
        title.to_edge(UP, buff=0.25)

        underline = Line(
            LEFT * 1.65,
            RIGHT * 1.65,
            stroke_width=2
        )
        underline.next_to(title, DOWN, buff=0.08)

        self.play(
            Write(title),
            Create(underline),
            run_time=0.55
        )

        # ==========================================================
        # PART 1
        # "This leads to an important comparison..."
        #
        # IMPORTANT LAYOUT:
        #
        #                 An important comparison
        #
        #   ┌──────────────────┐     ┌──────────────────┐
        #   │ TRADITIONAL      │     │ OPEN VOCABULARY  │
        #   │ DETECTOR         │     │                  │
        #   │                  │     │                  │
        #   │ Fixed vocabulary │     │ Flexible         │
        #   │ dog cat car ...  │     │ categories       │
        #   └──────────────────┘     └──────────────────┘
        #
        # The section labels are INSIDE the boxes, so they cannot
        # collide with the comparison title.
        # ==========================================================

        comparison_title = Text(
            "An important comparison",
            font_size=31,
            weight=BOLD
        )
        comparison_title.move_to(UP * 1.30)

        self.play(
            FadeIn(comparison_title, shift=UP * 0.10),
            run_time=0.55
        )

        # ---------------- LEFT BOX ----------------

        traditional_box = RoundedRectangle(
            width=4.25,
            height=2.65,
            corner_radius=0.16,
            stroke_width=2.4
        )
        traditional_box.move_to(
            LEFT * 2.75 + DOWN * 0.75
        )

        traditional_title = Text(
            "TRADITIONAL DETECTOR",
            font_size=21,
            weight=BOLD
        )
        traditional_title.move_to(
            traditional_box.get_center() + UP * 0.88
        )

        fixed_label = Text(
            "Fixed vocabulary",
            font_size=26
        )
        fixed_label.move_to(
            traditional_box.get_center() + UP * 0.30
        )

        fixed_items = VGroup(
            Text("dog", font_size=22),
            Text("cat", font_size=22),
            Text("car", font_size=22),
            Text("person", font_size=22)
        )
        fixed_items.arrange(RIGHT, buff=0.20)
        fixed_items.move_to(
            traditional_box.get_center() + DOWN * 0.28
        )

        fixed_note = Text(
            "predefined classes",
            font_size=20
        )
        fixed_note.move_to(
            traditional_box.get_center() + DOWN * 0.88
        )

        # ---------------- RIGHT BOX ----------------

        open_box = RoundedRectangle(
            width=4.25,
            height=2.65,
            corner_radius=0.16,
            stroke_width=2.4
        )
        open_box.move_to(
            RIGHT * 2.75 + DOWN * 0.75
        )

        open_title = Text(
            "OPEN VOCABULARY",
            font_size=21,
            weight=BOLD
        )
        open_title.move_to(
            open_box.get_center() + UP * 0.88
        )

        flexible_label = Text(
            "Flexible categories",
            font_size=26
        )
        flexible_label.move_to(
            open_box.get_center() + UP * 0.30
        )

        flexible_items = VGroup(
            Text("kite", font_size=22),
            Text("backpack", font_size=22),
            Text("helmet", font_size=22)
        )
        flexible_items.arrange(RIGHT, buff=0.25)
        flexible_items.move_to(
            open_box.get_center() + DOWN * 0.28
        )

        flexible_note = Text(
            "more flexible categories",
            font_size=20
        )
        flexible_note.move_to(
            open_box.get_center() + DOWN * 0.88
        )

        # ---------------- ANIMATE PART 1 ----------------

        self.play(
            FadeIn(traditional_box),
            FadeIn(open_box),
            run_time=0.50
        )

        self.play(
            FadeIn(traditional_title),
            FadeIn(open_title),
            run_time=0.45
        )

        self.play(
            FadeIn(fixed_label),
            FadeIn(flexible_label),
            run_time=0.45
        )

        self.play(
            LaggedStart(
                *[
                    FadeIn(item, shift=UP * 0.08)
                    for item in fixed_items
                ],
                lag_ratio=0.08
            ),
            run_time=0.60
        )

        self.play(
            LaggedStart(
                *[
                    FadeIn(item, shift=UP * 0.08)
                    for item in flexible_items
                ],
                lag_ratio=0.08
            ),
            run_time=0.55
        )

        self.play(
            FadeIn(fixed_note),
            FadeIn(flexible_note),
            run_time=0.40
        )

        self.wait(2.85)

        # Clear Part 1 completely
        self.play(
            FadeOut(comparison_title),
            FadeOut(traditional_box),
            FadeOut(traditional_title),
            FadeOut(fixed_label),
            FadeOut(fixed_items),
            FadeOut(fixed_note),
            FadeOut(open_box),
            FadeOut(open_title),
            FadeOut(flexible_label),
            FadeOut(flexible_items),
            FadeOut(flexible_note),
            run_time=0.50
        )

        # ==========================================================
        # PART 2
        # "YOLO World brings this idea directly into the YOLO
        #  framework."
        #
        #                 YOLO + Open Vocabulary
        #                           |
        #                           v
        #                       YOLO-World
        # ==========================================================

        framework_title = Text(
            "Bringing open vocabulary into YOLO",
            font_size=30,
            weight=BOLD
        )
        framework_title.move_to(UP * 1.25)

        self.play(
            FadeIn(framework_title, shift=UP * 0.10),
            run_time=0.55
        )

        yolo_box = RoundedRectangle(
            width=3.15,
            height=1.15,
            corner_radius=0.17,
            stroke_width=2.5
        )
        yolo_box.move_to(
            LEFT * 2.35 + DOWN * 0.05
        )

        yolo_text = Text(
            "YOLO",
            font_size=34,
            weight=BOLD
        )
        yolo_text.move_to(yolo_box)

        yolo = VGroup(
            yolo_box,
            yolo_text
        )

        plus = Text(
            "+",
            font_size=38
        )
        plus.move_to(
            DOWN * 0.05
        )

        vocab_box = RoundedRectangle(
            width=3.15,
            height=1.15,
            corner_radius=0.17,
            stroke_width=2.5
        )
        vocab_box.move_to(
            RIGHT * 2.35 + DOWN * 0.05
        )

        vocab_text = Text(
            "Open Vocabulary",
            font_size=23
        )
        vocab_text.move_to(vocab_box)

        vocabulary = VGroup(
            vocab_box,
            vocab_text
        )

        self.play(
            FadeIn(yolo, scale=0.90),
            FadeIn(plus),
            FadeIn(vocabulary, scale=0.90),
            run_time=0.80
        )

        combine_arrow = Arrow(
            start=DOWN * 0.78,
            end=DOWN * 1.35,
            buff=0.04,
            stroke_width=2.5
        )

        self.play(
            GrowArrow(combine_arrow),
            run_time=0.45
        )

        yolo_world_box = RoundedRectangle(
            width=3.70,
            height=1.05,
            corner_radius=0.18,
            stroke_width=2.8
        )
        yolo_world_box.move_to(
            DOWN * 1.85
        )

        yolo_world_text = Text(
            "YOLO-World",
            font_size=31,
            weight=BOLD
        )
        yolo_world_text.move_to(yolo_world_box)

        yolo_world = VGroup(
            yolo_world_box,
            yolo_world_text
        )

        self.play(
            FadeIn(yolo_world, scale=0.88),
            run_time=0.65
        )

        self.wait(3.40)

        # Clear Part 2
        self.play(
            FadeOut(framework_title),
            FadeOut(yolo),
            FadeOut(plus),
            FadeOut(vocabulary),
            FadeOut(combine_arrow),
            FadeOut(yolo_world),
            run_time=0.50
        )

        # ==========================================================
        # PART 3
        # "Instead of relying only on predefined classes, it allows
        #  visual objects to be associated with language concepts."
        #
        # IMPORTANT LAYOUT:
        #
        #              Visual objects ↔ Language concepts
        #
        #     ┌─────────────────┐       ┌─────────────────┐
        #     │ VISUAL OBJECT   │       │ LANGUAGE CONCEPT│
        #     │                 │ <───> │                 │
        #     │       kite      │       │       kite      │
        #     └─────────────────┘       └─────────────────┘
        #
        #                  associated
        #
        #                       YOLO-World
        #
        # The title is above both panels.
        # Captions are INSIDE panels.
        # No extra explanation line is placed between panels and
        # the final label.
        # ==========================================================

        concept_title = Text(
            "Visual objects ↔ Language concepts",
            font_size=29,
            weight=BOLD
        )
        concept_title.move_to(
            UP * 1.38
        )

        self.play(
            FadeIn(concept_title, shift=UP * 0.10),
            run_time=0.55
        )

        # ---------------- IMAGE PANEL ----------------

        image_panel = RoundedRectangle(
            width=4.25,
            height=3.25,
            corner_radius=0.16,
            stroke_width=2.4
        )
        image_panel.move_to(
            LEFT * 2.75 + DOWN * 0.55
        )

        image_caption = Text(
            "VISUAL OBJECT",
            font_size=20,
            weight=BOLD
        )
        image_caption.move_to(
            image_panel.get_center() + UP * 1.20
        )

        kite = ImageMobject(
            "assets/kite.png"
        )

        # Slightly larger because the source image contains
        # transparent/empty margins.
        kite.set_height(2.30)
        kite.move_to(
            image_panel.get_center() + DOWN * 0.15
        )

        # ImageMobject cannot be placed inside VGroup.
        # Group is intentionally used here.
        image_group = Group(
            image_panel,
            image_caption,
            kite
        )

        # ---------------- LANGUAGE PANEL ----------------

        language_panel = RoundedRectangle(
            width=4.25,
            height=3.25,
            corner_radius=0.16,
            stroke_width=2.4
        )
        language_panel.move_to(
            RIGHT * 2.75 + DOWN * 0.55
        )

        language_caption = Text(
            "LANGUAGE CONCEPT",
            font_size=20,
            weight=BOLD
        )
        language_caption.move_to(
            language_panel.get_center() + UP * 1.20
        )

        # Exactly "kite" — no quotation marks.
        kite_text = Text(
            "kite",
            font_size=38,
            weight=BOLD
        )
        kite_text.move_to(
            language_panel.get_center() + DOWN * 0.05
        )

        concept_note = Text(
            "a language concept",
            font_size=20
        )
        concept_note.move_to(
            language_panel.get_center() + DOWN * 0.82
        )

        language_group = VGroup(
            language_panel,
            language_caption,
            kite_text,
            concept_note
        )

        # ---------------- SHOW PANELS ----------------

        self.play(
            FadeIn(image_group, scale=0.92),
            FadeIn(language_group, scale=0.92),
            run_time=0.85
        )

        # ---------------- ASSOCIATION ARROW ----------------

        association_arrow = DoubleArrow(
            image_panel.get_right(),
            language_panel.get_left(),
            buff=0.18,
            stroke_width=2.5
        )

        self.play(
            GrowFromCenter(association_arrow),
            run_time=0.70
        )

        association_label = Text(
            "associated",
            font_size=21
        )
        association_label.move_to(
            DOWN * 2.38
        )

        self.play(
            FadeIn(
                association_label,
                shift=UP * 0.08
            ),
            run_time=0.45
        )

        # ---------------- HIGHLIGHT SAME CONCEPT ----------------

        kite_highlight = SurroundingRectangle(
            kite,
            buff=0.08,
            stroke_width=2.8
        )

        word_highlight = SurroundingRectangle(
            kite_text,
            buff=0.14,
            stroke_width=2.8
        )

        self.play(
            Create(kite_highlight),
            Create(word_highlight),
            run_time=0.65
        )

        self.play(
            association_arrow.animate.scale(1.05),
            run_time=0.25
        )

        self.play(
            association_arrow.animate.scale(1 / 1.05),
            run_time=0.20
        )

        # ---------------- FINAL LABEL ----------------

        final_label = Text(
            "YOLO-World",
            font_size=31,
            weight=BOLD
        )
        final_label.to_edge(
            DOWN,
            buff=0.22
        )

        self.play(
            FadeIn(
                final_label,
                shift=UP * 0.10
            ),
            run_time=0.60
        )

        # Hold final frame
        self.wait(9.668)
 

class Scene6_Connection(Scene):

    def construct(self):

        # ==========================================================
        # AUDIO
        # ==========================================================
        self.add_sound("voice/06_architecture.mp3")

        # ==========================================================
        # MAIN TITLE
        # ==========================================================

        main_title = Text(
            "How does the connection work?",
            font_size=36,
            weight=BOLD
        )
        main_title.to_edge(UP, buff=0.22)

        title_line = Line(
            LEFT * 2.0,
            RIGHT * 2.0,
            stroke_width=2
        )
        title_line.next_to(main_title, DOWN, buff=0.07)

        self.play(
            Write(main_title),
            Create(title_line),
            run_time=0.55
        )

        # ==========================================================
        # PART 1
        # IMPORTANT QUESTION
        #
        # The previous square + dot is REMOVED.
        # It was only an abstract placeholder for an image region
        # and did not add useful information.
        #
        # New layout:
        #
        #     How can an image region know which text
        #                 corresponds to it?
        #
        #       ┌─────────────┐       ┌─────────────┐
        #       │ IMAGE REGION│   ?   │ TEXT PROMPT │
        #       │             │       │     kite    │
        #       └─────────────┘       └─────────────┘
        # ==========================================================

        question = Text(
            "How can an image region know which text",
            font_size=25,
            weight=BOLD
        )
        question2 = Text(
            "corresponds to it?",
            font_size=25,
            weight=BOLD
        )

        question.move_to(UP * 1.10)
        question2.next_to(question, DOWN, buff=0.08)

        self.play(
            FadeIn(question, shift=UP * 0.08),
            FadeIn(question2, shift=UP * 0.08),
            run_time=0.55
        )

        # LEFT BOX
        image_box = RoundedRectangle(
            width=3.45,
            height=2.35,
            corner_radius=0.15,
            stroke_width=2.4
        )
        image_box.move_to(
            LEFT * 2.30 + DOWN * 0.72
        )

        image_label = Text(
            "IMAGE REGION",
            font_size=20,
            weight=BOLD
        )
        image_label.move_to(
            image_box.get_center() + UP * 0.65
        )

        image_note = Text(
            "visual content",
            font_size=19
        )
        image_note.move_to(
            image_box.get_center() + DOWN * 0.62
        )

        image_group = VGroup(
            image_box,
            image_label,
            image_note
        )

        # CENTER QUESTION MARK
        question_mark = Text(
            "?",
            font_size=43,
            weight=BOLD
        )
        question_mark.move_to(
            DOWN * 0.72
        )

        # RIGHT BOX
        text_box = RoundedRectangle(
            width=3.45,
            height=2.35,
            corner_radius=0.15,
            stroke_width=2.4
        )
        text_box.move_to(
            RIGHT * 2.30 + DOWN * 0.72
        )

        text_label = Text(
            "TEXT PROMPT",
            font_size=20,
            weight=BOLD
        )
        text_label.move_to(
            text_box.get_center() + UP * 0.65
        )

        prompt = Text(
            "kite",
            font_size=36,
            weight=BOLD
        )
        prompt.move_to(
            text_box.get_center()
        )

        text_note = Text(
            "language information",
            font_size=19
        )
        text_note.move_to(
            text_box.get_center() + DOWN * 0.62
        )

        text_group = VGroup(
            text_box,
            text_label,
            prompt,
            text_note
        )

        self.play(
            FadeIn(image_group, scale=0.94),
            FadeIn(text_group, scale=0.94),
            FadeIn(question_mark, scale=0.85),
            run_time=0.75
        )

        self.wait(3.55)

        self.play(
            FadeOut(question),
            FadeOut(question2),
            FadeOut(image_group),
            FadeOut(text_group),
            FadeOut(question_mark),
            run_time=0.45
        )

        # ==========================================================
        # PART 2
        # VISUAL + LANGUAGE INFORMATION
        #
        # Previous version had 3 horizontal columns and the final
        # labels were too close to the middle boxes.
        #
        # New layout uses TWO LARGE ROWS:
        #
        #          IMAGE
        #             ↓
        #     Visual information
        #
        #       TEXT PROMPT
        #             ↓
        #     Language information
        #
        # The "representation" labels are intentionally omitted
        # here because Part 3 introduces them explicitly.
        # ==========================================================

        stream_title = Text(
            "Two information streams",
            font_size=30,
            weight=BOLD
        )
        stream_title.move_to(UP * 1.28)

        self.play(
            FadeIn(stream_title, shift=UP * 0.08),
            run_time=0.50
        )

        # IMAGE
        image_source = RoundedRectangle(
            width=2.05,
            height=0.88,
            corner_radius=0.13,
            stroke_width=2.4
        )
        image_source.move_to(
            LEFT * 2.55 + UP * 0.30
        )

        image_source_text = Text(
            "IMAGE",
            font_size=23,
            weight=BOLD
        )
        image_source_text.move_to(image_source)

        image_arrow = Arrow(
            image_source.get_right(),
            RIGHT * 0.10 + UP * 0.30,
            buff=0.12,
            stroke_width=2.4
        )

        visual_info = RoundedRectangle(
            width=3.20,
            height=0.88,
            corner_radius=0.13,
            stroke_width=2.4
        )
        visual_info.move_to(
            RIGHT * 1.60 + UP * 0.30
        )

        visual_info_text = Text(
            "Visual information",
            font_size=22
        )
        visual_info_text.move_to(visual_info)

        # TEXT
        text_source = RoundedRectangle(
            width=2.05,
            height=0.88,
            corner_radius=0.13,
            stroke_width=2.4
        )
        text_source.move_to(
            LEFT * 2.55 + DOWN * 1.05
        )

        text_source_text = Text(
            "TEXT PROMPT",
            font_size=19,
            weight=BOLD
        )
        text_source_text.move_to(text_source)

        text_arrow = Arrow(
            text_source.get_right(),
            RIGHT * 0.10 + DOWN * 1.05,
            buff=0.12,
            stroke_width=2.4
        )

        language_info = RoundedRectangle(
            width=3.20,
            height=0.88,
            corner_radius=0.13,
            stroke_width=2.4
        )
        language_info.move_to(
            RIGHT * 1.60 + DOWN * 1.05
        )

        language_info_text = Text(
            "Language information",
            font_size=20
        )
        language_info_text.move_to(language_info)

        visual_row = VGroup(
            image_source,
            image_source_text,
            image_arrow,
            visual_info,
            visual_info_text
        )

        language_row = VGroup(
            text_source,
            text_source_text,
            text_arrow,
            language_info,
            language_info_text
        )

        self.play(
            FadeIn(visual_row, scale=0.94),
            run_time=0.65
        )

        self.play(
            FadeIn(language_row, scale=0.94),
            run_time=0.65
        )

        self.wait(4.00)

        self.play(
            FadeOut(stream_title),
            FadeOut(visual_row),
            FadeOut(language_row),
            run_time=0.45
        )

        # ==========================================================
        # PART 3
        # CONNECT THE REPRESENTATIONS
        #
        # Previous version:
        # "connection" overlapped the two boxes.
        #
        # New layout:
        #
        #       ┌─────────────┐       ┌─────────────┐
        #       │   Visual    │       │  Language   │
        #       │representation│      │representation│
        #       └──────┬──────┘       └──────┬──────┘
        #              ↓                     ↓
        #                 CONNECTION
        #                      ↓
        #             image region ↔ kite
        #                      ↓
        #       corresponding language concept
        #
        # Everything is separated vertically.
        # ==========================================================

        connect_title = Text(
            "Connect the two representations",
            font_size=29,
            weight=BOLD
        )
        connect_title.move_to(
            UP * 1.30
        )

        self.play(
            FadeIn(connect_title, shift=UP * 0.08),
            run_time=0.50
        )

        # LEFT REPRESENTATION
        visual_rep_box = RoundedRectangle(
            width=3.25,
            height=1.15,
            corner_radius=0.15,
            stroke_width=2.4
        )
        visual_rep_box.move_to(
            LEFT * 2.25 + UP * 0.25
        )

        visual_rep_text = Text(
            "Visual\nrepresentation",
            font_size=21,
            line_spacing=0.82
        )
        visual_rep_text.move_to(visual_rep_box)

        # RIGHT REPRESENTATION
        language_rep_box = RoundedRectangle(
            width=3.25,
            height=1.15,
            corner_radius=0.15,
            stroke_width=2.4
        )
        language_rep_box.move_to(
            RIGHT * 2.25 + UP * 0.25
        )

        language_rep_text = Text(
            "Language\nrepresentation",
            font_size=21,
            line_spacing=0.82
        )
        language_rep_text.move_to(language_rep_box)

        self.play(
            FadeIn(visual_rep_box),
            FadeIn(visual_rep_text),
            FadeIn(language_rep_box),
            FadeIn(language_rep_text),
            run_time=0.70
        )

        # VERTICAL ARROWS: no horizontal collision with label.
        left_down_arrow = Arrow(
            visual_rep_box.get_bottom(),
            visual_rep_box.get_bottom() + DOWN * 0.50,
            buff=0.02,
            stroke_width=2.4
        )

        right_down_arrow = Arrow(
            language_rep_box.get_bottom(),
            language_rep_box.get_bottom() + DOWN * 0.50,
            buff=0.02,
            stroke_width=2.4
        )

        self.play(
            GrowArrow(left_down_arrow),
            GrowArrow(right_down_arrow),
            run_time=0.50
        )

        # CONNECTION LABEL IS NOW BELOW BOTH BOXES.
        connection_label = Text(
            "CONNECTION",
            font_size=20,
            weight=BOLD
        )
        connection_label.move_to(
            DOWN * 0.65
        )

        self.play(
            FadeIn(connection_label, shift=UP * 0.08),
            run_time=0.45
        )

        # ---------------- ASSOCIATION RESULT ----------------

        result_arrow = DoubleArrow(
            LEFT * 1.15 + DOWN * 1.32,
            RIGHT * 1.15 + DOWN * 1.32,
            buff=0.10,
            stroke_width=2.6
        )

        region_text = Text(
            "image region",
            font_size=22,
            weight=BOLD
        )
        region_text.move_to(
            LEFT * 2.35 + DOWN * 1.32
        )

        concept_text = Text(
            "kite",
            font_size=27,
            weight=BOLD
        )
        concept_text.move_to(
            RIGHT * 2.35 + DOWN * 1.32
        )

        self.play(
            FadeIn(region_text, shift=UP * 0.08),
            FadeIn(concept_text, shift=UP * 0.08),
            run_time=0.45
        )

        self.play(
            GrowFromCenter(result_arrow),
            run_time=0.55
        )

        result_label = Text(
            "corresponding language concept",
            font_size=19
        )
        result_label.move_to(
            DOWN * 1.82
        )

        self.play(
            FadeIn(result_label, shift=UP * 0.08),
            run_time=0.45
        )

        self.wait(3.00)

        # Clear Part 3
        self.play(
            FadeOut(connect_title),
            FadeOut(visual_rep_box),
            FadeOut(visual_rep_text),
            FadeOut(language_rep_box),
            FadeOut(language_rep_text),
            FadeOut(left_down_arrow),
            FadeOut(right_down_arrow),
            FadeOut(connection_label),
            FadeOut(result_arrow),
            FadeOut(region_text),
            FadeOut(concept_text),
            FadeOut(result_label),
            run_time=0.45
        )

        # ==========================================================
        # PART 4
        # NEXT SECTION
        # ==========================================================

        next_box = RoundedRectangle(
            width=7.10,
            height=1.40,
            corner_radius=0.18,
            stroke_width=2.5
        )
        next_box.move_to(
            DOWN * 0.20
        )

        next_label = Text(
            "Next",
            font_size=21,
            weight=BOLD
        )
        next_label.move_to(
            next_box.get_center() + UP * 0.32
        )

        next_text = Text(
            "How is this connection built?",
            font_size=27,
            weight=BOLD
        )
        next_text.move_to(
            next_box.get_center() + DOWN * 0.25
        )

        self.play(
            FadeIn(next_box, scale=0.94),
            FadeIn(next_label),
            FadeIn(next_text, shift=UP * 0.08),
            run_time=0.70
        )

        self.wait(1.85)