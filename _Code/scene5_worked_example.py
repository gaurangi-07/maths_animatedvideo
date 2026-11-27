"""
Scene 5: Mathematical Worked Example — Enhanced UI Edition
Topic: Linear Dependence and Linear Independence of Vectors
Duration: ~70 seconds | Roll: E25B070568
"""

from manim import *
import sys, os
sys.path.append(os.path.dirname(__file__))
from styles import *

class Scene5WorkedExample(Scene):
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
        badge = create_scene_badge("SCENE 05", COLOR_GOLD)
        badge.to_corner(UL, buff=0.3)

        h_outer = RoundedRectangle(corner_radius=0.28, width=9.45, height=0.95,
                                   stroke_color=COLOR_ACCENT, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        header_box  = create_glass_card(width=9.2, height=0.80,
                                        stroke_color=COLOR_ACCENT,
                                        fill_color="#061020", fill_opacity=0.95)
        header_text = Text("STEP-BY-STEP MATHEMATICAL WORKED EXAMPLE",
                           font_size=21, color=COLOR_ACCENT, weight=BOLD)
        header_group = VGroup(header_box, header_text)
        header_group.to_edge(UP, buff=0.3).shift(RIGHT * 1.1)
        h_outer.move_to(header_box)
        h_top = Rectangle(width=9.2, height=0.12, fill_color=COLOR_ACCENT,
                          fill_opacity=1, stroke_width=0).align_to(header_box, UP).set_x(header_box.get_x())

        self.play(
            FadeIn(badge),
            FadeIn(h_outer), FadeIn(header_box), FadeIn(h_top),
            Write(header_text),
            run_time=1.0
        )

        # ─────────────────────────────────────────────────────────
        # 2. Problem Statement Banner
        # ─────────────────────────────────────────────────────────
        p_outer = RoundedRectangle(corner_radius=0.28, width=12.45, height=1.4,
                                   stroke_color=COLOR_GOLD, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        prob_box = create_glass_card(width=12.2, height=1.25,
                                     stroke_color=COLOR_GOLD,
                                     fill_color="#0d0d00", fill_opacity=0.94)
        prob_box.next_to(header_box, DOWN, buff=0.18)
        p_outer.move_to(prob_box)

        prob_title   = Text("Problem: Determine if { v₁ , v₂ } is Linearly Dependent or Independent:",
                            font_size=18, color=COLOR_TEXT)
        prob_vectors = Text("v₁ = [ 1 , 2 ]ᵀ   and   v₂ = [ 3 , 4 ]ᵀ",
                            font_size=22, color=COLOR_GOLD, weight=BOLD)
        prob_content = VGroup(prob_title, prob_vectors).arrange(DOWN, buff=0.12).move_to(prob_box)

        self.play(FadeIn(p_outer), FadeIn(prob_box), Write(prob_content), run_time=1.6)
        self.wait(2.2)

        # ─────────────────────────────────────────────────────────
        # 3. Layout: Left Plane, Right Calculation Panel
        # ─────────────────────────────────────────────────────────
        plane = NumberPlane(
            x_range=[-1, 5, 1], y_range=[-1, 6, 1],
            x_length=4.8, y_length=4.5,
            background_line_style={"stroke_color": COLOR_GRID,
                                   "stroke_width": 1.2, "stroke_opacity": 0.6},
            axis_config={"color": COLOR_AXES, "stroke_width": 2.2,
                         "include_numbers": False},
        ).to_edge(LEFT, buff=0.6).shift(DOWN * 1.0)

        origin     = plane.c2p(0, 0)
        origin_dot = Dot(origin, radius=0.09, color=COLOR_ACCENT)
        v1_target  = plane.c2p(1, 2)
        v2_target  = plane.c2p(3, 4)

        vec_v1   = Arrow(origin, v1_target, buff=0, color=COLOR_U, stroke_width=5.5,
                         max_tip_length_to_length_ratio=0.22)
        label_v1 = Text("v₁", font_size=20, color=COLOR_U, weight=BOLD).next_to(v1_target, UL, buff=0.1)
        v1_dot   = Dot(v1_target, radius=0.07, color=COLOR_U)

        vec_v2   = Arrow(origin, v2_target, buff=0, color=COLOR_V, stroke_width=5.5,
                         max_tip_length_to_length_ratio=0.20)
        label_v2 = Text("v₂", font_size=20, color=COLOR_V, weight=BOLD).next_to(v2_target, UR, buff=0.1)
        v2_dot   = Dot(v2_target, radius=0.07, color=COLOR_V)

        line1 = DashedLine(plane.c2p(0,0), plane.c2p(2,4), color=COLOR_U, stroke_width=1.5, dash_length=0.1)
        line2 = DashedLine(plane.c2p(0,0), plane.c2p(3.5, 4.67), color=COLOR_V, stroke_width=1.5, dash_length=0.1)

        self.play(Create(plane), GrowFromCenter(origin_dot), run_time=1.2)
        self.play(
            GrowArrow(vec_v1), FadeIn(label_v1), FadeIn(v1_dot),
            GrowArrow(vec_v2), FadeIn(label_v2), FadeIn(v2_dot),
            Create(line1), Create(line2),
            run_time=1.4
        )
        self.wait(1.2)

        c_outer = RoundedRectangle(corner_radius=0.28, width=7.45, height=4.65,
                                   stroke_color="#334f70", stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        calc_card = create_glass_card(width=7.2, height=4.5,
                                      stroke_color="#334f70",
                                      fill_color="#08121f", fill_opacity=0.94)
        calc_card.to_edge(RIGHT, buff=0.6).shift(DOWN * 1.0)
        c_outer.move_to(calc_card)
        self.play(FadeIn(c_outer), FadeIn(calc_card), run_time=0.7)

        # Step 1
        s1_title = Text("Step 1: Set up vector equation", font_size=16, color=COLOR_MUTED)
        s1_eq    = Text("c₁ · [ 1 , 2 ]ᵀ + c₂ · [ 3 , 4 ]ᵀ = [ 0 , 0 ]ᵀ",
                        font_size=18, color=COLOR_ACCENT, weight=BOLD)
        s1_grp   = VGroup(s1_title, s1_eq).arrange(DOWN, buff=0.11).next_to(calc_card.get_top(), DOWN, buff=0.24)
        self.play(Write(s1_grp), run_time=1.8)
        self.wait(1.8)

        # Step 2
        s2_title = Text("Step 2: Form system of scalar equations", font_size=16, color=COLOR_MUTED)
        s2_eq1   = Text("(1)   c₁ + 3c₂ = 0", font_size=18, color=COLOR_TEXT, weight=BOLD)
        s2_eq2   = Text("(2)   2c₁ + 4c₂ = 0", font_size=18, color=COLOR_TEXT, weight=BOLD)
        s2_grp   = VGroup(s2_title, s2_eq1, s2_eq2).arrange(DOWN, buff=0.11).next_to(s1_grp, DOWN, buff=0.22)
        self.play(Write(s2_grp), run_time=2.0)
        self.wait(1.8)

        # Step 3
        self.play(FadeOut(s1_grp), FadeOut(s2_grp), run_time=0.9)

        s3_title = Text("Step 3: Solve systematically by substitution", font_size=16, color=COLOR_MUTED)
        sub1 = Text("From (1):  c₁ = -3c₂", font_size=18, color=COLOR_ACCENT, weight=BOLD)
        sub2 = Text("Substitute into (2):", font_size=15, color=COLOR_MUTED)
        sub3 = Text("2(-3c₂) + 4c₂ = 0", font_size=18, color=COLOR_TEXT, weight=BOLD)
        sub4 = Text("-6c₂ + 4c₂ = 0", font_size=18, color=COLOR_TEXT, weight=BOLD)
        sub5 = Text("-2c₂ = 0   ➔   c₂ = 0", font_size=19, color=COLOR_GOLD, weight=BOLD)
        sub6 = Text("Then:  c₁ = -3(0)   ➔   c₁ = 0", font_size=19, color=COLOR_GOLD, weight=BOLD)

        s3_grp = VGroup(s3_title, sub1, sub2, sub3, sub4, sub5, sub6)
        s3_grp.arrange(DOWN, buff=0.14).next_to(calc_card.get_top(), DOWN, buff=0.24)

        for item in [s3_title, sub1, sub2, sub3, sub4, sub5, sub6]:
            self.play(Write(item), run_time=1.1)
            self.wait(0.9)
        self.wait(1.8)

        # Step 4: Determinant & Parallelogram
        self.play(FadeOut(s3_grp), run_time=0.9)

        det_title = Text("Step 4: Geometric Determinant Verification", font_size=16, color=COLOR_MUTED)
        det_calc  = Text("det [ 1  3 ; 2  4 ] = (1)(4) - (3)(2) = -2 ≠ 0",
                         font_size=17, color=COLOR_PURPLE, weight=BOLD)
        det_geom  = Text("Parallelogram Area = |det| = 2 > 0 (Non-Zero Area!)",
                         font_size=16, color=COLOR_GOLD)
        det_sub   = Text("Non-zero determinant ➔ ONLY trivial solution exists!",
                         font_size=15, color="#c8d8f0")

        verdict_badge = Text("CONCLUSION: LINEARLY INDEPENDENT",
                             font_size=20, color=COLOR_INDEPENDENT, weight=BOLD)
        verdict_note  = Text("c₁ = 0  and  c₂ = 0  (Trivial solution only)",
                             font_size=16, color=COLOR_INDEPENDENT)

        final_panel_grp = VGroup(det_title, det_calc, det_geom, det_sub, verdict_badge, verdict_note)
        final_panel_grp.arrange(DOWN, buff=0.17).next_to(calc_card.get_top(), DOWN, buff=0.24)

        poly = Polygon(
            plane.c2p(0, 0), plane.c2p(1, 2),
            plane.c2p(4, 6), plane.c2p(3, 4),
            color=COLOR_PURPLE, stroke_width=2.2,
            fill_color=COLOR_PURPLE, fill_opacity=0.32
        )
        area_label = Text("Area = 2", font_size=16, color=COLOR_PURPLE, weight=BOLD).move_to(plane.c2p(2, 3))

        self.play(FadeIn(poly), FadeIn(area_label), Write(final_panel_grp), run_time=2.3)
        self.wait(4.5)

        self.play(
            FadeOut(h_outer), FadeOut(header_box), FadeOut(h_top), FadeOut(header_text), FadeOut(badge),
            FadeOut(p_outer), FadeOut(prob_box), FadeOut(prob_content),
            FadeOut(c_outer), FadeOut(calc_card), FadeOut(final_panel_grp),
            FadeOut(poly), FadeOut(area_label),
            FadeOut(plane), FadeOut(origin_dot),
            FadeOut(vec_v1), FadeOut(vec_v2), FadeOut(v1_dot), FadeOut(v2_dot),
            FadeOut(label_v1), FadeOut(label_v2),
            FadeOut(line1), FadeOut(line2),
            run_time=1.4
        )
