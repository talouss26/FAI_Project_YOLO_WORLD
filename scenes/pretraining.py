from manim import *
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from common.theme import *


class PretrainingScene(Scene):
    """
    Pre-training
    Final visual pass.

    Target duration: ~85–90 seconds.
    Changes:
    - larger objects/text for 480p preview and 1080p final
    - less empty space
    - no long frozen composition
    - formula stays readable without raw underscores
    - pseudo-label pipeline is larger and cleaner
    """

    def construct(self):
        self.opening()
        self.region_text_story()
        self.pseudo_labeling_story()
        self.bridge_to_results()

    # ------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------
    def clear_all(self, run_time=0.45):
        if self.mobjects:
            self.play(
                *[FadeOut(m) for m in list(self.mobjects)],
                run_time=run_time
            )

    def section_heading(self, number, text):
        n = Text(
            str(number),
            font=FONT,
            font_size=24,
            color=BG,
            weight=BOLD,
        )
        circle = Circle(
            radius=0.26,
            stroke_width=0,
            fill_color=ACCENT,
            fill_opacity=1,
        )
        n.move_to(circle)

        label = Text(
            text,
            font=FONT,
            font_size=27,
            color=FG,
            weight=MEDIUM,
        )

        group = VGroup(VGroup(circle, n), label).arrange(
            RIGHT, buff=0.20
        )
        group.to_edge(UP, buff=0.28).to_edge(LEFT, buff=0.48)
        return group

    def subscript_term(self, base_text, sub_text, color=FG):
        base = Text(
            base_text,
            font=FONT,
            font_size=31,
            color=color,
            weight=MEDIUM,
        )
        sub = Text(
            sub_text,
            font=FONT,
            font_size=14,
            color=color,
        )
        sub.next_to(base, DR, buff=0.005)
        sub.shift(UP * 0.09)
        return VGroup(base, sub)

    def loss_formula(self):
        lhs = body("L =", FG, 30, MEDIUM)
        lcon = self.subscript_term("L", "con")
        plus1 = body("+", FG, 30, MEDIUM)

        lam = Text(
            "λ",
            font=FONT,
            font_size=32,
            color=FG,
            weight=MEDIUM
        )
        lam_i = body("I", FG, 14)
        lam_i.next_to(lam, DR, buff=0.005).shift(UP * 0.09)
        lambda_term = VGroup(lam, lam_i)

        left_p = body("(", FG, 31)
        liou = self.subscript_term("L", "iou")
        plus2 = body("+", FG, 30, MEDIUM)
        ldfl = self.subscript_term("L", "dfl")
        right_p = body(")", FG, 31)

        formula = VGroup(
            lhs, lcon, plus1, lambda_term,
            left_p, liou, plus2, ldfl, right_p
        ).arrange(RIGHT, buff=0.13)

        box = soft_box(
            formula.width + 0.62,
            formula.height + 0.38,
            PURPLE,
            0.09
        )
        formula.move_to(box)
        return VGroup(box, formula)

    # ------------------------------------------------------------
    # Opening (~4 s)
    # ------------------------------------------------------------
    def opening(self):
        main = Text(
            "How does YOLO-World learn?",
            font=FONT,
            font_size=43,
            color=FG,
            weight=MEDIUM,
        )
        sub = Text(
            "Pre-training",
            font=FONT,
            font_size=22,
            color=MUTED,
        ).next_to(main, DOWN, buff=0.24)

        self.play(
            FadeIn(main, shift=UP * 0.12),
            FadeIn(sub, shift=UP * 0.12),
            run_time=0.8
        )
        self.wait(1.6)
        self.play(
            FadeOut(main),
            FadeOut(sub),
            run_time=0.55
        )

    # ------------------------------------------------------------
    # Part 1 — Region-text + contrastive learning (~44 s)
    # ------------------------------------------------------------
    def region_text_story(self):
        start = self.renderer.time

        heading = self.section_heading(
            1, "From fixed classes to REGION ↔ TEXT"
        )
        self.play(
            FadeIn(heading, shift=RIGHT * 0.08),
            run_time=0.7
        )

        # ---------- Beat A: class ID -> text ----------
        left_name = body(
            "Traditional YOLO", MUTED, 26, MEDIUM
        )
        right_name = body(
            "YOLO-World", ACCENT, 26, MEDIUM
        )

        left_pair = VGroup(
            body("B_i", FG, 43, MEDIUM),
            body(",", MUTED, 37),
            body("c_i", ACCENT_3, 43, MEDIUM),
        ).arrange(RIGHT, buff=0.14)

        right_pair = VGroup(
            body("B_i", FG, 43, MEDIUM),
            body(",", MUTED, 37),
            body("t_i", ACCENT, 43, MEDIUM),
        ).arrange(RIGHT, buff=0.14)

        left_group = VGroup(
            left_name, left_pair
        ).arrange(DOWN, buff=0.25).shift(
            LEFT * 3.15 + UP * 0.95
        )

        right_group = VGroup(
            right_name, right_pair
        ).arrange(DOWN, buff=0.25).shift(
            RIGHT * 3.15 + UP * 0.95
        )

        connector = Arrow(
            left_pair.get_right(),
            right_pair.get_left(),
            buff=0.30,
            color=ACCENT_2,
            stroke_width=4.5,
        )

        self.play(
            FadeIn(left_group, shift=UP * 0.08),
            run_time=0.8
        )
        self.wait(1.1)

        self.play(
            Create(connector),
            FadeIn(right_group, shift=UP * 0.08),
            run_time=0.9
        )
        self.wait(0.8)

        self.play(
            Indicate(left_pair[2], color=ACCENT_3),
            run_time=1.1
        )
        self.wait(0.6)

        self.play(
            Indicate(right_pair[2], color=ACCENT),
            run_time=1.1
        )
        self.wait(1.0)

        text_types = VGroup(
            pill("category", ACCENT_2, 2.0, 20),
            pill("noun phrase", ACCENT_3, 2.25, 20),
            pill("description", PURPLE, 2.15, 20),
        ).arrange(RIGHT, buff=0.24).shift(DOWN * 0.48)

        self.play(
            LaggedStart(
                *[
                    FadeIn(x, shift=UP * 0.07)
                    for x in text_types
                ],
                lag_ratio=0.16
            ),
            run_time=1.2
        )
        self.wait(1.8)

        # ---------- Beat B: unify data sources ----------
        self.play(
            left_group.animate.scale(0.82).shift(UP * 0.10),
            right_group.animate.scale(0.82).shift(UP * 0.10),
            FadeOut(connector),
            FadeOut(text_types),
            run_time=0.7
        )

        sources = VGroup(
            pill("Detection", MUTED, 2.05, 19),
            pill("Grounding", MUTED, 2.05, 19),
            pill("Image-text", MUTED, 2.05, 19),
        ).arrange(DOWN, buff=0.22).shift(
            LEFT * 3.25 + DOWN * 1.50
        )

        target = pill(
            "Region ↔ Text pairs",
            ACCENT,
            3.25,
            22
        ).shift(RIGHT * 2.15 + DOWN * 1.50)

        arrows = VGroup(*[
            Arrow(
                s.get_right(),
                target.get_left(),
                buff=0.15,
                color=MUTED,
                stroke_width=2.8,
            )
            for s in sources
        ])

        self.play(
            FadeIn(sources, shift=RIGHT * 0.08),
            run_time=0.8
        )
        self.wait(0.7)

        self.play(
            LaggedStart(
                *[Create(a) for a in arrows],
                lag_ratio=0.16
            ),
            FadeIn(target),
            run_time=1.1
        )
        self.wait(0.8)

        self.play(
            Indicate(target, color=ACCENT),
            run_time=1.2
        )
        self.wait(1.3)

        self.play(
            FadeOut(left_group),
            FadeOut(right_group),
            FadeOut(sources),
            FadeOut(arrows),
            FadeOut(target),
            run_time=0.6
        )

        # ---------- Beat C: contrastive intuition ----------
        intuition_title = body(
            "Contrastive idea: prefer the correct text",
            FG,
            27,
            MEDIUM
        )
        intuition_title.next_to(
            heading,
            DOWN,
            buff=0.44,
            aligned_edge=LEFT
        )
        intuition_title.align_to(heading, LEFT)

        self.play(
            FadeIn(intuition_title, shift=UP * 0.06),
            run_time=0.7
        )

        region_box = soft_box(
            2.6, 1.55, ACCENT, 0.08
        ).shift(LEFT * 3.05 + DOWN * 0.10)

        region_label = body(
            "object region", FG, 23, MEDIUM
        ).move_to(region_box)
        region = VGroup(region_box, region_label)

        dog = pill(
            '"dog"', ACCENT_2, 1.75, 23
        ).shift(RIGHT * 2.75 + UP * 0.78)

        cat = pill(
            '"cat"', MUTED, 1.75, 23
        ).shift(RIGHT * 2.75 + DOWN * 0.05)

        car = pill(
            '"car"', MUTED, 1.75, 23
        ).shift(RIGHT * 2.75 + DOWN * 0.88)

        good_arrow = Arrow(
            region.get_right(),
            dog.get_left(),
            buff=0.14,
            color=ACCENT_2,
            stroke_width=4.5
        )
        bad_arrow_1 = Arrow(
            region.get_right(),
            cat.get_left(),
            buff=0.14,
            color=MUTED,
            stroke_width=2.2
        )
        bad_arrow_2 = Arrow(
            region.get_right(),
            car.get_left(),
            buff=0.14,
            color=MUTED,
            stroke_width=2.2
        )

        self.play(
            FadeIn(region),
            run_time=0.7
        )
        self.wait(0.6)

        self.play(
            LaggedStart(
                FadeIn(dog),
                FadeIn(cat),
                FadeIn(car),
                lag_ratio=0.15
            ),
            run_time=0.9
        )

        self.play(
            Create(good_arrow),
            Create(bad_arrow_1),
            Create(bad_arrow_2),
            run_time=1.0
        )
        self.wait(0.8)

        self.play(
            Indicate(dog, color=ACCENT_2),
            Indicate(good_arrow, color=ACCENT_2),
            run_time=1.1
        )
        self.wait(0.8)

        self.play(
            Indicate(cat, color=MUTED),
            Indicate(car, color=MUTED),
            run_time=1.0
        )
        self.wait(0.8)

        lcon = pill(
            "L_con", ACCENT, 1.55, 22
        ).shift(DOWN * 2.08 + LEFT * 0.65)

        lcon_note = body(
            "correct pair ↑   wrong pairs ↓",
            MUTED,
            21
        ).next_to(lcon, RIGHT, buff=0.22)

        self.play(
            FadeIn(lcon),
            FadeIn(lcon_note),
            run_time=0.7
        )
        self.wait(0.8)

        self.play(
            Indicate(good_arrow, color=ACCENT_2),
            run_time=1.0
        )

        formula = self.loss_formula()
        formula.shift(DOWN * 2.88)

        self.play(
            FadeIn(formula, shift=UP * 0.06),
            run_time=0.8
        )
        self.wait(0.8)

        trusted = VGroup(
            pill("λ_I = 1", ACCENT_2, 1.75, 20),
            body("trusted boxes", ACCENT_2, 20),
        ).arrange(
            RIGHT, buff=0.18
        ).shift(LEFT * 2.75 + DOWN * 3.57)

        noisy = VGroup(
            pill("λ_I = 0", ACCENT_3, 1.75, 20),
            body("noisy pseudo boxes", ACCENT_3, 20),
        ).arrange(
            RIGHT, buff=0.18
        ).shift(RIGHT * 2.55 + DOWN * 3.57)

        self.play(
            FadeIn(trusted),
            run_time=0.6
        )
        self.play(
            Indicate(trusted, color=ACCENT_2),
            run_time=1.0
        )
        self.wait(0.5)

        self.play(
            FadeIn(noisy),
            run_time=0.6
        )
        self.play(
            Indicate(noisy, color=ACCENT_3),
            run_time=1.0
        )

        # Only a small residual wait should remain.
        pad_section(self, start, 44.0)
        self.clear_all()

    # ------------------------------------------------------------
    # Part 2 — Pseudo labeling (~37 s)
    # ------------------------------------------------------------
    def pseudo_labeling_story(self):
        start = self.renderer.time

        heading = self.section_heading(
            2,
            "How caption-only data becomes REGION ↔ TEXT"
        )
        self.play(
            FadeIn(heading, shift=RIGHT * 0.08),
            run_time=0.7
        )

        caption_box = soft_box(
            8.0, 1.0, PURPLE, 0.06
        ).shift(UP * 1.72)

        caption = Text(
            '"A child holds a red kite"',
            font=FONT,
            font_size=30,
            color=FG,
        ).move_to(caption_box)

        self.play(
            FadeIn(
                VGroup(caption_box, caption),
                shift=UP * 0.07
            ),
            run_time=0.8
        )
        self.wait(1.0)

        extract_label = body(
            "Extract noun phrases",
            MUTED,
            21,
            MEDIUM
        ).shift(UP * 1.05)

        child = pill(
            "child", ACCENT, 1.65, 22
        ).shift(LEFT * 1.15 + UP * 0.52)

        kite = pill(
            "kite", ACCENT_3, 1.55, 22
        ).shift(RIGHT * 1.15 + UP * 0.52)

        self.play(
            FadeIn(extract_label),
            run_time=0.5
        )
        self.wait(0.6)

        self.play(
            FadeIn(child, shift=DOWN * 0.07),
            FadeIn(kite, shift=DOWN * 0.07),
            run_time=0.8
        )
        self.play(
            Indicate(child, color=ACCENT),
            Indicate(kite, color=ACCENT_3),
            run_time=1.0
        )
        self.wait(0.7)

        detector = pill(
            "Open-vocabulary detector  (e.g. GLIP)",
            ACCENT_2,
            6.2,
            21
        ).shift(DOWN * 0.37)

        a1 = Arrow(
            VGroup(child, kite).get_bottom(),
            detector.get_top(),
            buff=0.18,
            color=MUTED,
            stroke_width=2.8
        )

        self.play(
            Create(a1),
            FadeIn(detector),
            run_time=0.8
        )
        self.play(
            Indicate(detector, color=ACCENT_2),
            run_time=1.0
        )
        self.wait(0.8)

        # Larger image illustration, slightly higher.
        image = soft_box(
            5.4, 1.9, MUTED, 0.035
        ).shift(LEFT * 0.85 + DOWN * 1.60)

        image_label = body(
            "image", MUTED, 19
        ).move_to(
            image.get_corner(UL)
            + RIGHT * 0.46
            + DOWN * 0.28
        )

        box_child = Rectangle(
            width=1.35,
            height=1.00,
            stroke_color=ACCENT,
            stroke_width=2.5
        ).shift(LEFT * 2.0 + DOWN * 1.62)

        lab_child = body(
            "child", ACCENT, 19, MEDIUM
        ).next_to(
            box_child, UP, buff=0.04
        )

        box_kite = Rectangle(
            width=1.45,
            height=0.90,
            stroke_color=ACCENT_3,
            stroke_width=2.5
        ).shift(RIGHT * 0.45 + DOWN * 1.47)

        lab_kite = body(
            "kite", ACCENT_3, 19, MEDIUM
        ).next_to(
            box_kite, UP, buff=0.04
        )

        a2 = Arrow(
            detector.get_bottom(),
            image.get_top(),
            buff=0.18,
            color=MUTED,
            stroke_width=2.8
        )

        self.play(
            Create(a2),
            FadeIn(image),
            FadeIn(image_label),
            run_time=0.8
        )
        self.wait(0.7)

        self.play(
            Create(box_child),
            FadeIn(lab_child),
            run_time=0.7
        )
        self.play(
            Create(box_kite),
            FadeIn(lab_kite),
            run_time=0.7
        )
        self.wait(0.7)

        filter_tag = pill(
            "CLIP + NMS",
            PURPLE,
            2.55,
            21
        ).shift(RIGHT * 3.25 + DOWN * 1.60)

        filter_arrow = Arrow(
            image.get_right(),
            filter_tag.get_left(),
            buff=0.18,
            color=PURPLE,
            stroke_width=3.2
        )

        self.play(
            Create(filter_arrow),
            FadeIn(filter_tag),
            run_time=0.8
        )
        self.play(
            Indicate(filter_tag, color=PURPLE),
            run_time=1.0
        )
        self.wait(0.8)

        output = pill(
            "cleaner region-text pairs",
            ACCENT,
            3.75,
            21
        ).move_to(DOWN * 2.88)

        self.play(
            FadeIn(output, shift=UP * 0.07),
            run_time=0.7
        )
        self.play(
            Indicate(output, color=ACCENT),
            run_time=1.0
        )
        self.wait(0.7)

        stats = body(
            "CC3M-Lite  •  246k images  •  821k pseudo annotations",
            MUTED,
            18
        ).move_to(DOWN * 3.48)

        self.play(
            FadeIn(stats),
            run_time=0.6
        )
        self.wait(1.0)

        # Narration beats instead of a long frozen hold.
        self.play(
            Indicate(child, color=ACCENT),
            Indicate(kite, color=ACCENT_3),
            run_time=0.9
        )
        self.wait(0.6)

        self.play(
            Indicate(box_child, color=ACCENT),
            Indicate(box_kite, color=ACCENT_3),
            run_time=0.9
        )
        self.wait(0.6)

        self.play(
            Indicate(filter_tag, color=PURPLE),
            run_time=0.9
        )
        self.wait(0.6)

        self.play(
            Indicate(output, color=ACCENT),
            run_time=0.9
        )

        pad_section(self, start, 37.0)
        self.clear_all()

    # ------------------------------------------------------------
    # Bridge (~5 s)
    # ------------------------------------------------------------
    def bridge_to_results(self):
        start = self.renderer.time

        q1 = Text(
            "Good training idea.",
            font=FONT,
            font_size=32,
            color=MUTED,
        )

        q2 = Text(
            "But does it actually work?",
            font=FONT,
            font_size=41,
            color=FG,
            weight=MEDIUM,
        ).next_to(q1, DOWN, buff=0.24)

        self.play(
            FadeIn(q1),
            run_time=0.6
        )
        self.wait(0.6)

        self.play(
            FadeIn(q2, shift=UP * 0.07),
            run_time=0.7
        )

        pad_section(self, start, 5.0)

        self.play(
            FadeOut(q1),
            FadeOut(q2),
            run_time=0.5
        )