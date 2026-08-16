import os
from manim import *

# ============================================================
# YOLO-WORLD (CVPR 2024)
# SECTION 3.1: Pre-training Formulation: Region-Text Pairs
# FULL AUDIO TIMING LOCKED: Total 47.0s (8s, 8s, 9s, 7s, 7s, 8s)
# ============================================================

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
VOICE_DIR = os.path.join(PROJECT_ROOT, "voice")
IMAGE_PATH = os.path.join(PROJECT_ROOT, "assets", "dog.png")
KITE_PATH = os.path.join(PROJECT_ROOT, "assets", "kite.png")


def clear_scene(scene, *mobjects):
    valid_objs = [obj for obj in mobjects if obj is not None]
    if valid_objs:
        scene.play(*[FadeOut(obj) for obj in valid_objs], run_time=0.5)


def create_vector_kite():
    """Tạo hình con diều bằng vector trong Manim khi không có file ảnh"""
    body = Polygon(
        UP * 1.1,
        RIGHT * 0.75,
        DOWN * 1.1,
        LEFT * 0.75,
        color=RED_B,
        fill_color=YELLOW,
        fill_opacity=0.9,
        stroke_width=3,
    )
    cross_v = Line(UP * 1.1, DOWN * 1.1, color=DARK_GRAY, stroke_width=2)
    cross_h = Line(
        LEFT * 0.75, RIGHT * 0.75, color=DARK_GRAY, stroke_width=2
    )
    tail = CubicBezier(
        DOWN * 1.1,
        DOWN * 1.5 + LEFT * 0.4,
        DOWN * 1.7 + RIGHT * 0.4,
        DOWN * 2.1 + LEFT * 0.2,
        color=RED_B,
        stroke_width=2.5,
    )
    ribbon1 = (
        Triangle(color=YELLOW, fill_color=YELLOW, fill_opacity=1)
        .scale(0.08)
        .move_to(DOWN * 1.4 + LEFT * 0.15)
    )
    ribbon2 = (
        Triangle(color=RED, fill_color=RED, fill_opacity=1)
        .scale(0.08)
        .move_to(DOWN * 1.8 + RIGHT * 0.18)
    )
    return VGroup(body, cross_v, cross_h, tail, ribbon1, ribbon2).scale(0.65)


class Scene_3_1(Scene):
    def construct(self):
        self.camera.background_color = "#111111"

        # Phát toàn bộ Audio 47s ngay từ giây 0
        full_audio_path = os.path.join(VOICE_DIR, "3_1.mp3")
        if os.path.exists(full_audio_path):
            self.add_sound(full_audio_path)
        else:
            print(f"[WARNING] Full audio missing: {full_audio_path}")

        # ====================================================
        # BEAT 1: Traditional Annotation (Tổng: 8.0s)
        # ====================================================
        title_b1 = Text("From Classes to Language", font_size=38, color=BLUE_B)
        title_b1.to_edge(UP, buff=0.6)

        image_frame = RoundedRectangle(
            width=4.8,
            height=3.2,
            corner_radius=0.15,
            stroke_width=2,
            color=WHITE,
        ).move_to(DOWN * 0.2)

        img_bg = Square(
            side_length=2.5, color="#222222", fill_color="#222222", fill_opacity=1
        ).move_to(image_frame.get_center())

        if os.path.exists(IMAGE_PATH):
            dog_img = ImageMobject(IMAGE_PATH)
            dog_img.scale_to_fit_height(2.4)
        else:
            dog_img = Square(side_length=2.0, color=GRAY, fill_opacity=0.3)
        dog_img.move_to(image_frame.get_center())

        bbox = Rectangle(
            width=2.1, height=2.1, stroke_width=4, color=YELLOW
        ).move_to(dog_img.get_center())

        label = Text("dog", font_size=32, color=YELLOW).next_to(
            image_frame, DOWN, buff=0.3
        )
        beat1_group = Group(image_frame, img_bg, dog_img, bbox, label)

        self.play(Write(title_b1), run_time=0.8)
        self.play(
            FadeIn(image_frame),
            FadeIn(img_bg),
            FadeIn(dog_img),
            Create(bbox),
            Write(label),
            run_time=1.2,
        )
        self.wait(5.5)  # 8.0s - 2.0s anim - 0.5s clear
        clear_scene(self, title_b1, beat1_group)

        # ====================================================
        # BEAT 2: Fixed Vocabulary Problem (Tổng: 8.0s)
        # ====================================================
        formula_b2 = MathTex(
            r"\Omega = \{ (B_i, c_i) \}_{i=1}^N", font_size=42
        ).to_edge(UP, buff=0.6)

        b_desc = VGroup(
            MathTex(r"B_i", font_size=32, color=YELLOW),
            Text("Bounding Box", font_size=20),
        ).arrange(DOWN, buff=0.1)

        c_desc = VGroup(
            MathTex(r"c_i", font_size=32, color=RED),
            Text("Category Label", font_size=20),
        ).arrange(DOWN, buff=0.1)

        desc_group = (
            VGroup(b_desc, c_desc)
            .arrange(RIGHT, buff=1.8)
            .next_to(formula_b2, DOWN, buff=0.4)
        )

        vocab_box = RoundedRectangle(
            width=3.6,
            height=2.8,
            corner_radius=0.15,
            stroke_width=3,
            color=RED_B,
        ).move_to(LEFT * 2.5 + DOWN * 1.5)

        vocab_title = Text(
            "FIXED VOCABULARY", font_size=18, color=RED_B
        ).next_to(vocab_box, UP, buff=0.2)
        vocab_items = (
            VGroup(
                Text("person", font_size=22),
                Text("dog", font_size=22),
                Text("car", font_size=22),
                Text("cat", font_size=22),
            )
            .arrange(DOWN, buff=0.15)
            .move_to(vocab_box.get_center())
        )

        kite_text = Text("kite", font_size=28, color=YELLOW)
        cross_mark = Text("✕", font_size=32, color=RED).next_to(
            kite_text, UP, buff=0.15
        )
        out_group = VGroup(kite_text, cross_mark).move_to(
            RIGHT * 3.2 + DOWN * 1.5
        )

        self.play(Write(formula_b2), FadeIn(desc_group), run_time=1.0)
        self.play(
            Create(vocab_box),
            Write(vocab_title),
            LaggedStart(
                *[Write(item) for item in vocab_items], lag_ratio=0.15
            ),
            run_time=1.2,
        )
        self.play(FadeIn(out_group), run_time=0.6)

        self.play(
            out_group.animate.move_to(
                vocab_box.get_right() + RIGHT * 0.8 + DOWN * 0.1
            ),
            run_time=0.8,
        )
        self.play(
            Indicate(vocab_box, color=RED),
            out_group.animate.move_to(RIGHT * 3.2 + DOWN * 1.5),
            run_time=0.6,
        )
        self.wait(3.3)  # 8.0s - 4.2s anim - 0.5s clear
        clear_scene(
            self,
            formula_b2,
            desc_group,
            vocab_box,
            vocab_title,
            vocab_items,
            out_group,
        )

        # ====================================================
        # BEAT 3: YOLO-World Reformulation (Tổng: 9.0s)
        # ====================================================
        title_b3 = Text(
            "YOLO-World Reformulation", font_size=38, color=GREEN_B
        ).to_edge(UP, buff=0.6)

        old_formula = MathTex(
            r"\Omega = \{ (B_i,", r"c_i", r") \}_{i=1}^N", font_size=46
        ).move_to(UP * 1.2)
        new_formula = MathTex(
            r"\Omega = \{ (B_i,", r"t_i", r") \}_{i=1}^N", font_size=46
        ).move_to(UP * 1.2)
        new_formula[1].set_color(GREEN)

        mapping_b = VGroup(
            MathTex(r"B_i", font_size=36, color=YELLOW),
            Text("Bounding Box", font_size=22),
        ).arrange(DOWN, buff=0.15)

        arrow_map = Arrow(LEFT, RIGHT, buff=0.3, color=WHITE)

        mapping_t = VGroup(
            MathTex(r"t_i", font_size=36, color=GREEN),
            Text("Text Description", font_size=22),
        ).arrange(DOWN, buff=0.15)

        pair_group = (
            VGroup(mapping_b, arrow_map, mapping_t)
            .arrange(RIGHT, buff=0.6)
            .move_to(DOWN * 0.8)
        )

        self.play(Write(title_b3), Write(old_formula), run_time=1.0)
        self.play(
            TransformMatchingShapes(old_formula, new_formula), run_time=1.2
        )
        self.play(FadeIn(pair_group), run_time=1.0)
        self.wait(5.3)  # 9.0s - 3.2s anim - 0.5s clear
        clear_scene(self, title_b3, new_formula, pair_group)

        # ====================================================
        # BEAT 4: Three Forms of Text (Tổng: 7.0s)
        # ====================================================
        title_b4 = Text(
            "Three Forms of Text", font_size=36, color=BLUE_B
        ).to_edge(UP, buff=0.6)

        cards_data = [
            ("CATEGORY", '"dog"', BLUE),
            ("NOUN PHRASE", '"black dog"', GREEN),
            ("DESCRIPTION", '"dog running\non grass"', ORANGE),
        ]

        card_mobjects = []
        for header, body, col in cards_data:
            c_box = RoundedRectangle(
                width=3.8,
                height=2.6,
                corner_radius=0.15,
                stroke_width=2,
                color=col,
            )
            c_head = Text(header, font_size=18, color=col)
            c_body = Text(body, font_size=20, color=WHITE, line_spacing=0.8)
            c_content = (
                VGroup(c_head, c_body)
                .arrange(DOWN, buff=0.35)
                .move_to(c_box.get_center())
            )
            card_mobjects.append(VGroup(c_box, c_content))

        cards_group = (
            VGroup(*card_mobjects).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.2)
        )

        self.play(Write(title_b4), run_time=0.8)
        self.play(
            LaggedStart(
                *[FadeIn(card, shift=UP * 0.3) for card in card_mobjects],
                lag_ratio=0.25,
            ),
            run_time=1.8,
        )
        self.wait(3.9)  # 7.0s - 2.6s anim - 0.5s clear
        clear_scene(self, title_b4, cards_group)

        # ====================================================
        # BEAT 5: Conceptual Transformation (Tổng: 7.0s)
        # ====================================================
        title_b5 = Text(
            "Flexible Region-Text Pairings", font_size=36, color=GREEN_B
        ).to_edge(UP, buff=0.6)

        region_box = Square(
            side_length=2.8, stroke_width=3, color=YELLOW
        ).move_to(LEFT * 3 + DOWN * 0.3)
        region_text = Text("IMAGE REGION", font_size=18, color=YELLOW).next_to(
            region_box, UP, buff=0.2
        )

        region_bg = Square(
            side_length=2.7, color="#222222", fill_color="#222222", fill_opacity=1
        ).move_to(region_box.get_center())

        # Kiểm tra file ảnh con diều, nếu không có sẽ tự tạo hình con diều bằng code
        if os.path.exists(KITE_PATH):
            concept_img = (
                ImageMobject(KITE_PATH)
                .scale_to_fit_height(2.2)
                .move_to(region_box.get_center())
            )
        else:
            concept_img = create_vector_kite().move_to(
                region_box.get_center() + UP * 0.1
            )

        double_arrow = DoubleArrow(
            LEFT, RIGHT, buff=0.3, color=WHITE, stroke_width=4
        ).move_to(ORIGIN + DOWN * 0.3)

        prompt1 = Text('"kite"', font_size=28, color=GREEN).move_to(
            RIGHT * 3 + DOWN * 0.3
        )
        prompt2 = Text('"red kite"', font_size=28, color=GREEN).move_to(
            RIGHT * 3 + DOWN * 0.3
        )
        prompt3 = Text(
            '"a kite flying in the sky"', font_size=22, color=GREEN
        ).move_to(RIGHT * 3 + DOWN * 0.3)

        self.play(
            Write(title_b5),
            Create(region_box),
            FadeIn(region_bg),
            Write(region_text),
            FadeIn(concept_img),
            GrowFromCenter(double_arrow),
            Write(prompt1),
            run_time=1.2,
        )
        self.wait(0.8)

        self.play(Transform(prompt1, prompt2), run_time=0.8)
        self.wait(0.8)

        self.play(Transform(prompt1, prompt3), run_time=0.8)
        self.wait(2.0)  # Total Beat 5: 1.2 + 0.8 + 0.8 + 0.8 + 0.8 + 2.0 + 0.6 = 7.0s

        self.play(
            FadeOut(title_b5),
            FadeOut(concept_img),
            FadeOut(region_bg),
            FadeOut(prompt1),
            run_time=0.6,
        )

        # ====================================================
        # BEAT 6: Smooth Transition to Question (Tổng: 8.0s)
        # ====================================================
        lang_label = Text("LANGUAGE", font_size=20, color=GREEN).move_to(
            RIGHT * 3 + DOWN * 0.3
        )

        self.play(
            region_box.animate.scale(0.6).move_to(LEFT * 2.2 + UP * 1.8),
            region_text.animate.scale(0.75).next_to(
                LEFT * 2.2 + UP * 1.8, UP, buff=0.1
            ),
            double_arrow.animate.scale(0.8).move_to(ORIGIN + UP * 1.8),
            lang_label.animate.move_to(RIGHT * 2.2 + UP * 1.8),
            run_time=1.0,
        )

        question = Text(
            "How can visual information\ninteract with language?",
            font_size=36,
            color=WHITE,
            line_spacing=0.8,
        ).move_to(DOWN * 0.8)

        self.play(Write(question), run_time=1.2)
        self.wait(6.8)  # 8.0s - 2.2s anim - 1.0s clears/end wait

        clear_scene(
            self,
            region_box,
            region_text,
            double_arrow,
            lang_label,
            question,
        )
        self.wait(0.5)

