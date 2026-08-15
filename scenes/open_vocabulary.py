from manim import *

class Scene4_OpenVocabulary(Scene):
    def construct(self):
        self.add_sound("voice/04_open_vocab.mp3")

        title = Text("Open Vocabulary", font_size=42, weight=BOLD)
        title.to_edge(UP, buff=0.28)

        underline = Line(LEFT * 2.05, RIGHT * 2.05, stroke_width=2)
        underline.next_to(title, DOWN, buff=0.10)

        self.play(Write(title), Create(underline), run_time=0.60)

        question = Text("What if we tell the detector what to find?", font_size=29)
        question.move_to(UP * 1.15)

        language_box = RoundedRectangle(
            width=2.65, height=0.90, corner_radius=0.15, stroke_width=2.5
        )
        language_text = Text("language", font_size=27)
        language_text.move_to(language_box)
        language = VGroup(language_box, language_text)
        language.move_to(LEFT * 3.15 + DOWN * 0.35)

        detector_box = RoundedRectangle(
            width=3.25, height=1.05, corner_radius=0.16, stroke_width=2.5
        )
        detector_text = Text("Object Detector", font_size=26)
        detector_text.move_to(detector_box)
        detector = VGroup(detector_box, detector_text)
        detector.move_to(RIGHT * 1.25 + DOWN * 0.35)

        language_arrow = Arrow(
            language.get_right(), detector.get_left(),
            buff=0.20, stroke_width=2.5
        )

        self.play(FadeIn(question, shift=UP * 0.10), run_time=0.55)
        self.play(
            FadeIn(language, shift=RIGHT * 0.12),
            FadeIn(detector, scale=0.90),
            run_time=0.65
        )
        self.play(GrowArrow(language_arrow), run_time=0.55)
        self.wait(1.15)

        self.play(
            FadeOut(question), FadeOut(language),
            FadeOut(detector), FadeOut(language_arrow),
            run_time=0.45
        )

        fixed_heading = Text("Classes are fixed in advance", font_size=30)
        fixed_heading.move_to(UP * 1.15)

        class_names = ["dog", "cat", "car", "person"]
        class_boxes = VGroup()
        for name in class_names:
            box = RoundedRectangle(
                width=1.60, height=0.70, corner_radius=0.12, stroke_width=2.2
            )
            label = Text(name, font_size=22)
            label.move_to(box)
            class_boxes.add(VGroup(box, label))

        class_boxes.arrange(RIGHT, buff=0.25)
        class_boxes.move_to(DOWN * 0.10)

        fixed_label = Text("fixed in advance", font_size=23)
        fixed_label.next_to(class_boxes, DOWN, buff=0.40)
        cross = Cross(class_boxes, stroke_width=3.0)

        self.play(FadeIn(fixed_heading), run_time=0.50)
        self.play(
            LaggedStart(
                *[FadeIn(item, shift=UP * 0.12) for item in class_boxes],
                lag_ratio=0.10
            ),
            run_time=0.85
        )
        self.play(FadeIn(fixed_label), run_time=0.40)
        self.play(Create(cross), run_time=0.45)
        self.wait(0.45)

        self.play(
            FadeOut(fixed_heading), FadeOut(class_boxes),
            FadeOut(fixed_label), FadeOut(cross),
            run_time=0.40
        )

        prompt_heading = Text("We provide a text prompt", font_size=31)
        prompt_heading.move_to(UP * 1.15)

        kite_prompt_box = RoundedRectangle(
            width=2.50, height=0.90, corner_radius=0.15, stroke_width=2.5
        )
        kite_prompt_text = Text("kite", font_size=29)
        kite_prompt_text.move_to(kite_prompt_box)
        kite_prompt = VGroup(kite_prompt_box, kite_prompt_text)

        backpack_prompt_box = RoundedRectangle(
            width=3.10, height=0.90, corner_radius=0.15, stroke_width=2.5
        )
        backpack_prompt_text = Text("backpack", font_size=29)
        backpack_prompt_text.move_to(backpack_prompt_box)
        backpack_prompt = VGroup(backpack_prompt_box, backpack_prompt_text)

        prompts = VGroup(kite_prompt, backpack_prompt)
        prompts.arrange(RIGHT, buff=0.70)
        prompts.move_to(DOWN * 0.15)

        self.play(FadeIn(prompt_heading, shift=UP * 0.10), run_time=0.50)
        self.play(
            FadeIn(kite_prompt, scale=0.80),
            FadeIn(backpack_prompt, scale=0.80),
            run_time=0.70
        )
        self.play(kite_prompt.animate.scale(1.06), run_time=0.25)
        self.play(kite_prompt.animate.scale(1 / 1.06), run_time=0.20)
        self.wait(0.55)

        self.play(FadeOut(prompt_heading), FadeOut(prompts), run_time=0.40)

        explanation = Text(
            "The prompt tells the detector what to search for", font_size=25
        )
        explanation.move_to(UP * 1.45)

        image_frame = RoundedRectangle(
            width=3.65, height=2.75, corner_radius=0.15, stroke_width=2.2
        )
        image_frame.move_to(LEFT * 3.65 + DOWN * 0.55)

        kite_image = ImageMobject("assets/kite.png")
        kite_image.set_height(2.15)
        kite_image.move_to(image_frame.get_center())

        image_group = Group(image_frame, kite_image)
        image_caption = Text("image", font_size=21)
        image_caption.next_to(image_frame, DOWN, buff=0.12)

        final_detector_box = RoundedRectangle(
            width=2.75, height=1.05, corner_radius=0.16, stroke_width=2.5
        )
        final_detector_text = Text("Object Detector", font_size=24)
        final_detector_text.move_to(final_detector_box)
        final_detector = VGroup(final_detector_box, final_detector_text)
        final_detector.move_to(DOWN * 0.55)

        final_prompt_box = RoundedRectangle(
            width=2.25, height=0.90, corner_radius=0.15, stroke_width=2.5
        )
        final_prompt_text = Text("kite", font_size=29)
        final_prompt_text.move_to(final_prompt_box)
        final_prompt = VGroup(final_prompt_box, final_prompt_text)
        final_prompt.move_to(RIGHT * 3.70 + DOWN * 0.05)

        prompt_caption = Text("text prompt", font_size=21)
        prompt_caption.next_to(final_prompt, DOWN, buff=0.12)

        prompt_arrow = Arrow(
            final_prompt.get_left(), final_detector.get_right(),
            buff=0.18, stroke_width=2.5
        )
        detector_arrow = Arrow(
            final_detector.get_left(), image_frame.get_right(),
            buff=0.18, stroke_width=2.5
        )

        detection_box = SurroundingRectangle(
            kite_image, buff=0.08, stroke_width=3.0
        )
        detection_label = Text("kite", font_size=20)
        detection_label.next_to(image_frame, UP, buff=0.10)
        detection_label.align_to(image_frame, LEFT)

        self.play(FadeIn(explanation, shift=UP * 0.08), run_time=0.50)
        self.play(
            FadeIn(image_group, scale=0.92),
            FadeIn(image_caption),
            run_time=0.65
        )
        self.play(FadeIn(final_detector, scale=0.90), run_time=0.60)
        self.play(
            FadeIn(final_prompt, scale=0.85),
            FadeIn(prompt_caption),
            run_time=0.60
        )
        self.play(GrowArrow(prompt_arrow), run_time=0.55)
        self.play(GrowArrow(detector_arrow), run_time=0.55)
        self.play(
            Create(detection_box),
            FadeIn(detection_label, shift=UP * 0.08),
            run_time=0.65
        )
        self.wait(3.00)

        self.play(
            FadeOut(explanation), FadeOut(image_caption),
            FadeOut(prompt_caption), FadeOut(detection_label),
            run_time=0.35
        )

        final_title = Text(
            "Open Vocabulary Object Detection", font_size=30, weight=BOLD
        )
        final_title.to_edge(DOWN, buff=0.28)

        self.play(FadeIn(final_title, shift=UP * 0.12), run_time=0.65)
        self.play(detection_box.animate.scale(1.05), run_time=0.25)
        self.play(detection_box.animate.scale(1 / 1.05), run_time=0.20)
        self.wait(1.80)


class Scene5_YOLOWorld(Scene):
    def construct(self):
        self.add_sound("voice/05_yoloworld.mp3")

        title = Text("YOLO-World", font_size=42, weight=BOLD)
        title.to_edge(UP, buff=0.25)

        underline = Line(LEFT * 1.65, RIGHT * 1.65, stroke_width=2)
        underline.next_to(title, DOWN, buff=0.08)

        self.play(Write(title), Create(underline), run_time=0.55)

        comparison_title = Text("An important comparison", font_size=31, weight=BOLD)
        comparison_title.move_to(UP * 1.30)
        self.play(FadeIn(comparison_title, shift=UP * 0.10), run_time=0.55)

        # Traditional Box
        traditional_box = RoundedRectangle(
            width=4.25, height=2.65, corner_radius=0.16, stroke_width=2.4
        )
        traditional_box.move_to(LEFT * 2.75 + DOWN * 0.75)

        traditional_title = Text("TRADITIONAL DETECTOR", font_size=21, weight=BOLD)
        traditional_title.move_to(traditional_box.get_center() + UP * 0.88)

        fixed_label = Text("Fixed vocabulary", font_size=26)
        fixed_label.move_to(traditional_box.get_center() + UP * 0.30)

        fixed_items = VGroup(
            Text("dog", font_size=22), Text("cat", font_size=22),
            Text("car", font_size=22), Text("person", font_size=22)
        ).arrange(RIGHT, buff=0.20)
        fixed_items.move_to(traditional_box.get_center() + DOWN * 0.28)

        fixed_note = Text("predefined classes", font_size=20)
        fixed_note.move_to(traditional_box.get_center() + DOWN * 0.88)

        # Open Vocabulary Box
        open_box = RoundedRectangle(
            width=4.25, height=2.65, corner_radius=0.16, stroke_width=2.4
        )
        open_box.move_to(RIGHT * 2.75 + DOWN * 0.75)

        open_title = Text("OPEN VOCABULARY", font_size=21, weight=BOLD)
        open_title.move_to(open_box.get_center() + UP * 0.88)

        flexible_label = Text("Flexible categories", font_size=26)
        flexible_label.move_to(open_box.get_center() + UP * 0.30)

        flexible_items = VGroup(
            Text("kite", font_size=22), Text("backpack", font_size=22),
            Text("helmet", font_size=22)
        ).arrange(RIGHT, buff=0.25)
        flexible_items.move_to(open_box.get_center() + DOWN * 0.28)

        flexible_note = Text("more flexible categories", font_size=20)
        flexible_note.move_to(open_box.get_center() + DOWN * 0.88)

        self.play(FadeIn(traditional_box), FadeIn(open_box), run_time=0.50)
        self.play(FadeIn(traditional_title), FadeIn(open_title), run_time=0.45)
        self.play(FadeIn(fixed_label), FadeIn(flexible_label), run_time=0.45)
        self.play(
            LaggedStart(
                *[FadeIn(item, shift=UP * 0.08) for item in fixed_items],
                lag_ratio=0.08
            ),
            run_time=0.60
        )
        self.play(
            LaggedStart(
                *[FadeIn(item, shift=UP * 0.08) for item in flexible_items],
                lag_ratio=0.08
            ),
            run_time=0.55
        )
        self.play(FadeIn(fixed_note), FadeIn(flexible_note), run_time=0.40)
        self.wait(2.85)

        self.play(
            FadeOut(comparison_title), FadeOut(traditional_box),
            FadeOut(traditional_title), FadeOut(fixed_label),
            FadeOut(fixed_items), FadeOut(fixed_note),
            FadeOut(open_box), FadeOut(open_title),
            FadeOut(flexible_label), FadeOut(flexible_items),
            FadeOut(flexible_note),
            run_time=0.50
        )

        framework_title = Text(
            "Bringing open vocabulary into YOLO", font_size=30, weight=BOLD
        )
        framework_title.move_to(UP * 1.25)
        self.play(FadeIn(framework_title, shift=UP * 0.10), run_time=0.55)

        yolo_box = RoundedRectangle(
            width=3.15, height=1.15, corner_radius=0.17, stroke_width=2.5
        )
        yolo_box.move_to(LEFT * 2.35 + DOWN * 0.05)
        yolo_text = Text("YOLO", font_size=34, weight=BOLD)
        yolo_text.move_to(yolo_box)
        yolo = VGroup(yolo_box, yolo_text)

        plus = Text("+", font_size=38)
        plus.move_to(DOWN * 0.05)

        vocab_box = RoundedRectangle(
            width=3.15, height=1.15, corner_radius=0.17, stroke_width=2.5
        )
        vocab_box.move_to(RIGHT * 2.35 + DOWN * 0.05)
        vocab_text = Text("Open Vocabulary", font_size=23)
        vocab_text.move_to(vocab_box)
        vocabulary = VGroup(vocab_box, vocab_text)

        self.play(
            FadeIn(yolo, scale=0.90),
            FadeIn(plus),
            FadeIn(vocabulary, scale=0.90),
            run_time=0.80
        )

        combine_arrow = Arrow(
            start=DOWN * 0.78, end=DOWN * 1.35, buff=0.04, stroke_width=2.5
        )
        self.play(GrowArrow(combine_arrow), run_time=0.45)

        yolo_world_box = RoundedRectangle(
            width=3.70, height=1.05, corner_radius=0.18, stroke_width=2.8
        )
        yolo_world_box.move_to(DOWN * 1.85)
        yolo_world_text = Text("YOLO-World", font_size=31, weight=BOLD)
        yolo_world_text.move_to(yolo_world_box)
        yolo_world = VGroup(yolo_world_box, yolo_world_text)

        self.play(FadeIn(yolo_world, scale=0.88), run_time=0.65)
        self.wait(3.40)

        self.play(
            FadeOut(framework_title), FadeOut(yolo), FadeOut(plus),
            FadeOut(vocabulary), FadeOut(combine_arrow), FadeOut(yolo_world),
            run_time=0.50
        )

        concept_title = Text(
            "Visual objects ↔ Language concepts", font_size=29, weight=BOLD
        )
        concept_title.move_to(UP * 1.38)
        self.play(FadeIn(concept_title, shift=UP * 0.10), run_time=0.55)

        image_panel = RoundedRectangle(
            width=4.25, height=3.25, corner_radius=0.16, stroke_width=2.4
        )
        image_panel.move_to(LEFT * 2.75 + DOWN * 0.55)

        image_caption = Text("VISUAL OBJECT", font_size=20, weight=BOLD)
        image_caption.move_to(image_panel.get_center() + UP * 1.20)

        kite = ImageMobject("assets/kite.png")
        kite.set_height(2.30)
        kite.move_to(image_panel.get_center() + DOWN * 0.15)
        image_group = Group(image_panel, image_caption, kite)

        language_panel = RoundedRectangle(
            width=4.25, height=3.25, corner_radius=0.16, stroke_width=2.4
        )
        language_panel.move_to(RIGHT * 2.75 + DOWN * 0.55)

        language_caption = Text("LANGUAGE CONCEPT", font_size=20, weight=BOLD)
        language_caption.move_to(language_panel.get_center() + UP * 1.20)

        kite_text = Text("kite", font_size=38, weight=BOLD)
        kite_text.move_to(language_panel.get_center() + DOWN * 0.05)

        concept_note = Text("a language concept", font_size=20)
        concept_note.move_to(language_panel.get_center() + DOWN * 0.82)

        language_group = VGroup(
            language_panel, language_caption, kite_text, concept_note
        )

        self.play(
            FadeIn(image_group, scale=0.92),
            FadeIn(language_group, scale=0.92),
            run_time=0.85
        )

        association_arrow = DoubleArrow(
            image_panel.get_right(), language_panel.get_left(),
            buff=0.18, stroke_width=2.5
        )
        self.play(GrowFromCenter(association_arrow), run_time=0.70)

        association_label = Text("associated", font_size=21)
        association_label.move_to(DOWN * 2.38)
        self.play(FadeIn(association_label, shift=UP * 0.08), run_time=0.45)

        kite_highlight = SurroundingRectangle(kite, buff=0.08, stroke_width=2.8)
        word_highlight = SurroundingRectangle(kite_text, buff=0.14, stroke_width=2.8)

        self.play(Create(kite_highlight), Create(word_highlight), run_time=0.65)
        self.play(association_arrow.animate.scale(1.05), run_time=0.25)
        self.play(association_arrow.animate.scale(1 / 1.05), run_time=0.20)

        final_label = Text("YOLO-World", font_size=31, weight=BOLD)
        final_label.to_edge(DOWN, buff=0.22)
        self.play(FadeIn(final_label, shift=UP * 0.10), run_time=0.60)
        self.wait(9.668)