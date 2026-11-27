"""
Scene 2: Linear Combinations — Enhanced UI Edition
Topic: Linear Dependence and Linear Independence of Vectors
Duration: ~45 seconds | Roll: E25B070568
"""

from manim import *
import sys, os
sys.path.append(os.path.dirname(__file__))
from styles import *

class Scene2LinearCombinations(Scene):
    def construct(self):
        self.camera.background_color = COLOR_BG

        # Dot-grid background
        dots = VGroup()
        for r in range(11):
            for c in range(19):
                d = Dot(radius=0.022, color="#152136")
                d.move_to(np.array([c * 0.75 - 7.0, r * 0.65 - 3.4, 0]))
                dots.add(d)
        self.add(dots)

        # ─────────────────────────────────────────────────────────
        # 1. Scene badge + header card
        # ─────────────────────────────────────────────────────────
        badge = create_scene_badge("SCENE 02", COLOR_ACCENT)
        badge.to_corner(UL, buff=0.3)

        h_outer = RoundedRectangle(corner_radius=0.28, width=8.1, height=0.95,
                                   stroke_color=COLOR_ACCENT, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        header_box  = create_glass_card(width=7.8, height=0.80,
                                        stroke_color=COLOR_ACCENT,
                                        fill_color="#061020", fill_opacity=0.95)
        header_text = Text("CONCEPT 1: LINEAR COMBINATIONS",
                           font_size=23, color=COLOR_ACCENT, weight=BOLD)
        header_group = VGroup(header_box, header_text)
        header_group.to_edge(UP, buff=0.3)
        h_outer.move_to(header_box)
        h_top = Rectangle(width=7.8, height=0.12, fill_color=COLOR_ACCENT,
                          fill_opacity=1, stroke_width=0).align_to(header_box, UP)

        self.play(
            FadeIn(badge),
            FadeIn(h_outer), FadeIn(header_box), FadeIn(h_top),
            Write(header_text),
            run_time=1.0
        )

        # ─────────────────────────────────────────────────────────
        # 2. Coordinate Grid (left side)
        # ─────────────────────────────────────────────────────────
        plane = NumberPlane(
            x_range=[-1, 6, 1], y_range=[-1, 6, 1],
            x_length=6.0, y_length=5.2,
            background_line_style={"stroke_color": COLOR_GRID,
                                   "stroke_width": 1.2, "stroke_opacity": 0.6},
            axis_config={"color": COLOR_AXES, "stroke_width": 2.2,
                         "include_numbers": False},
        ).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)

        origin_dot = Dot(plane.c2p(0, 0), radius=0.1, color=COLOR_ACCENT)
        self.play(Create(plane), run_time=1.4)
        self.play(GrowFromCenter(origin_dot), run_time=0.4)
        origin = plane.c2p(0, 0)

        # ─────────────────────────────────────────────────────────
        # 3. Math panel (right side) — glow card
        # ─────────────────────────────────────────────────────────
        m_outer = RoundedRectangle(corner_radius=0.28, width=5.65, height=5.35,
                                   stroke_color="#334f70", stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        math_card = create_glass_card(width=5.4, height=5.2,
                                      stroke_color="#334f70",
                                      fill_color="#08121f", fill_opacity=0.93)
        math_card.to_edge(RIGHT, buff=0.6).shift(DOWN * 0.3)
        m_outer.move_to(math_card)
        self.play(FadeIn(m_outer), FadeIn(math_card), run_time=0.7)

        u_def_text = Text("Vector u = [ 1 , 2 ]ᵀ", font_size=22, color=COLOR_U, weight=BOLD)
        v_def_text = Text("Vector v = [ 2 , 1 ]ᵀ", font_size=22, color=COLOR_V, weight=BOLD)
        vec_intro  = VGroup(u_def_text, v_def_text).arrange(DOWN, buff=0.3)
        vec_intro.next_to(math_card.get_top(), DOWN, buff=0.4)

        u_target = plane.c2p(1, 2)
        v_target = plane.c2p(2, 1)

        vec_u   = Arrow(origin, u_target, buff=0, color=COLOR_U, stroke_width=5.5,
                        max_tip_length_to_length_ratio=0.22)
        label_u = Text("u", font_size=22, color=COLOR_U, weight=BOLD).next_to(u_target, UL, buff=0.1)
        u_dot   = Dot(u_target, radius=0.08, color=COLOR_U).set_opacity(0.7)

        vec_v   = Arrow(origin, v_target, buff=0, color=COLOR_V, stroke_width=5.5,
                        max_tip_length_to_length_ratio=0.22)
        label_v = Text("v", font_size=22, color=COLOR_V, weight=BOLD).next_to(v_target, DR, buff=0.1)
        v_dot   = Dot(v_target, radius=0.08, color=COLOR_V).set_opacity(0.7)

        self.play(GrowArrow(vec_u), FadeIn(label_u), FadeIn(u_dot),
                  Write(u_def_text), run_time=1.4)
        self.wait(0.8)
        self.play(GrowArrow(vec_v), FadeIn(label_v), FadeIn(v_dot),
                  Write(v_def_text), run_time=1.4)
        self.wait(1.8)

        # ─────────────────────────────────────────────────────────
        # 4. Scalar multiplication: 2u = (2, 4)
        # ─────────────────────────────────────────────────────────
        action_step1 = Text("Step 1: Scalar Scaling", font_size=17, color=COLOR_MUTED)
        scale_math   = Text("2u = 2·[1,2]ᵀ = [2,4]ᵀ", font_size=20, color=COLOR_U, weight=BOLD)
        step1_grp    = VGroup(action_step1, scale_math).arrange(DOWN, buff=0.14)
        step1_grp.next_to(vec_intro, DOWN, buff=0.38)

        u_scaled_target = plane.c2p(2, 4)
        vec_2u   = Arrow(origin, u_scaled_target, buff=0, color=COLOR_U, stroke_width=6.5,
                         max_tip_length_to_length_ratio=0.20)
        label_2u = Text("2u", font_size=22, color=COLOR_U, weight=BOLD).next_to(u_scaled_target, UL, buff=0.1)
        u2_dot   = Dot(u_scaled_target, radius=0.09, color=COLOR_U)

        self.play(Write(action_step1), Write(scale_math),
                  Transform(vec_u, vec_2u), Transform(label_u, label_2u),
                  Transform(u_dot, u2_dot),
                  run_time=2.3)
        self.wait(2.2)

        # ─────────────────────────────────────────────────────────
        # 5. Head-to-tail addition → w
        # ─────────────────────────────────────────────────────────
        action_step2 = Text("Step 2: Head-to-Tail Addition", font_size=17, color=COLOR_MUTED)
        add_math     = Text("w = 2u + v", font_size=22, color=COLOR_W, weight=BOLD)
        add_result   = Text("= [4 , 5]ᵀ", font_size=19, color=COLOR_W)
        step2_grp    = VGroup(action_step2, add_math, add_result).arrange(DOWN, buff=0.13)
        step2_grp.next_to(step1_grp, DOWN, buff=0.32)

        v_sh_start = plane.c2p(2, 4)
        v_sh_end   = plane.c2p(4, 5)
        vec_v_sh   = Arrow(v_sh_start, v_sh_end, buff=0, color=COLOR_V, stroke_width=5,
                           max_tip_length_to_length_ratio=0.22)
        lbl_vsh    = Text("+v", font_size=19, color=COLOR_V, weight=BOLD)
        lbl_vsh.next_to(vec_v_sh.get_center(), DR, buff=0.14)

        w_target = plane.c2p(4, 5)
        vec_w    = Arrow(origin, w_target, buff=0, color=COLOR_W, stroke_width=6.5,
                         max_tip_length_to_length_ratio=0.20)
        label_w  = Text("w", font_size=24, color=COLOR_W, weight=BOLD).next_to(w_target, UR, buff=0.14)
        w_dot    = Dot(w_target, radius=0.1, color=COLOR_W)

        self.play(Write(action_step2), Write(add_math), run_time=1.0)
        self.play(
            vec_v.animate.set_opacity(0.35),
            ReplacementTransform(vec_v.copy(), vec_v_sh),
            FadeIn(lbl_vsh), run_time=2.3
        )
        self.wait(0.8)
        self.play(GrowArrow(vec_w), FadeIn(label_w), FadeIn(w_dot),
                  Write(add_result), run_time=1.8)
        self.wait(3.0)

        # Sample span dots
        span_note = Text("Varying (a, b) generates new points in ℝ²:", font_size=15, color=COLOR_ACCENT)
        span_note.next_to(step2_grp, DOWN, buff=0.22)
        self.play(Write(span_note), run_time=1.0)
        sample_pts = [(1,2), (2,1), (3,3), (0,3), (4,5)]
        sdots = VGroup(*[Dot(plane.c2p(px, py), color=COLOR_ACCENT, radius=0.08)
                         for px, py in sample_pts])
        self.play(Create(sdots), run_time=1.3)
        self.wait(2.5)
        self.play(FadeOut(sdots), FadeOut(span_note), run_time=0.8)

        # ─────────────────────────────────────────────────────────
        # 6. General formula card
        # ─────────────────────────────────────────────────────────
        self.play(
            FadeOut(m_outer), FadeOut(math_card),
            FadeOut(vec_intro), FadeOut(step1_grp), FadeOut(step2_grp),
            plane.animate.set_opacity(0.22),
            vec_u.animate.set_opacity(0.28), vec_v.animate.set_opacity(0.18),
            vec_v_sh.animate.set_opacity(0.18), vec_w.animate.set_opacity(0.28),
            label_u.animate.set_opacity(0.28), label_v.animate.set_opacity(0.18),
            lbl_vsh.animate.set_opacity(0.18), label_w.animate.set_opacity(0.28),
            u_dot.animate.set_opacity(0.2), v_dot.animate.set_opacity(0.2),
            u2_dot.animate.set_opacity(0.2), w_dot.animate.set_opacity(0.2),
            run_time=1.1
        )

        f_outer = RoundedRectangle(corner_radius=0.30, width=9.85, height=4.45,
                                   stroke_color=COLOR_INDEPENDENT, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        formula_box = create_glass_card(width=9.6, height=4.25,
                                        stroke_color=COLOR_INDEPENDENT,
                                        fill_color="#030f07", fill_opacity=0.96)
        f_top = Rectangle(width=9.6, height=0.14, fill_color=COLOR_INDEPENDENT,
                          fill_opacity=1, stroke_width=0).align_to(formula_box, UP)

        f_title   = Text("GENERAL FORM: LINEAR COMBINATION",
                         font_size=22, color=COLOR_ACCENT, weight=BOLD)
        f_main    = Text("w = a·u + b·v", font_size=34, color=COLOR_TEXT, weight=BOLD)
        f_div     = Line(LEFT*3.8, RIGHT*3.8, stroke_color=COLOR_GOLD,
                         stroke_width=1.2, stroke_opacity=0.6)
        c1 = Text("• a, b : Scalar coefficients (weights)", font_size=18, color="#c8d8f0")
        c2 = Text("• u, v : Spanning input vectors",         font_size=18, color="#c8d8f0")
        c3 = Text("• w    : Resulting combination vector",   font_size=18, color=COLOR_W)
        c4 = Text("Key Insight: By varying (a, b) we can reach any point in ℝ²!",
                  font_size=17, color=COLOR_GOLD)

        formula_content = VGroup(f_title, f_main, f_div, c1, c2, c3, c4)
        formula_content.arrange(DOWN, buff=0.21)
        formula_content.move_to(formula_box)

        self.play(
            FadeIn(f_outer), FadeIn(formula_box), FadeIn(f_top),
            Write(formula_content), run_time=2.3
        )
        self.wait(6.5)
        self.play(
            FadeOut(f_outer), FadeOut(formula_box), FadeOut(f_top),
            FadeOut(formula_content), FadeOut(h_outer), FadeOut(header_box),
            FadeOut(h_top), FadeOut(header_text), FadeOut(badge),
            FadeOut(plane), FadeOut(origin_dot),
            FadeOut(vec_u), FadeOut(vec_v), FadeOut(vec_v_sh), FadeOut(vec_w),
            FadeOut(label_u), FadeOut(label_v), FadeOut(lbl_vsh), FadeOut(label_w),
            FadeOut(u_dot), FadeOut(v_dot), FadeOut(u2_dot), FadeOut(w_dot),
            run_time=1.4
        )
