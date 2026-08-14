from manim import *
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from common.theme import *


class ConclusionScene(Scene):
    """
    Person 3 — Demo + Conclusion
    Dynamic version: ~1:05–1:15 depending on Manim version.

    Goals:
    - no long blank/static moments
    - no pad_section()
    - no long self.wait()
    - keep all content inside the 16:9 safe area
    - change composition every few seconds
    """

    def construct(self):
        self.opening()
        self.user_vocabulary_story()
        self.referring_detection_story()
        self.final_takeaways()

    # ============================================================
    # Helpers
    # ============================================================
    def clear_scene(self, run_time=0.28):
        if self.mobjects:
            self.play(
                *[FadeOut(m) for m in list(self.mobjects)],
                run_time=run_time
            )

    def heading(self, number, text):
        circle = Circle(
            radius=0.24,
            stroke_width=0,
            fill_color=ACCENT,
            fill_opacity=1,
        )

        number_text = Text(
            str(number),
            font=FONT,
            font_size=22,
            color=BG,
            weight=BOLD,
        ).move_to(circle)

        label = Text(
            text,
            font=FONT,
            font_size=27,
            color=FG,
            weight=MEDIUM,
        )

        group = VGroup(
            VGroup(circle, number_text),
            label
        ).arrange(RIGHT, buff=0.18)

        group.to_edge(UP, buff=0.30)
        group.to_edge(LEFT, buff=0.48)
        return group

    def takeaway_card(self, title_text, sub_text, color):
        title = Text(
            title_text,
            font=FONT,
            font_size=24,
            color=color,
            weight=MEDIUM,
        )
        subtitle = Text(
            sub_text,
            font=FONT,
            font_size=17,
            color=MUTED,
        )

        text_group = VGroup(
            title, subtitle
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.09)

        dot = Dot(radius=0.10, color=color)
        content = VGroup(dot, text_group).arrange(RIGHT, buff=0.20)

        box = RoundedRectangle(
            corner_radius=0.15,
            width=4.15,
            height=1.50,
            stroke_color=color,
            stroke_width=1.9,
            fill_color=color,
            fill_opacity=0.06,
        )

        content.move_to(box)
        return VGroup(box, content)

    # ============================================================
    # Opening ~5 s
    # ============================================================
    def opening(self):
        title = Text(
            "From results to real use",
            font=FONT,
            font_size=45,
            color=FG,
            weight=MEDIUM,
        )

        sub = Text(
            "What makes YOLO-World flexible?",
            font=FONT,
            font_size=24,
            color=MUTED,
        ).next_to(title, DOWN, buff=0.22)

        accent = Line(
            LEFT * 2.2,
            RIGHT * 2.2,
            stroke_color=ACCENT,
            stroke_width=4
        ).next_to(sub, DOWN, buff=0.28)

        self.play(
            FadeIn(title, shift=UP * 0.08),
            run_time=0.9
        )
        self.play(
            FadeIn(sub),
            GrowFromCenter(accent),
            run_time=0.9
        )
        self.play(
            title.animate.scale(1.035),
            accent.animate.set_stroke(width=2),
            run_time=0.9
        )
        self.play(
            title.animate.scale(1 / 1.035),
            sub.animate.set_color(FG),
            run_time=0.8
        )
        self.play(
            FadeOut(title),
            FadeOut(sub),
            FadeOut(accent),
            run_time=0.45
        )

    # ============================================================
    # 1. User vocabulary ~27 s
    # ============================================================
    def user_vocabulary_story(self):
        h = self.heading(
            1, "The vocabulary can follow the user's need"
        )
        self.play(FadeIn(h, shift=RIGHT * 0.06), run_time=0.75)

        # --------------------------------------------------------
        # Beat A — fixed vocabulary
        # --------------------------------------------------------
        fixed_title = Text(
            "Traditional detector",
            font=FONT,
            font_size=27,
            color=MUTED,
            weight=MEDIUM,
        )

        fixed_box = RoundedRectangle(
            corner_radius=0.15,
            width=5.0,
            height=2.35,
            stroke_color=MUTED,
            stroke_width=1.8,
            fill_color=MUTED,
            fill_opacity=0.035,
        ).shift(DOWN * 0.15)

        fixed_classes = VGroup(
            pill("person", MUTED, 1.70, 20),
            pill("car", MUTED, 1.70, 20),
            pill("dog", MUTED, 1.70, 20),
        ).arrange(RIGHT, buff=0.22)
        fixed_classes.scale(0.86)
        fixed_classes.move_to(fixed_box)

        fixed_title.next_to(fixed_box, UP, buff=0.16)

        fixed_caption = Text(
            "pre-defined class list",
            font=FONT,
            font_size=20,
            color=MUTED,
        ).next_to(fixed_box, DOWN, buff=0.22)

        self.play(FadeIn(fixed_title), run_time=0.6)
        self.play(FadeIn(fixed_box, scale=0.97), run_time=0.7)
        self.play(
            LaggedStart(
                *[FadeIn(x, shift=UP * 0.05) for x in fixed_classes],
                lag_ratio=0.15
            ),
            run_time=1.0
        )
        self.play(FadeIn(fixed_caption), run_time=0.6)

        # Collapse fixed detector left instead of going to a black frame.
        fixed_group = VGroup(
            fixed_title, fixed_box, fixed_classes, fixed_caption
        )
        self.play(
            fixed_group.animate.scale(0.76).shift(LEFT * 3.55),
            run_time=0.9
        )

        # --------------------------------------------------------
        # Beat B — user-defined vocabulary
        # --------------------------------------------------------
        custom_title = Text(
            "YOLO-World",
            font=FONT,
            font_size=28,
            color=ACCENT,
            weight=MEDIUM,
        )

        custom_box = RoundedRectangle(
            corner_radius=0.15,
            width=5.25,
            height=2.70,
            stroke_color=ACCENT,
            stroke_width=2.2,
            fill_color=ACCENT,
            fill_opacity=0.055,
        ).shift(RIGHT * 2.55 + DOWN * 0.12)

        custom_title.next_to(custom_box, UP, buff=0.14)

        user_prompt = Text(
            "User's vocabulary",
            font=FONT,
            font_size=19,
            color=MUTED,
        )
        user_prompt.move_to(
            custom_box.get_top() + DOWN * 0.30
        )

        words = VGroup(
            pill("elephant", ACCENT, 1.95, 20),
            pill("ear", ACCENT_3, 1.45, 20),
            pill("leg", PURPLE, 1.45, 20),
            pill("trunk", ACCENT_2, 1.65, 20),
            pill("ivory", WARN, 1.65, 20),
        ).arrange_in_grid(
            rows=3,
            cols=2,
            buff=(0.24, 0.16)
        )
        words.move_to(custom_box)
        words.shift(DOWN * 0.08)

        arrow = Arrow(
            fixed_group.get_right(),
            custom_box.get_left(),
            buff=0.24,
            color=ACCENT,
            stroke_width=4
        )

        self.play(Create(arrow), run_time=0.7)
        self.play(
            FadeIn(custom_title),
            FadeIn(custom_box, scale=0.97),
            FadeIn(user_prompt),
            run_time=0.8
        )
        self.play(
            LaggedStart(
                *[FadeIn(x, shift=UP * 0.05) for x in words],
                lag_ratio=0.12
            ),
            run_time=1.2
        )

        # Move focus through examples instead of holding one frame.
        for idx, color in [(0, ACCENT), (3, ACCENT_2), (4, WARN)]:
            self.play(
                words[idx].animate.scale(1.10),
                run_time=0.55
            )
            self.play(
                words[idx].animate.scale(1 / 1.10),
                run_time=0.45
            )

        # --------------------------------------------------------
        # Beat C — prompt then detect / offline vocabulary
        # --------------------------------------------------------
        # Move the entire custom-vocabulary panel as ONE group.
        # Scaling/moving the title, label, box and words separately caused
        # "YOLO-World" and "User's vocabulary" to overlap in the old render.
        custom_panel = VGroup(
            custom_title,
            custom_box,
            user_prompt,
            words
        )

        self.play(
            FadeOut(fixed_group),
            FadeOut(arrow),
            custom_panel.animate.scale(0.76).move_to(UP * 0.72),
            run_time=0.9
        )

        prompts = pill(
            "prompts",
            PURPLE,
            1.95,
            21
        ).shift(LEFT * 3.25 + DOWN * 2.05)

        offline = pill(
            "offline vocabulary",
            ACCENT_2,
            3.05,
            21
        ).shift(DOWN * 2.05)

        detector = pill(
            "YOLO-World",
            ACCENT,
            2.65,
            22
        ).shift(RIGHT * 3.25 + DOWN * 2.05)

        a1 = Arrow(
            prompts.get_right(),
            offline.get_left(),
            buff=0.15,
            color=PURPLE,
            stroke_width=3
        )
        a2 = Arrow(
            offline.get_right(),
            detector.get_left(),
            buff=0.15,
            color=ACCENT_2,
            stroke_width=3
        )

        self.play(FadeIn(prompts, shift=UP * 0.05), run_time=0.6)
        self.play(Create(a1), FadeIn(offline), run_time=0.8)
        self.play(
            offline.animate.scale(1.08),
            run_time=0.65
        )
        self.play(
            offline.animate.scale(1 / 1.08),
            Create(a2),
            FadeIn(detector),
            run_time=0.8
        )

        deploy_note = Text(
            "encode once  →  reuse during detection",
            font=FONT,
            font_size=22,
            color=FG,
            weight=MEDIUM,
        ).to_edge(DOWN, buff=0.40)

        self.play(FadeIn(deploy_note, shift=UP * 0.05), run_time=0.65)
        self.play(
            prompts.animate.set_opacity(0.45),
            offline.animate.shift(UP * 0.10),
            detector.animate.scale(1.06),
            run_time=0.8
        )
        self.play(
            offline.animate.shift(DOWN * 0.10),
            detector.animate.scale(1 / 1.06),
            run_time=0.6
        )

        self.clear_scene()

    # ============================================================
    # 2. Referring detection ~22 s
    # ============================================================
    def referring_detection_story(self):
        h = self.heading(
            2, "A phrase can become the query"
        )
        self.play(FadeIn(h, shift=RIGHT * 0.06), run_time=0.75)

        prompt_label = Text(
            "Referring phrase",
            font=FONT,
            font_size=20,
            color=MUTED,
        ).shift(UP * 1.45)

        prompt = pill(
            '"men with a tie"',
            PURPLE,
            4.00,
            26
        ).shift(UP * 0.85)

        self.play(FadeIn(prompt_label), run_time=0.55)
        self.play(FadeIn(prompt, shift=UP * 0.05), run_time=0.8)

        # Three simple people, centered safely.
        people = VGroup()
        ties = VGroup()
        xs = [-3.0, 0.0, 3.0]

        for i, x in enumerate(xs):
            head = Circle(
                radius=0.29,
                stroke_color=MUTED,
                stroke_width=2,
                fill_color=MUTED,
                fill_opacity=0.05,
            ).move_to([x, -0.35, 0])

            torso = RoundedRectangle(
                corner_radius=0.12,
                width=1.45,
                height=2.05,
                stroke_color=MUTED,
                stroke_width=2,
                fill_color=MUTED,
                fill_opacity=0.035,
            ).move_to([x, -1.72, 0])

            person = VGroup(head, torso)
            people.add(person)

            if i == 1:
                tie = Polygon(
                    [x - 0.10, -0.80, 0],
                    [x + 0.10, -0.80, 0],
                    [x + 0.07, -1.35, 0],
                    [x, -1.55, 0],
                    [x - 0.07, -1.35, 0],
                    color=ACCENT_3,
                    fill_color=ACCENT_3,
                    fill_opacity=0.90,
                    stroke_width=1.4,
                )
                ties.add(tie)

        self.play(
            LaggedStart(
                *[FadeIn(p, shift=UP * 0.05) for p in people],
                lag_ratio=0.16
            ),
            run_time=1.1
        )
        self.play(FadeIn(ties), run_time=0.6)

        # A moving scan line creates real motion across the candidates.
        scan = Line(
            UP * 1.10,
            DOWN * 2.65,
            stroke_color=PURPLE,
            stroke_width=3
        ).move_to(LEFT * 4.40 + DOWN * 0.75)

        scan_glow = scan.copy().set_stroke(width=8, opacity=0.18)

        self.play(FadeIn(scan), FadeIn(scan_glow), run_time=0.45)
        self.play(
            VGroup(scan, scan_glow).animate.shift(RIGHT * 8.80),
            run_time=2.4,
            rate_func=linear
        )
        self.play(FadeOut(scan), FadeOut(scan_glow), run_time=0.35)

        arrow = Arrow(
            prompt.get_bottom(),
            people[1].get_top(),
            buff=0.18,
            color=PURPLE,
            stroke_width=3
        )
        self.play(Create(arrow), run_time=0.7)

        target_box = SurroundingRectangle(
            VGroup(people[1], ties),
            color=ACCENT,
            buff=0.18,
            stroke_width=3,
        )
        self.play(Create(target_box), run_time=0.8)

        result = pill(
            "match",
            ACCENT,
            1.55,
            21
        ).next_to(target_box, DOWN, buff=0.18)

        self.play(FadeIn(result, shift=UP * 0.05), run_time=0.6)

        self.play(
            people[0].animate.set_opacity(0.20),
            people[2].animate.set_opacity(0.20),
            run_time=0.8
        )
        self.play(
            target_box.animate.set_stroke(width=5),
            ties.animate.scale(1.12),
            run_time=0.7
        )
        self.play(
            target_box.animate.set_stroke(width=3),
            ties.animate.scale(1 / 1.12),
            run_time=0.55
        )

        explanation = Text(
            "The query can describe an object — not only name a class.",
            font=FONT,
            font_size=22,
            color=FG,
            weight=MEDIUM,
        ).to_edge(DOWN, buff=0.40)

        self.play(
            FadeOut(result),
            FadeIn(explanation, shift=UP * 0.05),
            run_time=0.7
        )
        self.play(
            prompt.animate.shift(LEFT * 0.15),
            target_box.animate.shift(RIGHT * 0.15),
            run_time=0.65
        )
        self.play(
            prompt.animate.shift(RIGHT * 0.15),
            target_box.animate.shift(LEFT * 0.15),
            run_time=0.55
        )

        self.clear_scene()

    # ============================================================
    # 3. Final takeaways ~20 s
    # ============================================================
    def final_takeaways(self):
        title = Text(
            "YOLO-World in three ideas",
            font=FONT,
            font_size=37,
            color=FG,
            weight=MEDIUM,
        ).to_edge(UP, buff=0.48)

        self.play(FadeIn(title, shift=UP * 0.06), run_time=0.75)

        card1 = self.takeaway_card(
            "Open vocabulary",
            "not limited to a fixed class list",
            ACCENT
        )
        card2 = self.takeaway_card(
            "Real-time",
            "35.4 AP  •  52 FPS",
            ACCENT_2
        )
        card3 = self.takeaway_card(
            "Deployable",
            "offline vocabulary + RepVL-PAN",
            PURPLE
        )

        cards = VGroup(
            card1, card2, card3
        ).arrange(DOWN, buff=0.25)
        cards.scale(0.96)
        cards.shift(DOWN * 0.12)

        self.play(FadeIn(card1, shift=RIGHT * 0.08), run_time=0.75)
        self.play(
            card1.animate.shift(RIGHT * 0.12),
            run_time=0.6
        )
        self.play(
            card1.animate.shift(LEFT * 0.12),
            FadeIn(card2, shift=RIGHT * 0.08),
            run_time=0.75
        )
        self.play(
            card2.animate.shift(RIGHT * 0.12),
            run_time=0.6
        )
        self.play(
            card2.animate.shift(LEFT * 0.12),
            FadeIn(card3, shift=RIGHT * 0.08),
            run_time=0.75
        )
        self.play(
            card3.animate.shift(RIGHT * 0.12),
            run_time=0.6
        )
        self.play(
            card3.animate.shift(LEFT * 0.12),
            run_time=0.55
        )

        # Recompose the cards horizontally: a clear visible layout change.
        self.play(
            cards.animate.arrange(RIGHT, buff=0.34).scale(0.72).shift(UP * 0.45),
            run_time=1.1
        )

        connector1 = Arrow(
            card1.get_right(),
            card2.get_left(),
            buff=0.12,
            color=MUTED,
            stroke_width=2.5
        )
        connector2 = Arrow(
            card2.get_right(),
            card3.get_left(),
            buff=0.12,
            color=MUTED,
            stroke_width=2.5
        )

        self.play(Create(connector1), run_time=0.55)
        self.play(Create(connector2), run_time=0.55)

        final = Text(
            "Real-time open-vocabulary detection",
            font=FONT,
            font_size=37,
            color=ACCENT,
            weight=MEDIUM,
        ).shift(DOWN * 1.50)

        final_sub = Text(
            "vision + language, while keeping YOLO-style efficiency",
            font=FONT,
            font_size=21,
            color=MUTED,
        ).next_to(final, DOWN, buff=0.20)

        self.play(FadeIn(final, shift=UP * 0.06), run_time=0.8)
        self.play(FadeIn(final_sub, shift=UP * 0.05), run_time=0.65)

        final_box = SurroundingRectangle(
            VGroup(final, final_sub),
            color=ACCENT,
            buff=0.30,
            stroke_width=2,
            corner_radius=0.15,
        )

        self.play(Create(final_box), run_time=0.7)
        self.play(
            final_box.animate.set_stroke(width=4),
            final.animate.scale(1.035),
            run_time=0.65
        )
        self.play(
            final_box.animate.set_stroke(width=2),
            final.animate.scale(1 / 1.035),
            run_time=0.55
        )

        self.play(
            FadeOut(title),
            FadeOut(cards),
            FadeOut(connector1),
            FadeOut(connector2),
            FadeOut(final),
            FadeOut(final_sub),
            FadeOut(final_box),
            run_time=0.65
        )