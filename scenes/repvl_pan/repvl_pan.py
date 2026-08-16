from manim import *
import os

# ============================================================
# Cấu hình đường dẫn dự án & file âm thanh
# ============================================================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(SCRIPT_DIR)
VOICE_DIR = os.path.join(PROJECT_ROOT, "voice")

class Scene_3_3_RepVLPAN(Scene):
    def construct(self):
        # ----------------------------------------------------
        # 1. Phát Voiceover toàn bộ Scene (Đồng bộ cấu hình)
        # ----------------------------------------------------
        full_audio_path = os.path.join(VOICE_DIR, "3_3.mp3")
        if os.path.exists(full_audio_path):
            self.add_sound(full_audio_path)
        else:
            print(f"[WARNING] Full audio missing: {full_audio_path}")

        # ----------------------------------------------------
        # Thẩm mỹ Nền & Bảng màu phong cách 3Blue1Brown
        # ----------------------------------------------------
        self.camera.background_color = "#0C0D11"
        
        COLOR_VISION = "#5CD0B6"   # Teal (Xanh ngọc)
        COLOR_TEXT = "#F7C948"     # Yellow (Vàng)
        COLOR_MATH = "#54A0FF"     # Blue (Xanh dương)
        COLOR_ACCENT = "#FF6B6B"   # Coral/Red (Đỏ san hô)

        # ====================================================
        # TAB 1 / BEAT 1
        # ====================================================
        main_title = Tex(r"\textbf{RepVL-PAN}", font_size=44, color=WHITE)
        sub_title = Tex(r"Re-parameterizable Vision-Language Path Aggregation Network", font_size=20, color=GRAY_A)
        header_group = VGroup(main_title, sub_title).arrange(DOWN, buff=0.15).to_edge(UP, buff=0.5)

        rect1 = RoundedRectangle(corner_radius=0.15, width=4.5, height=2.0, color=COLOR_VISION, stroke_width=2)
        txt1_group = VGroup(
            Tex(r"\textbf{Text-guided CSPLayer}", font_size=20, color=COLOR_VISION),
            Tex(r"(Vision $\leftarrow$ Text)", font_size=16, color=GRAY_B)
        ).arrange(DOWN, buff=0.15).move_to(rect1)
        box_text_to_img = VGroup(rect1, txt1_group)

        rect2 = RoundedRectangle(corner_radius=0.15, width=4.5, height=2.0, color=COLOR_TEXT, stroke_width=2)
        txt2_group = VGroup(
            Tex(r"\textbf{Image-Pooling Attention}", font_size=20, color=COLOR_TEXT),
            Tex(r"(Text $\leftarrow$ Vision)", font_size=16, color=GRAY_B)
        ).arrange(DOWN, buff=0.15).move_to(rect2)
        box_img_to_text = VGroup(rect2, txt2_group)

        two_ways = VGroup(box_text_to_img, box_img_to_text).arrange(RIGHT, buff=0.8).move_to(ORIGIN)

        self.play(Write(main_title), FadeIn(sub_title, shift=DOWN*0.1), run_time=1.5)
        self.play(
            Create(rect1), Write(txt1_group),
            Create(rect2), Write(txt2_group),
            run_time=2.5
        )
        self.wait(6.0)

        # ====================================================
        # TAB 2 / BEAT 2
        # ====================================================
        t_csp_title = Tex(r"1. Text-guided CSPLayer Path", font_size=30, color=COLOR_VISION).to_edge(UP, buff=0.5)
        
        def make_feat_box(tex_str):
            sq = Square(side_length=0.9, color=COLOR_VISION, fill_opacity=0.2, stroke_width=1.5)
            tx = MathTex(tex_str, font_size=24)
            return VGroup(sq, tx)

        c3, c4, c5 = make_feat_box("C_3"), make_feat_box("C_4"), make_feat_box("C_5")
        feat_group = VGroup(c3, c4, c5).arrange(RIGHT, buff=0.3).shift(LEFT * 3)
        feat_label = Tex(r"Multi-scale Image Features ($X_l$)", font_size=18, color=COLOR_VISION).next_to(feat_group, UP)

        w_box = Rectangle(width=2.2, height=2.5, color=COLOR_TEXT, fill_opacity=0.15, stroke_width=1.5).shift(RIGHT * 3)
        w_label = MathTex(r"W \in \mathbb{R}^{C \times D}", font_size=24, color=COLOR_TEXT).next_to(w_box, UP)
        w_text_inside = Tex(r"Text\\Embeddings", font_size=18, color=COLOR_TEXT).move_to(w_box)

        self.play(
            ReplacementTransform(header_group, t_csp_title),
            FadeOut(two_ways, shift=DOWN*0.2),
            run_time=1.0
        )
        self.play(
            FadeIn(feat_label), SpinInFromNothing(feat_group),
            FadeIn(w_label), Create(w_box), Write(w_text_inside),
            run_time=2.5
        )
        self.wait(5.5)

        # ====================================================
        # TAB 3 / BEAT 3
        # ====================================================
        sim_title = Tex(r"Vocabulary Cross-Modality Similarity", font_size=28, color=COLOR_MATH).to_edge(UP, buff=0.5)
        
        grid_sim = NumberPlane(
            x_range=[-2, 2, 1], y_range=[-2, 2, 1],
            x_length=3.5, y_length=3.5,
            background_line_style={"stroke_color": COLOR_MATH, "stroke_width": 1, "stroke_opacity": 0.5}
        ).shift(LEFT * 2.5)
        
        sim_arrow_act = Arrow(grid_sim.get_right(), RIGHT * 2, color=COLOR_TEXT, buff=0.3)
        sigmoid_label = MathTex(r"\text{Sigmoid}\left(X_l W^T\right)", font_size=26, color=COLOR_TEXT).next_to(sim_arrow_act, UP)
        heat_map_box = Rectangle(width=2.5, height=2.5, color=COLOR_ACCENT, fill_opacity=0.6, stroke_width=1.5).shift(RIGHT * 3.5)
        heat_label = Tex(r"Spatial Attention Map", font_size=16, color=WHITE).next_to(heat_map_box, DOWN)

        self.play(
            ReplacementTransform(t_csp_title, sim_title),
            FadeOut(VGroup(feat_label, feat_group, w_label, w_box, w_text_inside), shift=UP*0.2),
            Create(grid_sim),
            run_time=2.0
        )
        self.play(GrowArrow(sim_arrow_act), Write(sigmoid_label), FadeIn(heat_map_box), Write(heat_label), run_time=2.5)
        self.wait(5.5)

        # ====================================================
        # TAB 4 / BEAT 4
        # ====================================================
        eq2_title = Tex(r"Equation 2: Feature Scaling", font_size=30, color=COLOR_MATH).to_edge(UP, buff=0.5)
        eq2 = MathTex(
            r"X'_l", r"=", r"X_l", r"\cdot", r"\sigma", r"\!\left(", r"\max_{j\in\{1..C\}}", r"\left(X_l W_j^T\right)", r"\right)^T",
            font_size=38
        ).move_to(UP * 0.5)

        eq2[0].set_color(COLOR_ACCENT)
        eq2[2].set_color(COLOR_VISION)
        eq2[4].set_color(COLOR_MATH)
        eq2[7].set_color(COLOR_TEXT)

        b1 = Brace(eq2[7], DOWN, color=COLOR_TEXT)
        t1 = b1.get_text("Similarity Map").scale(0.65).set_color(COLOR_TEXT)
        b2 = Brace(eq2[4:9], DOWN, color=COLOR_MATH)
        t2 = b2.get_text("Max-Sigmoid Guidance").scale(0.65).set_color(COLOR_MATH)

        self.play(
            ReplacementTransform(sim_title, eq2_title),
            FadeOut(VGroup(grid_sim, sim_arrow_act, sigmoid_label, heat_map_box, heat_label), shift=DOWN*0.2),
            Write(eq2),
            run_time=2.0
        )
        self.play(GrowFromCenter(b1), FadeIn(t1), run_time=1.5)
        self.play(ReplacementTransform(b1, b2), ReplacementTransform(t1, t2), run_time=1.5)
        self.wait(5.0)

        # ====================================================
        # TAB 5 / BEAT 5
        # ====================================================
        demo_box = Square(side_length=3.5, color=GRAY_B, stroke_width=1.5).shift(LEFT * 2)
        dog_region = Circle(radius=0.8, color=COLOR_ACCENT, fill_opacity=0.5, stroke_width=0).move_to(demo_box.get_center() + RIGHT*0.2 + UP*0.1)
        dog_text = Tex(r'Prompt: "dog"', font_size=24, color=COLOR_TEXT).shift(RIGHT * 2.5 + UP * 0.5)
        act_arrow = Arrow(dog_text.get_left(), dog_region.get_right(), color=COLOR_ACCENT)

        self.play(
            FadeOut(VGroup(eq2_title, eq2, b2, t2), shift=UP*0.2),
            Create(demo_box), Write(dog_text),
            run_time=1.5
        )
        self.play(GrowArrow(act_arrow), FadeIn(dog_region, scale=0.5), Flash(dog_region, color=COLOR_ACCENT), run_time=1.5)
        self.wait(5.0)

        # ====================================================
        # TAB 6 / BEAT 6
        # ====================================================
        i_pool_title = Tex(r"2. Image-Pooling Attention Path", font_size=30, color=COLOR_TEXT).to_edge(UP, buff=0.5)
        flow_text = Tex(r"Injecting Visual Context back into Text Representations", font_size=18, color=GRAY_A).next_to(i_pool_title, DOWN)
        
        vision_source = Rectangle(width=3.5, height=2.0, color=COLOR_VISION, stroke_width=1.5).shift(LEFT * 3)
        v_lbl = Tex(r"Multi-scale Features\\(C3, C4, C5)", font_size=16, color=COLOR_VISION).move_to(vision_source)
        
        text_target = Rectangle(width=3.5, height=2.0, color=COLOR_TEXT, stroke_width=1.5).shift(RIGHT * 3)
        t_lbl = Tex(r"Text Embeddings\\(Updated W')", font_size=16, color=COLOR_TEXT).move_to(text_target)
        
        flow_arrow = Arrow(vision_source.get_right(), text_target.get_left(), color=COLOR_MATH)

        self.play(
            FadeOut(VGroup(demo_box, dog_region, dog_text, act_arrow), shift=DOWN*0.2),
            Write(i_pool_title), FadeIn(flow_text),
            run_time=1.5
        )
        self.play(Create(vision_source), Write(v_lbl), Create(text_target), Write(t_lbl), GrowArrow(flow_arrow), run_time=2.0)
        self.wait(5.5)

        # ====================================================
        # TAB 7 / BEAT 7
        # ====================================================
        patch_title = Tex(r"3$\times$3 Max Pooling $\rightarrow$ 27 Visual Patch Tokens", font_size=26, color=COLOR_VISION).to_edge(UP, buff=0.5)
        
        grid_c3 = VGroup(*[Square(side_length=0.3, stroke_width=1, color=COLOR_VISION, fill_opacity=0.4) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.03)
        grid_c4 = grid_c3.copy()
        grid_c5 = grid_c3.copy()
        
        all_patches = VGroup(grid_c3, grid_c4, grid_c5).arrange(RIGHT, buff=0.6).move_to(ORIGIN)
        patch_box = SurroundingRectangle(all_patches, color=COLOR_VISION, buff=0.25, stroke_width=1.5)
        patch_math = MathTex(r"\widetilde{X} \in \mathbb{R}^{27 \times D}", font_size=32, color=COLOR_VISION).next_to(patch_box, DOWN)

        self.play(
            ReplacementTransform(i_pool_title, patch_title),
            FadeOut(VGroup(flow_text, vision_source, v_lbl, text_target, t_lbl, flow_arrow), shift=DOWN*0.2),
            run_time=1.0
        )
        self.play(Create(patch_box), LaggedStartMap(FadeIn, all_patches, lag_ratio=0.05), Write(patch_math), run_time=2.5)
        self.wait(6.5)

        # ====================================================
        # TAB 8 / BEAT 8
        # ====================================================
        eq3_title = Tex(r"Equation 3: Text Feature Update", font_size=30, color=COLOR_TEXT).to_edge(UP, buff=0.5)
        eq3 = MathTex(
            r"W'", r"=", r"W", r"+", r"\text{MultiHeadAttention}\big(", r"W,", r"\widetilde{X},", r"\widetilde{X}\big)",
            font_size=34
        ).move_to(ORIGIN)

        eq3[0].set_color(COLOR_ACCENT)
        eq3[2].set_color(COLOR_TEXT)
        eq3[6].set_color(COLOR_VISION)
        eq3[7].set_color(COLOR_VISION)

        self.play(
            ReplacementTransform(patch_title, eq3_title),
            FadeOut(VGroup(all_patches, patch_box, patch_math), shift=DOWN*0.2),
            Write(eq3),
            run_time=2.0
        )
        self.wait(7.0)

        # ====================================================
        # TAB 9 / BEAT 9
        # ====================================================
        bidir_title = Tex(r"Bidirectional Feature Fusion", font_size=30, color=WHITE).to_edge(UP, buff=0.5)
        
        circle_v = Circle(radius=1.5, color=COLOR_VISION, fill_opacity=0.3, stroke_width=2).shift(LEFT * 1.0)
        circle_t = Circle(radius=1.5, color=COLOR_TEXT, fill_opacity=0.3, stroke_width=2).shift(RIGHT * 1.0)
        
        lbl_v = Tex(r"Vision", font_size=22, color=COLOR_VISION).move_to(circle_v.get_left() + RIGHT*0.5)
        lbl_t = Tex(r"Text", font_size=22, color=COLOR_TEXT).move_to(circle_t.get_right() + LEFT*0.5)
        lbl_fusion = Tex(r"Optimized\\Fusion", font_size=16, color=WHITE).move_to(ORIGIN)

        self.play(
            ReplacementTransform(eq3_title, bidir_title),
            FadeOut(eq3, shift=DOWN*0.2),
            run_time=1.0
        )
        self.play(Create(circle_v), Create(circle_t), Write(lbl_v), Write(lbl_t), run_time=2.0)
        self.play(Write(lbl_fusion), Circumscribe(lbl_fusion, color=WHITE, run_time=1.0), run_time=1.0)
        self.wait(6.0)

        # ====================================================
        # TAB 10 / BEAT 10
        # ====================================================
        repar_title = Tex(r"Offline Re-parameterization", font_size=30, color=COLOR_ACCENT).to_edge(UP, buff=0.5)
        
        w_off = Rectangle(width=3.0, height=1.5, color=COLOR_TEXT, stroke_width=1.5).shift(LEFT * 3)
        w_off_lbl = Tex(r"Offline Text\\Embeddings (W)", font_size=16, color=COLOR_TEXT).move_to(w_off)
        
        conv_weights = Rectangle(width=3.0, height=1.5, color=COLOR_ACCENT, stroke_width=1.5).shift(RIGHT * 3)
        conv_lbl = Tex(r"Conv / Linear\\Layer Weights", font_size=16, color=COLOR_ACCENT).move_to(conv_weights)
        
        repar_arrow = Arrow(w_off.get_right(), conv_weights.get_left(), color=WHITE)
        repar_text = Tex(r"Re-parameterize\\during Inference", font_size=14, color=WHITE).next_to(repar_arrow, UP)

        self.play(
            ReplacementTransform(bidir_title, repar_title),
            FadeOut(VGroup(circle_v, circle_t, lbl_v, lbl_t, lbl_fusion), shift=DOWN*0.2),
            run_time=1.0
        )
        self.play(Create(w_off), Write(w_off_lbl), Create(conv_weights), Write(conv_lbl), run_time=2.0)
        self.play(GrowArrow(repar_arrow), Write(repar_text), run_time=1.5)
        self.wait(5.5)

        # ====================================================
        # TAB 11 / BEAT 11
        # ====================================================
        deploy_title = Tex(r"Deployment Efficiency", font_size=30, color=COLOR_ACCENT).to_edge(UP, buff=0.5)
        
        text_enc_box = Rectangle(width=4.0, height=2.0, color=RED, fill_opacity=0.2, stroke_width=1.5)
        text_enc_lbl = Tex(r"Text Encoder", font_size=22, color=RED).move_to(text_enc_box)
        cross_mark = Cross(text_enc_box, stroke_color=RED, stroke_width=5)
        
        bypass_text = Tex(r"\textbf{BYPASSED AT DEPLOYMENT}\\(Zero Per-Frame Text Overhead)", font_size=16, color=WHITE).next_to(text_enc_box, DOWN)

        self.play(
            ReplacementTransform(repar_title, deploy_title),
            FadeOut(VGroup(w_off, w_off_lbl, conv_weights, conv_lbl, repar_arrow, repar_text), shift=DOWN*0.2),
            run_time=1.0
        )
        self.play(Create(text_enc_box), Write(text_enc_lbl), run_time=1.5)
        self.play(Create(cross_mark), Write(bypass_text), run_time=1.5)
        self.wait(5.0)

        # ====================================================
        # TAB 12 / BEAT 12
        # ====================================================
        final_box = RoundedRectangle(corner_radius=0.2, width=9, height=3, color=COLOR_VISION, stroke_width=2)
        final_text = VGroup(
            Tex(r"\textbf{YOLO-World Breakthrough}", font_size=30, color=COLOR_TEXT),
            Tex(r"Real-Time Open-Vocabulary Object Detection", font_size=20, color=WHITE),
            Tex(r"Ultra-Efficient Edge Deployment", font_size=16, color=GRAY_A)
        ).arrange(DOWN, buff=0.3).move_to(final_box)

        self.play(
            FadeOut(VGroup(deploy_title, text_enc_box, text_enc_lbl, cross_mark, bypass_text), shift=UP*0.2),
            Create(final_box), Write(final_text),
            run_time=2.0
        )
        self.wait(7.0)

        # ====================================================
        # TAB 13 / BEAT 13
        # ====================================================
        next_prompt = Tex(r"How does YOLO-World learn these associations?", font_size=24, color=WHITE).shift(UP * 0.8)
        next_sub = Tex(r"\textbf{Region-Text Contrastive Learning}", font_size=32, color=COLOR_ACCENT).next_to(next_prompt, DOWN, buff=0.4)
        transition_box = SurroundingRectangle(next_sub, color=COLOR_ACCENT, buff=0.2, stroke_width=1.5)

        self.play(
            FadeOut(VGroup(final_box, final_text), shift=DOWN*0.2),
            Write(next_prompt),
            run_time=1.5
        )
        self.play(FadeIn(next_sub, shift=UP*0.2), Create(transition_box), run_time=2.0)
        self.wait(7.5)