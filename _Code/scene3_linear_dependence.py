"""
Scene 3: Linear Dependence — Enhanced UI Edition
Topic: Linear Dependence and Linear Independence of Vectors
Duration: ~50 seconds | Roll: E25B070568
"""

from manim import *
import sys, os
sys.path.append(os.path.dirname(__file__))
from styles import *

class Scene3LinearDependence(Scene):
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
        badge = create_scene_badge("SCENE 03", COLOR_DEPENDENT)
        badge.to_corner(UL, buff=0.3)

        h_outer = RoundedRectangle(corner_radius=0.28, width=8.1, height=0.95,
                                   stroke_color=COLOR_DEPENDENT, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        header_box  = create_glass_card(width=7.8, height=0.80,
                                        stroke_color=COLOR_DEPENDENT,
                                        fill_color="#120408", fill_opacity=0.95)
        header_text = Text("CONCEPT 2: LINEAR DEPENDENCE",
                           font_size=23, color=COLOR_DEPENDENT, weight=BOLD)
        header_group = VGroup(header_box, header_text)
        header_group.to_edge(UP, buff=0.3)
        h_outer.move_to(header_box)
        h_top = Rectangle(width=7.8, height=0.12, fill_color=COLOR_DEPENDENT,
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
            x_range=[-1, 5, 1], y_range=[-1, 6, 1],
            x_length=5.5, y_length=5.2,
            background_line_style={"stroke_color": COLOR_GRID,
                                   "stroke_width": 1.2, "stroke_opacity": 0.6},
            axis_config={"color": COLOR_AXES, "stroke_width": 2.2,
                         "include_numbers": False},
        ).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)

        origin_dot = Dot(plane.c2p(0, 0), radius=0.1, color=COLOR_DEPENDENT)
        self.play(Create(plane), run_time=1.4)
        self.play(GrowFromCenter(origin_dot), run_time=0.4)
        origin = plane.c2p(0, 0)

        # ─────────────────────────────────────────────────────────
        # 3. Math panel + Vectors v1 and v2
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

        v1_target = plane.c2p(1, 2)
        v2_target = plane.c2p(2, 4)

        vec_v1   = Arrow(origin, v1_target, buff=0, color=COLOR_V1, stroke_width=6,
                         max_tip_length_to_length_ratio=0.22)
        label_v1 = Text("v₁ = [ 1 , 2 ]ᵀ", font_size=20, color=COLOR_V1, weight=BOLD).next_to(v1_target, UL, buff=0.15)
        v1_dot   = Dot(v1_target, radius=0.08, color=COLOR_V1).set_opacity(0.8)

        self.play(GrowArrow(vec_v1), FadeIn(label_v1), FadeIn(v1_dot), run_time=1.4)
        self.wait(0.8)

        vec_v2   = Arrow(origin, v2_target, buff=0, color=COLOR_V2, stroke_width=6,
                         max_tip_length_to_length_ratio=0.20)
        label_v2 = Text("v₂ = [ 2 , 4 ]ᵀ", font_size=20, color=COLOR_V2, weight=BOLD).next_to(v2_target, UL, buff=0.15)
        v2_dot   = Dot(v2_target, radius=0.08, color=COLOR_V2).set_opacity(0.8)

        span_line = DashedLine(
            start=plane.c2p(-0.5, -1), end=plane.c2p(2.5, 5),
            color=COLOR_DEPENDENT, stroke_width=2.5, dash_length=0.15
        )
        span_text = Text("Collinear Line (1D Subspace)", font_size=15, color=COLOR_DEPENDENT, weight=BOLD)
        span_text.next_to(plane.c2p(2.5, 5), DR, buff=0.1)

        self.play(Create(span_line), FadeIn(span_text), run_time=1.1)
        self.play(GrowArrow(vec_v2), FadeIn(label_v2), FadeIn(v2_dot), run_time=1.8)
        self.wait(1.3)

        # ─────────────────────────────────────────────────────────
        # 4. Scalar Relationship & Visual Overlap
        # ─────────────────────────────────────────────────────────
        rel_text1 = Text("Direct Observation:", font_size=17, color=COLOR_MUTED)
        rel_eq    = Text("v₂ = 2 · v₁", font_size=26, color=COLOR_V2, weight=BOLD)
        rel_sub   = Text("v₂ is a pure scalar multiple of v₁!", font_size=16, color=COLOR_GOLD)
        rel_grp   = VGroup(rel_text1, rel_eq, rel_sub).arrange(DOWN, buff=0.14)
        rel_grp.next_to(math_card.get_top(), DOWN, buff=0.35)

        self.play(Write(rel_grp), run_time=1.8)

        self.play(
            vec_v1.animate.set_color(COLOR_V1).set_stroke_width(9),
            vec_v2.animate.set_color(COLOR_V2).set_stroke_width(5),
            run_time=0.9
        )
        self.play(
            vec_v1.animate.set_stroke_width(5.5),
            vec_v2.animate.set_stroke_width(5.5),
            run_time=0.9
        )
        self.wait(1.2)

        # ─────────────────────────────────────────────────────────
        # 5. Homogeneous Equation & Non-Trivial Solution
        # ─────────────────────────────────────────────────────────
        test_title   = Text("Linear Dependence Test:", font_size=17, color=COLOR_MUTED)
        test_eq      = Text("c₁v₁ + c₂v₂ = 0", font_size=22, color=COLOR_TEXT, weight=BOLD)
        rearrange_eq = Text("2v₁ - 1v₂ = 0", font_size=22, color=COLOR_DEPENDENT, weight=BOLD)
        sol_text     = Text("Solution: c₁ = 2 ≠ 0 , c₂ = -1 ≠ 0", font_size=16, color="#ff9999")
        verdict_text = Text("➔ Non-Zero Solution Exists!", font_size=19, color=COLOR_DEPENDENT, weight=BOLD)

        test_grp = VGroup(test_title, test_eq, rearrange_eq, sol_text, verdict_text)
        test_grp.arrange(DOWN, buff=0.14).next_to(rel_grp, DOWN, buff=0.28)

        self.play(Write(test_title), Write(test_eq), run_time=1.4)
        self.wait(0.8)
        self.play(Write(rearrange_eq), Write(sol_text), Write(verdict_text), run_time=2.3)
        self.wait(2.5)

        # Unreachable point demo
        off_pt    = plane.c2p(3, 1)
        off_dot   = Dot(off_pt, color=COLOR_DEPENDENT, radius=0.1)
        off_cross = Text("✗ Unreachable (3, 1)", font_size=15, color=COLOR_DEPENDENT, weight=BOLD)
        off_cross.next_to(off_dot, DR, buff=0.1)
        trap_note = Text("Combinations CANNOT leave y = 2x!", font_size=15, color="#ff9999")
        trap_note.next_to(verdict_text, DOWN, buff=0.18)

        self.play(FadeIn(off_dot), FadeIn(off_cross), Write(trap_note), run_time=1.4)
        self.wait(2.8)
        self.play(FadeOut(off_dot), FadeOut(off_cross), FadeOut(trap_note), run_time=0.9)

        # ─────────────────────────────────────────────────────────
        # 6. Formal Definition & Geometric Redundancy Card
        # ─────────────────────────────────────────────────────────
        self.play(
            FadeOut(m_outer), FadeOut(math_card), FadeOut(rel_grp), FadeOut(test_grp),
            plane.animate.set_opacity(0.2),
            span_line.animate.set_opacity(0.2),
            span_text.animate.set_opacity(0.2),
            vec_v1.animate.set_opacity(0.25), vec_v2.animate.set_opacity(0.25),
            label_v1.animate.set_opacity(0.25), label_v2.animate.set_opacity(0.25),
            v1_dot.animate.set_opacity(0.2), v2_dot.animate.set_opacity(0.2),
            origin_dot.animate.set_opacity(0.2),
            run_time=1.1
        )

        d_outer = RoundedRectangle(corner_radius=0.30, width=10.35, height=4.45,
                                   stroke_color=COLOR_DEPENDENT, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        def_box = create_glass_card(width=10.1, height=4.25,
                                    stroke_color=COLOR_DEPENDENT,
                                    fill_color="#120408", fill_opacity=0.96)
        d_top = Rectangle(width=10.1, height=0.14, fill_color=COLOR_DEPENDENT,
                          fill_opacity=1, stroke_width=0).align_to(def_box, UP)

        def_badge = Text("STATUS: LINEARLY DEPENDENT", font_size=24, color=COLOR_DEPENDENT, weight=BOLD)
        def_div   = Line(LEFT*4.0, RIGHT*4.0, stroke_color=COLOR_DEPENDENT,
                         stroke_width=1.2, stroke_opacity=0.5)
        def_line1 = Text("Formal Definition:", font_size=17, color=COLOR_MUTED)
        def_line2 = Text(
            '"A set of vectors is linearly dependent if at least one vector\ncan be expressed as a linear combination of the other vectors."',
            font_size=19, color=COLOR_TEXT, weight=BOLD, line_spacing=0.8
        )
        def_takeaway1 = Text("• Geometric Reality: Vector v₂ adds NO NEW DIRECTION.", font_size=17, color="#e2b8b8")
        def_takeaway2 = Text("• Redundancy: Vectors collapse onto a 1-dimensional line.", font_size=17, color=COLOR_GOLD)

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
            FadeOut(span_line), FadeOut(span_text),
            FadeOut(vec_v1), FadeOut(vec_v2), FadeOut(v1_dot), FadeOut(v2_dot),
            FadeOut(label_v1), FadeOut(label_v2),
            run_time=1.4
        )
