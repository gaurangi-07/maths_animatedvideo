"""
Scene 4: Linear Independence — Enhanced UI Edition
Topic: Linear Dependence and Linear Independence of Vectors
Duration: ~50 seconds | Roll: E25B070568
"""

from manim import *
import sys, os
sys.path.append(os.path.dirname(__file__))
from styles import *

class Scene4LinearIndependence(Scene):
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
        badge = create_scene_badge("SCENE 04", COLOR_INDEPENDENT)
        badge.to_corner(UL, buff=0.3)

        h_outer = RoundedRectangle(corner_radius=0.28, width=8.1, height=0.95,
                                   stroke_color=COLOR_INDEPENDENT, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        header_box  = create_glass_card(width=7.8, height=0.80,
                                        stroke_color=COLOR_INDEPENDENT,
                                        fill_color="#030f09", fill_opacity=0.95)
        header_text = Text("CONCEPT 3: LINEAR INDEPENDENCE",
                           font_size=23, color=COLOR_INDEPENDENT, weight=BOLD)
        header_group = VGroup(header_box, header_text)
        header_group.to_edge(UP, buff=0.3)
        h_outer.move_to(header_box)
        h_top = Rectangle(width=7.8, height=0.12, fill_color=COLOR_INDEPENDENT,
                          fill_opacity=1, stroke_width=0).align_to(header_box, UP)

        self.play(
            FadeIn(badge),
            FadeIn(h_outer), FadeIn(header_box), FadeIn(h_top),
            Write(header_text),
            run_time=1.0
        )

        # ─────────────────────────────────────────────────────────
        # 2. Coordinate Grid
        # ─────────────────────────────────────────────────────────
        plane = NumberPlane(
            x_range=[-1, 5, 1], y_range=[-1, 5, 1],
            x_length=5.5, y_length=5.2,
            background_line_style={"stroke_color": COLOR_GRID,
                                   "stroke_width": 1.2, "stroke_opacity": 0.6},
            axis_config={"color": COLOR_AXES, "stroke_width": 2.2,
                         "include_numbers": False},
        ).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)

        origin_dot = Dot(plane.c2p(0, 0), radius=0.1, color=COLOR_INDEPENDENT)
        self.play(Create(plane), run_time=1.4)
        self.play(GrowFromCenter(origin_dot), run_time=0.4)
        origin = plane.c2p(0, 0)

        # ─────────────────────────────────────────────────────────
        # 3. Math panel + Vectors v1 = (1,0) and v2 = (0,1)
        # ─────────────────────────────────────────────────────────
        m_outer = RoundedRectangle(corner_radius=0.28, width=6.05, height=5.35,
                                   stroke_color="#334f70", stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        math_card = create_glass_card(width=5.8, height=5.2,
                                      stroke_color="#334f70",
                                      fill_color="#08121f", fill_opacity=0.93)
        math_card.to_edge(RIGHT, buff=0.6).shift(DOWN * 0.3)
        m_outer.move_to(math_card)
        self.play(FadeIn(m_outer), FadeIn(math_card), run_time=0.7)

        v1_target = plane.c2p(2, 0)
        v2_target = plane.c2p(0, 2)

        vec_v1   = Arrow(origin, v1_target, buff=0, color=COLOR_INDEPENDENT, stroke_width=6,
                         max_tip_length_to_length_ratio=0.22)
        label_v1 = Text("v₁ = [ 1 , 0 ]ᵀ", font_size=20, color=COLOR_INDEPENDENT, weight=BOLD).next_to(v1_target, DOWN, buff=0.2)
        v1_dot   = Dot(v1_target, radius=0.08, color=COLOR_INDEPENDENT).set_opacity(0.8)

        vec_v2   = Arrow(origin, v2_target, buff=0, color=COLOR_PURPLE, stroke_width=6,
                         max_tip_length_to_length_ratio=0.22)
        label_v2 = Text("v₂ = [ 0 , 1 ]ᵀ", font_size=20, color=COLOR_PURPLE, weight=BOLD).next_to(v2_target, LEFT, buff=0.2)
        v2_dot   = Dot(v2_target, radius=0.08, color=COLOR_PURPLE).set_opacity(0.8)

        self.play(GrowArrow(vec_v1), FadeIn(label_v1), FadeIn(v1_dot), run_time=1.4)
        self.wait(0.8)
        self.play(GrowArrow(vec_v2), FadeIn(label_v2), FadeIn(v2_dot), run_time=1.4)
        self.wait(1.3)

        # ─────────────────────────────────────────────────────────
        # 4. Show Scaling Cannot Create the Other
        # ─────────────────────────────────────────────────────────
        scale_demo_label = Text("Testing Cross-Generation:", font_size=17, color=COLOR_MUTED)
        scale_demo_note  = Text("Can scaling v₁ ever reach v₂?", font_size=19, color=COLOR_GOLD, weight=BOLD)
        scale_grp = VGroup(scale_demo_label, scale_demo_note).arrange(DOWN, buff=0.14)
        scale_grp.next_to(math_card.get_top(), DOWN, buff=0.35)

        self.play(Write(scale_grp), run_time=1.4)

        vec_v1_stretch = Arrow(origin, plane.c2p(4, 0), buff=0, color=COLOR_INDEPENDENT, stroke_width=6,
                               max_tip_length_to_length_ratio=0.15)
        self.play(Transform(vec_v1, vec_v1_stretch), run_time=1.4)
        self.play(Transform(vec_v1, Arrow(origin, v1_target, buff=0, color=COLOR_INDEPENDENT, stroke_width=6,
                                          max_tip_length_to_length_ratio=0.22)), run_time=1.1)

        impossible_text = Text("c · [ 1 , 0 ]ᵀ = [ c , 0 ]ᵀ ≠ [ 0 , 1 ]ᵀ",
                               font_size=18, color=COLOR_DEPENDENT, weight=BOLD).next_to(scale_grp, DOWN, buff=0.24)
        impossible_sub  = Text("Vertical component is always 0!",
                               font_size=16, color="#c8d8f0").next_to(impossible_text, DOWN, buff=0.14)

        self.play(Write(impossible_text), FadeIn(impossible_sub), run_time=1.8)
        self.wait(1.8)

        # ─────────────────────────────────────────────────────────
        # 5. Algebraic Homogeneous Test: Only Trivial Solution
        # ─────────────────────────────────────────────────────────
        self.play(FadeOut(scale_grp), FadeOut(impossible_text), FadeOut(impossible_sub), run_time=0.9)

        eq_title  = Text("Test: c₁v₁ + c₂v₂ = 0", font_size=20, color=COLOR_TEXT, weight=BOLD)
        eq_expand = Text("c₁[ 1 , 0 ]ᵀ + c₂[ 0 , 1 ]ᵀ = [ 0 , 0 ]ᵀ", font_size=17, color=COLOR_ACCENT)
        eq_matrix = Text("➔ [ c₁ , c₂ ]ᵀ = [ 0 , 0 ]ᵀ", font_size=20, color=COLOR_GOLD, weight=BOLD)

        sol_c1  = Text("c₁ = 0", font_size=22, color=COLOR_INDEPENDENT, weight=BOLD)
        sol_c2  = Text("c₂ = 0", font_size=22, color=COLOR_INDEPENDENT, weight=BOLD)
        sol_grp = VGroup(sol_c1, sol_c2).arrange(RIGHT, buff=0.5)

        trivial_verdict = Text("ONLY the Trivial Solution Exists!", font_size=19, color=COLOR_INDEPENDENT, weight=BOLD)

        algebra_group = VGroup(eq_title, eq_expand, eq_matrix, sol_grp, trivial_verdict)
        algebra_group.arrange(DOWN, buff=0.20).next_to(math_card.get_top(), DOWN, buff=0.35)

        self.play(Write(algebra_group), run_time=2.8)
        self.wait(2.5)

        span_demo_note = Text("Each vector controls an independent axis:", font_size=15, color=COLOR_INDEPENDENT)
        span_demo_eq   = Text("Any [ x , y ]ᵀ = x·v₁ + y·v₂", font_size=17, color=COLOR_ACCENT, weight=BOLD)
        span_demo_grp  = VGroup(span_demo_note, span_demo_eq).arrange(DOWN, buff=0.14).next_to(trivial_verdict, DOWN, buff=0.22)

        target_pt  = plane.c2p(3, 2)
        target_dot = Dot(target_pt, color=COLOR_GOLD, radius=0.09)
        target_lbl = Text("Point (3, 2)", font_size=15, color=COLOR_GOLD, weight=BOLD).next_to(target_dot, UR, buff=0.1)

        self.play(Write(span_demo_grp), FadeIn(target_dot), FadeIn(target_lbl), run_time=1.6)
        self.wait(2.8)
        self.play(FadeOut(span_demo_grp), FadeOut(target_dot), FadeOut(target_lbl), run_time=0.9)

        # ─────────────────────────────────────────────────────────
        # 6. Formal Definition & Geometric Independence Card
        # ─────────────────────────────────────────────────────────
        self.play(
            FadeOut(m_outer), FadeOut(math_card), FadeOut(algebra_group),
            plane.animate.set_opacity(0.2),
            vec_v1.animate.set_opacity(0.25), vec_v2.animate.set_opacity(0.25),
            label_v1.animate.set_opacity(0.25), label_v2.animate.set_opacity(0.25),
            v1_dot.animate.set_opacity(0.2), v2_dot.animate.set_opacity(0.2),
            origin_dot.animate.set_opacity(0.2),
            run_time=1.1
        )

        d_outer = RoundedRectangle(corner_radius=0.30, width=10.35, height=4.45,
                                   stroke_color=COLOR_INDEPENDENT, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        def_box = create_glass_card(width=10.1, height=4.25,
                                    stroke_color=COLOR_INDEPENDENT,
                                    fill_color="#030f09", fill_opacity=0.96)
        d_top = Rectangle(width=10.1, height=0.14, fill_color=COLOR_INDEPENDENT,
                          fill_opacity=1, stroke_width=0).align_to(def_box, UP)

        def_badge = Text("STATUS: LINEARLY INDEPENDENT", font_size=24, color=COLOR_INDEPENDENT, weight=BOLD)
        def_div   = Line(LEFT*4.0, RIGHT*4.0, stroke_color=COLOR_INDEPENDENT,
                         stroke_width=1.2, stroke_opacity=0.5)
        def_line1 = Text("Formal Definition:", font_size=17, color=COLOR_MUTED)
        def_line2 = Text(
            '"A set of vectors is linearly independent if no vector\ncan be expressed as a linear combination of the remaining vectors."',
            font_size=19, color=COLOR_TEXT, weight=BOLD, line_spacing=0.8
        )
        def_takeaway1 = Text("• Geometric Reality: Every vector contributes a NEW DIRECTION.", font_size=17, color="#b8e8d8")
        def_takeaway2 = Text("• Zero Redundancy: Spans the full 2-dimensional space ℝ².", font_size=17, color=COLOR_ACCENT)

        def_content = VGroup(def_badge, def_div, def_line1, def_line2, def_takeaway1, def_takeaway2)
        def_content.arrange(DOWN, buff=0.20).move_to(def_box)

        self.play(
            FadeIn(d_outer), FadeIn(def_box), FadeIn(d_top),
            Write(def_content), run_time=2.3
        )
        self.wait(6.5)

        self.play(
            FadeOut(d_outer), FadeOut(def_box), FadeOut(d_top), FadeOut(def_content),
            FadeOut(h_outer), FadeOut(header_box), FadeOut(h_top), FadeOut(header_text), FadeOut(badge),
            FadeOut(plane), FadeOut(origin_dot),
            FadeOut(vec_v1), FadeOut(vec_v2), FadeOut(v1_dot), FadeOut(v2_dot),
            FadeOut(label_v1), FadeOut(label_v2),
            run_time=1.4
        )
