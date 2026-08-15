from manim import *

class Scene6_Connection(Scene):
    def construct(self):
        self.add_sound("voice/06_architecture.mp3")

        main_title = Text(
            "How does the connection work?", font_size=36, weight=BOLD
        )
        main_title.to_edge(UP, buff=0.22)

        title_line = Line(LEFT * 2.0, RIGHT * 2.0, stroke_width=2)
        title_line.next_to(main_title, DOWN, buff=0.07)

        self.play(Write(main_title), Create(title_line), run_time=0.55)

        question = Text("How can an image region know which text", font_size=25, weight=BOLD)
        question2 = Text("corresponds to it?", font_size=25, weight=BOLD)

        question.move_to(UP * 1.10)
        question2.next_to(question, DOWN, buff=0.08)

        self.play(
            FadeIn(question, shift=UP * 0.08),
            FadeIn(question2, shift=UP * 0.08),
            run_time=0.55
        )

        image_box = RoundedRectangle(
            width=3.45, height=2.35, corner_radius=0.15, stroke_width=2.4
        )
        image_box.move_to(LEFT * 2.30 + DOWN * 0.72)

        image_label = Text("IMAGE REGION", font_size=20, weight=BOLD)
        image_label.move_to(image_box.get_center() + UP * 0.65)

        image_note = Text("visual content", font_size=19)
        image_note.move_to(image_box.get_center() + DOWN * 0.62)

        image_group = VGroup(image_box, image_label, image_note)

        question_mark = Text("?", font_size=43, weight=BOLD)
        question_mark.move_to(DOWN * 0.72)

        text_box = RoundedRectangle(
            width=3.45, height=2.35, corner_radius=0.15, stroke_width=2.4
        )
        text_box.move_to(RIGHT * 2.30 + DOWN * 0.72)

        text_label = Text("TEXT PROMPT", font_size=20, weight=BOLD)
        text_label.move_to(text_box.get_center() + UP * 0.65)

        prompt = Text("kite", font_size=36, weight=BOLD)
        prompt.move_to(text_box.get_center())

        text_note = Text("language information", font_size=19)
        text_note.move_to(text_box.get_center() + DOWN * 0.62)

        text_group = VGroup(text_box, text_label, prompt, text_note)

        self.play(
            FadeIn(image_group, scale=0.94),
            FadeIn(text_group, scale=0.94),
            FadeIn(question_mark, scale=0.85),
            run_time=0.75
        )
        self.wait(3.55)

        self.play(
            FadeOut(question), FadeOut(question2),
            FadeOut(image_group), FadeOut(text_group),
            FadeOut(question_mark),
            run_time=0.45
        )

        stream_title = Text("Two information streams", font_size=30, weight=BOLD)
        stream_title.move_to(UP * 1.28)
        self.play(FadeIn(stream_title, shift=UP * 0.08), run_time=0.50)

        image_source = RoundedRectangle(
            width=2.05, height=0.88, corner_radius=0.13, stroke_width=2.4
        )
        image_source.move_to(LEFT * 2.55 + UP * 0.30)
        image_source_text = Text("IMAGE", font_size=23, weight=BOLD)
        image_source_text.move_to(image_source)

        image_arrow = Arrow(
            image_source.get_right(), RIGHT * 0.10 + UP * 0.30,
            buff=0.12, stroke_width=2.4
        )

        visual_info = RoundedRectangle(
            width=3.20, height=0.88, corner_radius=0.13, stroke_width=2.4
        )
        visual_info.move_to(RIGHT * 1.60 + UP * 0.30)
        visual_info_text = Text("Visual information", font_size=22)
        visual_info_text.move_to(visual_info)

        text_source = RoundedRectangle(
            width=2.05, height=0.88, corner_radius=0.13, stroke_width=2.4
        )
        text_source.move_to(LEFT * 2.55 + DOWN * 1.05)
        text_source_text = Text("TEXT PROMPT", font_size=19, weight=BOLD)
        text_source_text.move_to(text_source)

        text_arrow = Arrow(
            text_source.get_right(), RIGHT * 0.10 + DOWN * 1.05,
            buff=0.12, stroke_width=2.4
        )

        language_info = RoundedRectangle(
            width=3.20, height=0.88, corner_radius=0.13, stroke_width=2.4
        )
        language_info.move_to(RIGHT * 1.60 + DOWN * 1.05)
        language_info_text = Text("Language information", font_size=20)
        language_info_text.move_to(language_info)

        visual_row = VGroup(
            image_source, image_source_text, image_arrow,
            visual_info, visual_info_text
        )
        language_row = VGroup(
            text_source, text_source_text, text_arrow,
            language_info, language_info_text
        )

        self.play(FadeIn(visual_row, scale=0.94), run_time=0.65)
        self.play(FadeIn(language_row, scale=0.94), run_time=0.65)
        self.wait(4.00)

        self.play(
            FadeOut(stream_title), FadeOut(visual_row), FadeOut(language_row),
            run_time=0.45
        )

        connect_title = Text("Connect the two representations", font_size=29, weight=BOLD)
        connect_title.move_to(UP * 1.30)
        self.play(FadeIn(connect_title, shift=UP * 0.08), run_time=0.50)

        visual_rep_box = RoundedRectangle(
            width=3.25, height=1.15, corner_radius=0.15, stroke_width=2.4
        )
        visual_rep_box.move_to(LEFT * 2.25 + UP * 0.25)
        visual_rep_text = Text("Visual\nrepresentation", font_size=21, line_spacing=0.82)
        visual_rep_text.move_to(visual_rep_box)

        language_rep_box = RoundedRectangle(
            width=3.25, height=1.15, corner_radius=0.15, stroke_width=2.4
        )
        language_rep_box.move_to(RIGHT * 2.25 + UP * 0.25)
        language_rep_text = Text("Language\nrepresentation", font_size=21, line_spacing=0.82)
        language_rep_text.move_to(language_rep_box)

        self.play(
            FadeIn(visual_rep_box), FadeIn(visual_rep_text),
            FadeIn(language_rep_box), FadeIn(language_rep_text),
            run_time=0.70
        )

        left_down_arrow = Arrow(
            visual_rep_box.get_bottom(), visual_rep_box.get_bottom() + DOWN * 0.50,
            buff=0.02, stroke_width=2.4
        )
        right_down_arrow = Arrow(
            language_rep_box.get_bottom(), language_rep_box.get_bottom() + DOWN * 0.50,
            buff=0.02, stroke_width=2.4
        )

        self.play(
            GrowArrow(left_down_arrow), GrowArrow(right_down_arrow),
            run_time=0.50
        )

        connection_label = Text("CONNECTION", font_size=20, weight=BOLD)
        connection_label.move_to(DOWN * 0.65)
        self.play(FadeIn(connection_label, shift=UP * 0.08), run_time=0.45)

        result_arrow = DoubleArrow(
            LEFT * 1.15 + DOWN * 1.32, RIGHT * 1.15 + DOWN * 1.32,
            buff=0.10, stroke_width=2.6
        )

        region_text = Text("image region", font_size=22, weight=BOLD)
        region_text.move_to(LEFT * 2.35 + DOWN * 1.32)

        concept_text = Text("kite", font_size=27, weight=BOLD)
        concept_text.move_to(RIGHT * 2.35 + DOWN * 1.32)

        self.play(
            FadeIn(region_text, shift=UP * 0.08),
            FadeIn(concept_text, shift=UP * 0.08),
            run_time=0.45
        )
        self.play(GrowFromCenter(result_arrow), run_time=0.55)

        result_label = Text("corresponding language concept", font_size=19)
        result_label.move_to(DOWN * 1.82)
        self.play(FadeIn(result_label, shift=UP * 0.08), run_time=0.45)
        self.wait(3.00)

        self.play(
            FadeOut(connect_title), FadeOut(visual_rep_box),
            FadeOut(visual_rep_text), FadeOut(language_rep_box),
            FadeOut(language_rep_text), FadeOut(left_down_arrow),
            FadeOut(right_down_arrow), FadeOut(connection_label),
            FadeOut(result_arrow), FadeOut(region_text),
            FadeOut(concept_text), FadeOut(result_label),
            run_time=0.45
        )

        next_box = RoundedRectangle(
            width=7.10, height=1.40, corner_radius=0.18, stroke_width=2.5
        )
        next_box.move_to(DOWN * 0.20)

        next_label = Text("Next", font_size=21, weight=BOLD)
        next_label.move_to(next_box.get_center() + UP * 0.32)

        next_text = Text("How is this connection built?", font_size=27, weight=BOLD)
        next_text.move_to(next_box.get_center() + DOWN * 0.25)

        self.play(
            FadeIn(next_box, scale=0.94),
            FadeIn(next_label),
            FadeIn(next_text, shift=UP * 0.08),
            run_time=0.70
        )
        self.wait(1.85)

 