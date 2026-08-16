import os
from manim import *

# ============================================================
# Cấu hình đường dẫn dự án & file âm thanh
# ============================================================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
VOICE_DIR = os.path.join(PROJECT_ROOT, "voice")


class Scene_3_2_Fixed(Scene):

    def construct(self):
        # ----------------------------------------------------
        # 1. Phát Voiceover toàn bộ Scene (Đồng bộ cấu hình)
        # ----------------------------------------------------
        voice_path = os.path.join(VOICE_DIR, "3_2.mp3")
        if os.path.exists(voice_path):
            self.add_sound(voice_path)
        else:
            print(f"[WARNING] Full audio missing: {voice_path}")

        self.camera.background_color = "#111111"

        # ====================================================
        # TAB 1: SƠ ĐỒ MÔ HÌNH DUAL-STREAM (BEAT 1 -> BEAT 5)
        # ====================================================

        # --- BEAT 1 (Tổng: 8.0s) ---
        title = Text(
            "How Does YOLO-World Connect Vision and Language?",
            font_size=26,
            color=BLUE_B,
        ).to_edge(UP, buff=0.4)

        self.play(Write(title), run_time=0.8)
        self.wait(0.2)

        # Hộp Luồng Ảnh (Bên trái)
        img_box = RoundedRectangle(
            width=3.0, height=0.9, corner_radius=0.1, color=GREEN
        )
        img_label = Text("INPUT IMAGE", font_size=18, color=WHITE).move_to(
            img_box
        )
        img_group = VGroup(img_box, img_label).move_to(LEFT * 3.8 + UP * 2.1)

        # Hộp Luồng Văn bản (Bên phải)
        txt_box = RoundedRectangle(
            width=3.0, height=0.9, corner_radius=0.1, color=ORANGE
        )
        txt_label = Text("USER PROMPTS", font_size=18, color=WHITE).move_to(
            txt_box
        )
        txt_group = VGroup(txt_box, txt_label).move_to(RIGHT * 3.8 + UP * 2.1)

        self.play(
            Create(img_box),
            Write(img_label),
            Create(txt_box),
            Write(txt_label),
            run_time=1.0,
        )
        self.wait(6.0)  # Tổng Beat 1 = 0.8 + 0.2 + 1.0 + 6.0 = 8.0s

        # --- BEAT 2: Luồng Văn bản (Tổng: 8.0s) ---
        prompts_sample = Text(
            '"man", "woman", "dog"', font_size=15, color=LIGHT_GRAY
        ).next_to(txt_group, DOWN, buff=0.15)

        text_enc_box = RoundedRectangle(
            width=3.2, height=0.8, corner_radius=0.1, color=ORANGE
        )
        text_enc_label = Text(
            "CLIP Text Encoder", font_size=17, color=WHITE
        ).move_to(text_enc_box)
        text_enc_group = VGroup(text_enc_box, text_enc_label).move_to(
            RIGHT * 3.8 + UP * 0.4
        )

        arrow_text1 = Arrow(
            txt_group.get_bottom(),
            text_enc_group.get_top(),
            buff=0.1,
            max_tip_length_to_length_ratio=0.15,
        )

        embeddings_tex = MathTex(
            r"W = [w_1, w_2, w_3, \ldots]", font_size=20, color=ORANGE
        ).next_to(text_enc_group, DOWN, buff=0.2)

        self.play(
            Write(prompts_sample),
            GrowArrow(arrow_text1),
            Create(text_enc_box),
            Write(text_enc_label),
            run_time=1.0,
        )
        self.play(Write(embeddings_tex), run_time=0.8)
        self.wait(6.2)  # Tổng Beat 2 = 1.0 + 0.8 + 6.2 = 8.0s

        # --- BEAT 3: Luồng Ảnh (Tổng: 10.0s) ---
        detector_box = RoundedRectangle(
            width=3.2, height=0.8, corner_radius=0.1, color=GREEN
        )
        detector_label = Text(
            "YOLO Detector", font_size=17, color=WHITE
        ).move_to(detector_box)
        detector_group = VGroup(detector_box, detector_label).move_to(
            LEFT * 3.8 + UP * 0.4
        )

        arrow_img1 = Arrow(
            img_group.get_bottom(),
            detector_group.get_top(),
            buff=0.1,
            max_tip_length_to_length_ratio=0.15,
        )

        scales_tex = (
            VGroup(
                MathTex(r"C_3 \text{ (fine)}", font_size=16),
                MathTex(r"C_4 \text{ (med)}", font_size=16),
                MathTex(r"C_5 \text{ (coarse)}", font_size=16),
            )
            .arrange(RIGHT, buff=0.15)
            .next_to(detector_group, DOWN, buff=0.2)
        )

        self.play(
            GrowArrow(arrow_img1),
            Create(detector_box),
            Write(detector_label),
            run_time=1.0,
        )
        self.play(
            LaggedStart(
                *[Write(x) for x in scales_tex], lag_ratio=0.2, run_time=1.0
            )
        )
        self.wait(8.0)  # Tổng Beat 3 = 1.0 + 1.0 + 8.0 = 10.0s

        # --- BEAT 4: Hội tụ tại RepVL-PAN (Tổng: 6.0s) ---
        pan_box = RoundedRectangle(
            width=4.6,
            height=1.2,
            corner_radius=0.15,
            color=YELLOW,
            stroke_width=3,
        )
        pan_label = Text(
            "RepVL-PAN\n(Vision-Language Fusion)",
            font_size=19,
            color=WHITE,
            line_spacing=0.8,
        ).move_to(pan_box)
        pan_group = VGroup(pan_box, pan_label).move_to(DOWN * 1.1)

        arrow_to_pan_left = Arrow(
            scales_tex.get_bottom(),
            pan_box.get_left() + UP * 0.15,
            buff=0.1,
            color=GREEN,
        )
        arrow_to_pan_right = Arrow(
            embeddings_tex.get_bottom(),
            pan_box.get_right() + UP * 0.15,
            buff=0.1,
            color=ORANGE,
        )

        self.play(
            Create(pan_box),
            Write(pan_label),
            GrowArrow(arrow_to_pan_left),
            GrowArrow(arrow_to_pan_right),
            run_time=1.0,
        )
        self.wait(5.0)  # Tổng Beat 4 = 1.0 + 5.0 = 6.0s

        # --- BEAT 5: Đầu ra Detection Head (Tổng: 8.0s) ---
        head_box = RoundedRectangle(
            width=3.6, height=0.65, corner_radius=0.1, color=TEAL
        )
        head_label = Text("Detection Head", font_size=16, color=WHITE).move_to(
            head_box
        )
        head_group = VGroup(head_box, head_label).next_to(
            pan_group, DOWN, buff=0.35
        )

        arrow_to_head = Arrow(
            pan_group.get_bottom(), head_group.get_top(), buff=0.08
        )

        out_boxes = Text(
            "Bounding Boxes", font_size=15, color=BLUE
        ).next_to(head_group, DOWN + LEFT * 1.1, buff=0.25)
        out_embs = MathTex(
            r"\text{Object Embeddings } (e_k)", font_size=16, color=PURPLE
        ).next_to(head_group, DOWN + RIGHT * 1.1, buff=0.25)

        self.play(
            GrowArrow(arrow_to_head),
            Create(head_box),
            Write(head_label),
            run_time=0.8,
        )
        self.play(Write(out_boxes), Write(out_embs), run_time=0.8)
        self.wait(6.4)  # Tổng Beat 5 = 0.8 + 0.8 + 6.4 = 8.0s

        # ====================================================
        # TAB 2: CÔNG THỨC TOÁN SIMILARITY (BEAT 6 -> BEAT 7)
        # ====================================================
        tab1_elements = VGroup(
            img_group,
            txt_group,
            prompts_sample,
            text_enc_group,
            arrow_text1,
            embeddings_tex,
            detector_group,
            arrow_img1,
            scales_tex,
            pan_group,
            arrow_to_pan_left,
            arrow_to_pan_right,
            head_group,
            arrow_to_head,
            out_boxes,
            out_embs,
        )

        # --- BEAT 6: Hiện công thức (Tổng: 12.0s) ---
        self.play(FadeOut(tab1_elements), run_time=0.8)

        eq_title = Text(
            "Region-Text Similarity Computation (Eq. 1)",
            font_size=28,
            color=YELLOW,
        ).move_to(UP * 2.2)

        eq = MathTex(
            r"s_{k,j} = \alpha \cdot \mathrm{L2Norm}(e_k) \cdot \mathrm{L2Norm}(w_j)^T + \beta",
            font_size=42,
        ).move_to(UP * 0.9)

        self.play(Write(eq_title), Write(eq), run_time=1.2)
        self.wait(10.0)  # Tổng Beat 6 = 0.8 + 1.2 + 10.0 = 12.0s

        # --- BEAT 7: Bóc tách các tham số (Tổng: 9.0s) ---
        labels = (
            VGroup(
                MathTex(
                    r"e_k \to \text{Object embedding for region } k",
                    font_size=28,
                    color=PURPLE,
                ),
                MathTex(
                    r"w_j \to \text{Text embedding for concept } j",
                    font_size=28,
                    color=ORANGE,
                ),
                MathTex(
                    r"\alpha \to \text{Learnable scale factor}",
                    font_size=28,
                    color=GREEN,
                ),
                MathTex(
                    r"\beta \to \text{Learnable shift factor}",
                    font_size=28,
                    color=BLUE,
                ),
            )
            .arrange(DOWN, aligned_edge=LEFT, buff=0.32)
            .move_to(DOWN * 1.2)
        )

        self.play(
            LaggedStart(
                *[Write(lbl) for lbl in labels], lag_ratio=0.2, run_time=1.5
            )
        )
        self.wait(7.5)  # Tổng Beat 7 = 1.5 + 7.5 = 9.0s

        # ====================================================
        # TAB 3: CÂU HỎI CHUYỂN TIẾP (BEAT 8)
        # ====================================================

        # --- BEAT 8 (Tổng: 10.0s) ---
        self.play(
            FadeOut(eq_title), FadeOut(eq), FadeOut(labels), run_time=0.6
        )

        final_box = RoundedRectangle(
            width=5.2, height=1.4, corner_radius=0.15, color=YELLOW
        )
        final_text = Text(
            "How does RepVL-PAN\nactually fuse vision and language?",
            font_size=24,
            color=WHITE,
            line_spacing=0.8,
        ).move_to(final_box)
        final_group = VGroup(final_box, final_text)

        self.play(Create(final_box), Write(final_text), run_time=1.2)
        self.wait(6.4)  # Đợi giọng thoại hoàn tất
        self.play(FadeOut(final_group), FadeOut(title), run_time=1.8)
        # Tổng Beat 8 = 0.6 + 1.2 + 6.4 + 1.8 = 10.0s