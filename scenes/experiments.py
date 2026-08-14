from manim import *
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from common.theme import *


class ExperimentsScene(Scene):
    """
    Person 3 — Experiments
    Polished target: ~2:05–2:15.

    Important:
    - no long frozen wait()
    - no pad_section()
    - every narration hold is an active visual recap
    - AP -> FPS uses FadeOut/FadeIn, so digits never overlap
    - data-ablation labels are separated vertically
    - 29.7 -> 31.9 uses FadeOut/FadeIn, not text morphing
    """

    def construct(self):
        self.opening()
        self.main_result_story()
        self.data_ablation_story()
        self.repvl_story()
        self.bridge()

    # ============================================================
    # Helpers
    # ============================================================
    def wipe(self, run_time=0.45):
        if self.mobjects:
            self.play(
                *[FadeOut(m) for m in list(self.mobjects)],
                run_time=run_time
            )

    def heading(self, number, text):
        circle = Circle(
            radius=0.25,
            stroke_width=0,
            fill_color=ACCENT,
            fill_opacity=1,
        )
        n = Text(
            str(number),
            font=FONT,
            font_size=23,
            color=BG,
            weight=BOLD,
        ).move_to(circle)

        label = Text(
            text,
            font=FONT,
            font_size=28,
            color=FG,
            weight=MEDIUM,
        )

        group = VGroup(VGroup(circle, n), label).arrange(
            RIGHT, buff=0.20
        )
        group.to_edge(UP, buff=0.30).to_edge(LEFT, buff=0.48)
        return group

    def metric_card(self, value, unit, caption, color):
        value_t = Text(
            value,
            font=FONT,
            font_size=62,
            color=color,
            weight=BOLD,
        )
        unit_t = Text(
            unit,
            font=FONT,
            font_size=25,
            color=color,
            weight=MEDIUM,
        )
        metric = VGroup(value_t, unit_t).arrange(RIGHT, buff=0.12)

        caption_t = Text(
            caption,
            font=FONT,
            font_size=21,
            color=MUTED,
        )
        content = VGroup(metric, caption_t).arrange(DOWN, buff=0.18)

        box = RoundedRectangle(
            corner_radius=0.16,
            width=4.35,
            height=2.20,
            stroke_color=color,
            stroke_width=2.2,
            fill_color=color,
            fill_opacity=0.07,
        )
        content.move_to(box)
        return VGroup(box, content)

    def result_row(self, name, ap, fps, highlight=False):
        c1 = ACCENT if highlight else MUTED
        c2 = ACCENT_2 if highlight else MUTED

        name_t = Text(
            name,
            font=FONT,
            font_size=23,
            color=c1,
            weight=MEDIUM if highlight else NORMAL,
        )
        ap_t = pill(f"{ap} AP", c1, 2.05, 20)
        fps_t = pill(f"{fps} FPS", c2, 2.05, 20)

        return VGroup(name_t, ap_t, fps_t).arrange(
            RIGHT, buff=0.34
        )

    def active_recap(self, objects, colors, seconds):
        """
        Fill narration time without a frozen frame.
        Cycles gentle emphasis over already-visible key objects.
        """
        remaining = seconds
        i = 0
        while remaining > 0.05:
            rt = min(1.15, remaining)
            obj = objects[i % len(objects)]
            color = colors[i % len(colors)]
            self.play(
                Indicate(
                    obj,
                    color=color,
                    scale_factor=1.018
                ),
                run_time=rt
            )
            remaining -= rt
            i += 1

    # ============================================================
    # Opening ~5 s
    # ============================================================
    def opening(self):
        title = Text(
            "Experiments",
            font=FONT,
            font_size=49,
            color=ACCENT,
            weight=MEDIUM,
        )
        question = Text(
            "Does YOLO-World actually work?",
            font=FONT,
            font_size=35,
            color=FG,
            weight=MEDIUM,
        ).next_to(title, DOWN, buff=0.22)

        line = Line(
            LEFT * 2.1, RIGHT * 2.1,
            stroke_color=ACCENT,
            stroke_width=4
        ).next_to(question, DOWN, buff=0.28)

        self.play(
            FadeIn(title, shift=UP * 0.07),
            run_time=0.7
        )
        self.play(
            FadeIn(question),
            GrowFromCenter(line),
            run_time=0.8
        )
        self.play(
            Indicate(question, color=ACCENT),
            run_time=1.1
        )
        self.play(
            Indicate(title, color=ACCENT),
            run_time=1.0
        )
        self.play(
            FadeOut(title),
            FadeOut(question),
            FadeOut(line),
            run_time=0.5
        )

    # ============================================================
    # 1. Main result ~42 s
    # ============================================================
    def main_result_story(self):
        start = self.renderer.time

        h = self.heading(1, "Main zero-shot LVIS result")
        self.play(FadeIn(h, shift=RIGHT * 0.06), run_time=0.65)

        prompt = Text(
            "Open vocabulary usually forces a trade-off:",
            font=FONT,
            font_size=25,
            color=MUTED,
        )
        prompt.next_to(h, DOWN, buff=0.47)
        prompt.align_to(h, LEFT)

        acc = Text(
            "accuracy",
            font=FONT,
            font_size=39,
            color=ACCENT,
            weight=MEDIUM,
        ).shift(LEFT * 2.5 + UP * 0.35)

        vs = Text(
            "vs",
            font=FONT,
            font_size=27,
            color=MUTED,
        ).shift(UP * 0.35)

        speed = Text(
            "real-time speed",
            font=FONT,
            font_size=39,
            color=ACCENT_2,
            weight=MEDIUM,
        ).shift(RIGHT * 2.65 + UP * 0.35)

        self.play(FadeIn(prompt), run_time=0.6)
        self.play(FadeIn(acc, shift=UP * 0.05), run_time=0.7)
        self.play(FadeIn(vs), FadeIn(speed, shift=UP * 0.05), run_time=0.7)
        self.play(Indicate(acc, color=ACCENT), run_time=1.0)
        self.play(Indicate(speed, color=ACCENT_2), run_time=1.0)

        answer = Text(
            "YOLO-World-L does both.",
            font=FONT,
            font_size=31,
            color=FG,
            weight=MEDIUM,
        ).shift(DOWN * 1.15)

        self.play(FadeIn(answer, shift=UP * 0.05), run_time=0.7)
        self.play(Indicate(answer, color=PURPLE), run_time=1.0)

        self.play(
            FadeOut(prompt), FadeOut(acc), FadeOut(vs),
            FadeOut(speed), FadeOut(answer),
            run_time=0.5
        )

        # ---- AP gets its own clean beat ----
        model = pill(
            "YOLO-World-L",
            PURPLE,
            3.25,
            25
        ).shift(UP * 1.65)

        ap = self.metric_card(
            "35.4",
            "AP",
            "zero-shot LVIS",
            ACCENT
        ).move_to(ORIGIN)

        setup = Text(
            "O365 + GoldG + CC3M-Lite",
            font=FONT,
            font_size=20,
            color=MUTED,
        ).next_to(ap, DOWN, buff=0.30)

        self.play(FadeIn(model, shift=UP * 0.05), run_time=0.6)
        self.play(FadeIn(ap, scale=0.95), run_time=0.8)
        self.play(Indicate(ap, color=ACCENT), run_time=1.0)
        self.play(FadeIn(setup), run_time=0.6)
        self.active_recap(
            [model, ap, setup],
            [PURPLE, ACCENT, MUTED],
            4.0
        )

        # ---- Fade AP OUT completely before FPS IN ----
        self.play(
            FadeOut(ap, shift=LEFT * 0.20),
            FadeOut(setup),
            run_time=0.65
        )

        fps = self.metric_card(
            "52",
            "FPS",
            "V100, without TensorRT",
            ACCENT_2
        ).move_to(ORIGIN)

        self.play(
            FadeIn(fps, shift=RIGHT * 0.20),
            run_time=0.8
        )
        self.play(
            Indicate(fps, color=ACCENT_2),
            run_time=1.0
        )
        self.active_recap(
            [model, fps],
            [PURPLE, ACCENT_2],
            3.5
        )

        # ---- Comparison ----
        self.play(
            model.animate.scale(0.86).to_edge(UP, buff=1.15),
            fps.animate.scale(0.68).shift(UP * 1.40),
            run_time=0.8
        )

        compare_q = Text(
            "Compared with DetCLIP-T:",
            font=FONT,
            font_size=24,
            color=FG,
            weight=MEDIUM,
        ).shift(UP * 0.05)
        self.play(FadeIn(compare_q), run_time=0.6)

        det = self.result_row(
            "DetCLIP-T", "34.4", "2.3", False
        ).shift(DOWN * 0.95)

        yolo = self.result_row(
            "YOLO-World-L", "35.4", "52", True
        ).shift(DOWN * 1.85)

        self.play(FadeIn(det, shift=RIGHT * 0.05), run_time=0.7)
        self.play(
            Indicate(det[1], color=MUTED),
            Indicate(det[2], color=MUTED),
            run_time=1.0
        )

        self.play(FadeIn(yolo, shift=RIGHT * 0.05), run_time=0.7)
        self.play(
            Indicate(yolo[1], color=ACCENT),
            run_time=0.9
        )
        self.play(
            Indicate(yolo[2], color=ACCENT_2),
            run_time=1.0
        )

        speedup = Text(
            "~20× faster",
            font=FONT,
            font_size=34,
            color=ACCENT_2,
            weight=BOLD,
        ).to_edge(DOWN, buff=0.28)

        self.play(FadeIn(speedup, shift=UP * 0.05), run_time=0.6)
        self.play(Indicate(speedup, color=ACCENT_2), run_time=1.0)

        # Small moving recap while narration explains the comparison.
        self.active_recap(
            [det[2], yolo[1], yolo[2], speedup],
            [MUTED, ACCENT, ACCENT_2, ACCENT_2],
            5.0
        )

        # If the section is still a little short, fill only with active motion.
        elapsed = self.renderer.time - start
        if elapsed < 42.0:
            self.active_recap(
                [yolo[1], yolo[2], speedup],
                [ACCENT, ACCENT_2, ACCENT_2],
                42.0 - elapsed
            )

        self.wipe()

    # ============================================================
    # 2. Data ablation ~40 s
    # ============================================================
    def data_ablation_story(self):
        start = self.renderer.time

        h = self.heading(2, "What data improves zero-shot AP?")
        self.play(FadeIn(h, shift=RIGHT * 0.06), run_time=0.65)

        note = Text(
            "Add one source at a time.",
            font=FONT,
            font_size=23,
            color=MUTED,
        )
        note.next_to(h, DOWN, buff=0.46)
        note.align_to(h, LEFT)
        self.play(FadeIn(note), run_time=0.55)

        # Common baseline track
        track = RoundedRectangle(
            corner_radius=0.09,
            width=7.4,
            height=0.78,
            stroke_color=MUTED,
            stroke_width=1.5,
            fill_color=MUTED,
            fill_opacity=0.03,
        ).shift(UP * 0.45)

        label = Text(
            "O365",
            font=FONT,
            font_size=31,
            color=ACCENT_3,
            weight=MEDIUM,
        ).shift(UP * 1.55)

        # 23.5 / 35
        bar = RoundedRectangle(
            corner_radius=0.09,
            width=4.97,
            height=0.78,
            stroke_width=0,
            fill_color=ACCENT_3,
            fill_opacity=0.90,
        )
        bar.move_to(track.get_left() + RIGHT * (4.97 / 2))

        value = Text(
            "23.5 AP",
            font=FONT,
            font_size=36,
            color=ACCENT_3,
            weight=BOLD,
        ).next_to(track, DOWN, buff=0.36)

        self.play(FadeIn(label), run_time=0.55)
        self.play(Create(track), run_time=0.45)
        self.play(
            GrowFromEdge(bar, LEFT),
            FadeIn(value),
            run_time=0.9
        )
        self.active_recap(
            [label, bar, value],
            [ACCENT_3, ACCENT_3, ACCENT_3],
            3.0
        )

        # ---- GQA: biggest jump ----
        label_gqa = Text(
            "O365 + GQA",
            font=FONT,
            font_size=31,
            color=ACCENT,
            weight=MEDIUM,
        ).move_to(label)

        bar_gqa = RoundedRectangle(
            corner_radius=0.09,
            width=6.74,
            height=0.78,
            stroke_width=0,
            fill_color=ACCENT,
            fill_opacity=0.90,
        )
        bar_gqa.move_to(track.get_left() + RIGHT * (6.74 / 2))

        value_gqa = Text(
            "31.9 AP",
            font=FONT,
            font_size=36,
            color=ACCENT,
            weight=BOLD,
        ).move_to(value)

        self.play(
            FadeOut(label),
            FadeOut(value),
            run_time=0.45
        )
        self.play(
            Transform(bar, bar_gqa),
            FadeIn(label_gqa),
            FadeIn(value_gqa),
            run_time=1.0
        )

        gain = pill(
            "+8.4 AP",
            ACCENT,
            2.05,
            22
        ).next_to(value_gqa, RIGHT, buff=0.35)

        self.play(FadeIn(gain, shift=LEFT * 0.05), run_time=0.55)
        self.play(Indicate(gain, color=ACCENT), run_time=1.0)

        biggest = Text(
            "largest observed gain",
            font=FONT,
            font_size=21,
            color=MUTED,
        ).next_to(gain, DOWN, buff=0.15)

        self.play(FadeIn(biggest), run_time=0.5)
        self.active_recap(
            [label_gqa, value_gqa, gain],
            [ACCENT, ACCENT, ACCENT],
            4.0
        )

        # Move main bar slightly upward to create a clean lower zone.
        group_top = VGroup(
            track, bar, label_gqa, value_gqa, gain, biggest
        )
        self.play(
            group_top.animate.shift(UP * 0.42),
            run_time=0.7
        )

        # ---- GoldG and CC3M-Lite get separate rows ----
        gold = pill(
            "+ GoldG",
            PURPLE,
            2.25,
            21
        ).shift(LEFT * 2.15 + DOWN * 1.55)

        gold_value = Text(
            "32.5 AP",
            font=FONT,
            font_size=29,
            color=PURPLE,
            weight=BOLD,
        ).next_to(gold, RIGHT, buff=0.30)

        cc = pill(
            "+ CC3M-Lite",
            ACCENT_2,
            2.75,
            21
        ).shift(LEFT * 2.15 + DOWN * 2.35)

        cc_value = Text(
            "33.0 AP",
            font=FONT,
            font_size=29,
            color=ACCENT_2,
            weight=BOLD,
        ).next_to(cc, RIGHT, buff=0.30)

        self.play(
            FadeIn(gold, shift=RIGHT * 0.05),
            FadeIn(gold_value),
            run_time=0.7
        )
        self.play(
            Indicate(gold_value, color=PURPLE),
            run_time=0.9
        )

        self.play(
            FadeIn(cc, shift=RIGHT * 0.05),
            FadeIn(cc_value),
            run_time=0.7
        )
        self.play(
            Indicate(cc_value, color=ACCENT_2),
            run_time=0.9
        )

        takeaway = Text(
            "23.5  →  31.9  →  32.5  →  33.0 AP",
            font=FONT,
            font_size=25,
            color=FG,
            weight=MEDIUM,
        ).to_edge(DOWN, buff=0.30)

        self.play(FadeIn(takeaway, shift=UP * 0.05), run_time=0.65)
        self.play(Indicate(takeaway, color=ACCENT), run_time=1.0)

        self.active_recap(
            [gain, gold_value, cc_value, takeaway],
            [ACCENT, PURPLE, ACCENT_2, ACCENT],
            5.0
        )

        elapsed = self.renderer.time - start
        if elapsed < 40.0:
            self.active_recap(
                [value_gqa, gain, gold_value, cc_value, takeaway],
                [ACCENT, ACCENT, PURPLE, ACCENT_2, ACCENT],
                40.0 - elapsed
            )

        self.wipe()

    # ============================================================
    # 3. RepVL-PAN ~34 s
    # ============================================================
    def repvl_story(self):
        start = self.renderer.time

        h = self.heading(3, "Does RepVL-PAN fusion matter?")
        self.play(FadeIn(h, shift=RIGHT * 0.06), run_time=0.65)

        context = Text(
            "Ablation with GQA",
            font=FONT,
            font_size=22,
            color=MUTED,
        )
        context.next_to(h, DOWN, buff=0.45)
        context.align_to(h, LEFT)
        self.play(FadeIn(context), run_time=0.55)

        # ---- Baseline ----
        baseline_label = Text(
            "Without T→I / I→T",
            font=FONT,
            font_size=27,
            color=MUTED,
            weight=MEDIUM,
        ).shift(UP * 1.20)

        baseline = Text(
            "29.7 AP",
            font=FONT,
            font_size=64,
            color=MUTED,
            weight=BOLD,
        ).shift(UP * 0.20)

        self.play(FadeIn(baseline_label), run_time=0.6)
        self.play(FadeIn(baseline, scale=0.95), run_time=0.8)
        self.active_recap(
            [baseline_label, baseline],
            [MUTED, MUTED],
            3.0
        )

        # ---- Visualize two fusion directions ----
        image_feat = pill(
            "Image features",
            ACCENT,
            2.85,
            22
        ).shift(LEFT * 2.55 + DOWN * 1.25)

        text_feat = pill(
            "Text features",
            PURPLE,
            2.85,
            22
        ).shift(RIGHT * 2.55 + DOWN * 1.25)

        self.play(
            FadeIn(image_feat, shift=UP * 0.05),
            FadeIn(text_feat, shift=UP * 0.05),
            run_time=0.7
        )

        t2i = Arrow(
            text_feat.get_left(),
            image_feat.get_right(),
            buff=0.18,
            color=PURPLE,
            stroke_width=3.5,
            path_arc=-0.35,
        )
        i2t = Arrow(
            image_feat.get_right(),
            text_feat.get_left(),
            buff=0.18,
            color=ACCENT,
            stroke_width=3.5,
            path_arc=-0.35,
        )

        t2i_label = Text(
            "T → I",
            font=FONT,
            font_size=20,
            color=PURPLE,
            weight=MEDIUM,
        ).shift(DOWN * 0.72)

        i2t_label = Text(
            "I → T",
            font=FONT,
            font_size=20,
            color=ACCENT,
            weight=MEDIUM,
        ).shift(DOWN * 1.78)

        self.play(Create(t2i), FadeIn(t2i_label), run_time=0.8)
        self.play(Indicate(text_feat, color=PURPLE), run_time=0.9)
        self.play(Create(i2t), FadeIn(i2t_label), run_time=0.8)
        self.play(Indicate(image_feat, color=ACCENT), run_time=0.9)

        # ---- Clean numeric transition: fade out 29.7, fade in 31.9 ----
        full_label = Text(
            "Full RepVL-PAN",
            font=FONT,
            font_size=28,
            color=ACCENT,
            weight=MEDIUM,
        ).move_to(baseline_label)

        full = Text(
            "31.9 AP",
            font=FONT,
            font_size=66,
            color=ACCENT,
            weight=BOLD,
        ).move_to(baseline)

        self.play(
            FadeOut(baseline_label),
            FadeOut(baseline),
            run_time=0.5
        )
        self.play(
            FadeIn(full_label, shift=UP * 0.05),
            FadeIn(full, scale=0.95),
            run_time=0.8
        )
        self.play(Indicate(full, color=ACCENT), run_time=1.0)

        gain = pill(
            "+2.2 AP",
            ACCENT_2,
            2.25,
            23
        ).shift(DOWN * 2.40)

        latency = Text(
            "full fusion: +1.9 ms latency",
            font=FONT,
            font_size=21,
            color=ACCENT_3,
        ).next_to(gain, DOWN, buff=0.22)

        self.play(FadeIn(gain, shift=UP * 0.05), run_time=0.6)
        self.play(Indicate(gain, color=ACCENT_2), run_time=0.9)
        self.play(FadeIn(latency), run_time=0.55)
        self.play(Indicate(latency, color=ACCENT_3), run_time=0.9)

        self.active_recap(
            [image_feat, text_feat, full, gain, latency],
            [ACCENT, PURPLE, ACCENT, ACCENT_2, ACCENT_3],
            5.0
        )

        elapsed = self.renderer.time - start
        if elapsed < 34.0:
            self.active_recap(
                [full, gain, latency],
                [ACCENT, ACCENT_2, ACCENT_3],
                34.0 - elapsed
            )

        self.wipe()

    # ============================================================
    # Bridge ~7 s
    # ============================================================
    def bridge(self):
        top = Text(
            "The numbers are strong.",
            font=FONT,
            font_size=31,
            color=MUTED,
        )
        bottom = Text(
            "Now, what can YOLO-World detect?",
            font=FONT,
            font_size=41,
            color=FG,
            weight=MEDIUM,
        ).next_to(top, DOWN, buff=0.24)

        self.play(FadeIn(top), run_time=0.6)
        self.play(FadeIn(bottom, shift=UP * 0.06), run_time=0.75)
        self.play(Indicate(bottom, color=ACCENT), run_time=1.0)
        self.play(Indicate(top, color=FG), run_time=1.0)
        self.play(Indicate(bottom, color=ACCENT), run_time=1.0)
        self.play(FadeOut(top), FadeOut(bottom), run_time=0.5)