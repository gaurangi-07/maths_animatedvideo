"""
Scene 1: Introduction and Hook — Enhanced UI Edition
Topic: Linear Dependence and Linear Independence of Vectors
Duration: ~35 seconds | Roll: E25B070568
"""

from manim import *
import sys, os
sys.path.append(os.path.dirname(__file__))
from styles import *

class Scene1Intro(Scene):
    def construct(self):
        self.camera.background_color = COLOR_BG

        # ─────────────────────────────────────────────────────────
        # 0. Dot-grid background texture
        # ─────────────────────────────────────────────────────────
        dots = VGroup()
        for r in range(11):
            for c in range(19):
                d = Dot(radius=0.022, color="#152136")
                d.move_to(np.array([c * 0.75 - 7.0, r * 0.65 - 3.4, 0]))
                dots.add(d)
        self.add(dots)

        # ─────────────────────────────────────────────────────────
        # 1. Opening Assessment Frame — enhanced glow card
        # ─────────────────────────────────────────────────────────
        # Outer glow ring
        outer_ring = RoundedRectangle(
            corner_radius=0.35, width=11.9, height=5.9,
            stroke_color=COLOR_ACCENT, stroke_width=1.0,
            fill_opacity=0.0
        ).set_stroke(opacity=0.35)
        meta_box = create_glass_card(
            width=11.6, height=5.6,
            stroke_color=COLOR_ACCENT, fill_color="#07101f", fill_opacity=0.96
        )

        # Thin top colour bar
        top_bar = Rectangle(width=11.6, height=0.18, fill_color=COLOR_ACCENT,
                             fill_opacity=1, stroke_width=0)
        top_bar.align_to(meta_box, UP)

        badge = create_scene_badge("SCENE 01", COLOR_ACCENT)

        meta_course = Text("LINEAR ALGEBRA & CALCULUS (M3)",
                           font_size=24, color=COLOR_ACCENT, weight=BOLD)
        meta_sub    = Text("INTERNAL ASSESSMENT  •  PROJECT OPTION 1: MATHEMATICAL ANIMATION",
                           font_size=16, color=COLOR_MUTED)

        # Divider line
        div = Line(LEFT * 4.8, RIGHT * 4.8, stroke_color=COLOR_GOLD, stroke_width=1.4,
                   stroke_opacity=0.6)

        meta_title  = Text("Linear Dependence & Independence",
                           font_size=40, color=COLOR_TEXT, weight=BOLD)
        meta_author = Text(f"Student: Gaurangi Srivastava   |   Roll No: E25B070568",
                           font_size=20, color=COLOR_GOLD, weight=BOLD)
        meta_spec   = Text("Visual-Only Concept Animation  •  1920 × 1080  •  60 fps",
                           font_size=15, color=COLOR_MUTED)

        meta_group = VGroup(
            meta_course, meta_sub, div, meta_title, meta_author, meta_spec
        ).arrange(DOWN, buff=0.3)
        meta_group.move_to(meta_box).shift(DOWN * 0.1)

        badge.align_to(meta_box, UP + LEFT).shift(RIGHT * 0.4 + DOWN * 0.6)

        opening_frame = VGroup(outer_ring, meta_box, top_bar, meta_group, badge)

        self.play(
            FadeIn(outer_ring, scale=0.92),
            FadeIn(meta_box, scale=0.95),
            run_time=0.8
        )
        self.play(
            FadeIn(top_bar),
            FadeIn(badge),
            Write(meta_group),
            run_time=2.0
        )
        self.wait(4.5)
        self.play(FadeOut(opening_frame, shift=UP * 0.5), run_time=1.2)

        # ─────────────────────────────────────────────────────────
        # 2. Animated Coordinate Plane
        # ─────────────────────────────────────────────────────────
        plane = create_axes((-7, 7, 1), (-4, 4, 1))
        ax_labels = plane.get_axis_labels(
            x_label=Text("x", font_size=20, color=COLOR_MUTED),
            y_label=Text("y", font_size=20, color=COLOR_MUTED)
        )
        # Origin dot
        origin_dot = Dot(plane.c2p(0, 0), radius=0.1, color=COLOR_ACCENT)

        self.play(Create(plane), FadeIn(ax_labels), run_time=1.8)
        self.play(GrowFromCenter(origin_dot), run_time=0.5)
        self.wait(0.8)

        # ─────────────────────────────────────────────────────────
        # 3. Multiple vectors from origin — staggered, glowing
        # ─────────────────────────────────────────────────────────
        origin = plane.c2p(0, 0)
        v_data = [
            (plane.c2p(2.5, 1.8),  COLOR_U),
            (plane.c2p(-2.0, 2.2), COLOR_V),
            (plane.c2p(-3.0,-1.8), COLOR_W),
            (plane.c2p(3.2, -1.5), "#f472b6"),
        ]
        vecs = [
            Arrow(origin, tip, buff=0, color=col,
                  stroke_width=5.5,
                  max_tip_length_to_length_ratio=0.22)
            for tip, col in v_data
        ]
        # Glow dots at tips
        tip_dots = [Dot(tip, radius=0.08, color=col).set_opacity(0.7)
                    for tip, col in v_data]

        self.play(*[GrowArrow(v) for v in vecs], run_time=1.8)
        self.play(*[FadeIn(td) for td in tip_dots], run_time=0.4)
        self.wait(1.2)

        # ─────────────────────────────────────────────────────────
        # 4. Vectors morph to new positions
        # ─────────────────────────────────────────────────────────
        new_tips = [
            plane.c2p(1.2, 3.2),
            plane.c2p(-3.5, 1.0),
            plane.c2p(-1.5,-2.8),
            plane.c2p(2.0, -2.5),
        ]
        new_vecs = [
            Arrow(origin, nt, buff=0, color=v_data[i][1],
                  stroke_width=5.5,
                  max_tip_length_to_length_ratio=0.22)
            for i, nt in enumerate(new_tips)
        ]
        new_dots = [Dot(nt, radius=0.08, color=v_data[i][1]).set_opacity(0.7)
                    for i, nt in enumerate(new_tips)]

        self.play(
            *[Transform(vecs[i], new_vecs[i]) for i in range(4)],
            *[Transform(tip_dots[i], new_dots[i]) for i in range(4)],
            run_time=2.5, rate_func=smooth
        )
        self.wait(1.2)

        # ─────────────────────────────────────────────────────────
        # 5. Motivating question — glowing card
        # ─────────────────────────────────────────────────────────
        q_outer = RoundedRectangle(corner_radius=0.30, width=10.3, height=2.5,
                                   stroke_color=COLOR_ACCENT, stroke_width=0.8,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        q_card  = create_glass_card(width=10.0, height=2.2,
                                    stroke_color=COLOR_ACCENT, fill_opacity=0.93)
        q_card.to_edge(UP, buff=0.65)
        q_outer.move_to(q_card)

        q_text = Text('"Can one vector be created using other vectors?"',
                      font_size=27, color=COLOR_TEXT, weight=BOLD)
        q_sub  = Text("Or does each vector contribute a genuinely new direction?",
                      font_size=19, color=COLOR_ACCENT)
        q_group = VGroup(q_text, q_sub).arrange(DOWN, buff=0.22).move_to(q_card)

        self.play(
            FadeIn(q_outer), FadeIn(q_card),
            Write(q_group),
            run_time=1.8
        )
        self.wait(5.0)

        # ─────────────────────────────────────────────────────────
        # 6. Title Banner — gold-stroked glow card
        # ─────────────────────────────────────────────────────────
        self.play(
            *[FadeOut(v) for v in vecs],
            *[FadeOut(td) for td in tip_dots],
            FadeOut(q_outer), FadeOut(q_card), FadeOut(q_group),
            FadeOut(origin_dot),
            plane.animate.set_opacity(0.18),
            run_time=1.3
        )

        t_outer = RoundedRectangle(corner_radius=0.35, width=11.4, height=3.5,
                                   stroke_color=COLOR_GOLD, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        t_box   = create_glass_card(width=11.1, height=3.2,
                                    stroke_color=COLOR_GOLD,
                                    fill_color="#07101f", fill_opacity=0.96)
        t_top   = Rectangle(width=11.1, height=0.16, fill_color=COLOR_GOLD,
                             fill_opacity=1, stroke_width=0)
        t_top.align_to(t_box, UP)

        main_title = Text("LINEAR DEPENDENCE & INDEPENDENCE",
                          font_size=36, color=COLOR_TEXT, weight=BOLD)
        subtitle   = Text("Understanding Geometric Relationships Between Vectors",
                          font_size=22, color=COLOR_GOLD)
        guide_note = Text("Visual-only exploration of span, combinations, and redundancy",
                          font_size=17, color=COLOR_MUTED)

        title_content = VGroup(main_title, subtitle, guide_note).arrange(DOWN, buff=0.3)
        title_content.move_to(t_box)

        self.play(
            FadeIn(t_outer, scale=0.92),
            FadeIn(t_box, scale=0.96),
            FadeIn(t_top),
            run_time=0.8
        )
        self.play(Write(title_content), run_time=2.0)
        self.wait(5.5)
        self.play(
            FadeOut(t_outer), FadeOut(t_box), FadeOut(t_top),
            FadeOut(title_content),
            FadeOut(plane), FadeOut(ax_labels),
            run_time=1.5
        )
