"""
Scene 6: Final Comparison, Summary & Closing Credits — Enhanced UI Edition
Topic: Linear Dependence and Linear Independence of Vectors
Duration: ~45 seconds | Roll: E25B070568
"""

from manim import *
import sys, os
sys.path.append(os.path.dirname(__file__))
from styles import *

class Scene6SummaryCredits(Scene):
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
        badge = create_scene_badge("SCENE 06", COLOR_GOLD)
        badge.to_corner(UL, buff=0.3)

        header_outer = RoundedRectangle(corner_radius=0.30, width=9.85, height=1.05,
                                        stroke_color=COLOR_ACCENT, stroke_width=0.9,
                                        fill_opacity=0).set_stroke(opacity=0.4)
        header_box   = create_glass_card(width=9.6, height=0.85,
                                         stroke_color=COLOR_ACCENT,
                                         fill_color="#061020", fill_opacity=0.95)
        header_box.to_edge(UP, buff=0.3).shift(RIGHT * 1.15)
        header_outer.move_to(header_box)

        header_top = Rectangle(width=9.6, height=0.12, fill_color=COLOR_ACCENT,
                                fill_opacity=1, stroke_width=0)
        header_top.align_to(header_box, UP).set_x(header_box.get_x())

        header_text = Text("SUMMARY: LINEAR DEPENDENCE vs INDEPENDENCE",
                           font_size=21, color=COLOR_ACCENT, weight=BOLD)
        header_text.move_to(header_box)

        self.play(
            FadeIn(badge),
            FadeIn(header_outer), FadeIn(header_box), FadeIn(header_top),
            Write(header_text),
            run_time=1.2
        )

        # ─────────────────────────────────────────────────────────
        # 2. Split-screen comparison cards
        # ─────────────────────────────────────────────────────────
        # LEFT — Dependence (red)
        l_outer = RoundedRectangle(corner_radius=0.30, width=6.05, height=4.65,
                                   stroke_color=COLOR_DEPENDENT, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        left_box = create_glass_card(width=5.8, height=4.5,
                                     stroke_color=COLOR_DEPENDENT,
                                     fill_color="#120408", fill_opacity=0.95)
        left_box.shift(LEFT * 3.3 + DOWN * 0.35)
        l_outer.move_to(left_box)

        l_top = Rectangle(width=5.8, height=0.14, fill_color=COLOR_DEPENDENT,
                          fill_opacity=1, stroke_width=0).align_to(left_box, UP).set_x(left_box.get_x())

        left_title = Text("LINEAR DEPENDENCE", font_size=20, color=COLOR_DEPENDENT, weight=BOLD)
        ld_1 = Text("● Redundant Direction", font_size=15, color="#ff9999", weight=BOLD)
        ld_2 = Text("● v₂ can be formed from v₁  (v₂ = 2v₁)", font_size=14, color="#e2b8b8")
        ld_3 = Text("● Non-trivial solution exists:\n  c₁v₁ + c₂v₂ = 0  with  c ≠ 0",
                    font_size=14, color="#e2b8b8", line_spacing=0.75)
        ld_4 = Text("● Span collapses (lower dimension)", font_size=14, color="#e2b8b8")
        ld_5 = Text("● Example:  [1, 2]ᵀ  and  [2, 4]ᵀ", font_size=14, color=COLOR_GOLD)

        left_content = VGroup(left_title, ld_1, ld_2, ld_3, ld_4, ld_5)
        left_content.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        left_content.move_to(left_box).shift(RIGHT * 0.1)
        left_title.set_x(left_box.get_x())

        # RIGHT — Independence (green)
        r_outer = RoundedRectangle(corner_radius=0.30, width=6.05, height=4.65,
                                   stroke_color=COLOR_INDEPENDENT, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        right_box = create_glass_card(width=5.8, height=4.5,
                                      stroke_color=COLOR_INDEPENDENT,
                                      fill_color="#030f09", fill_opacity=0.95)
        right_box.shift(RIGHT * 3.3 + DOWN * 0.35)
        r_outer.move_to(right_box)

        r_top = Rectangle(width=5.8, height=0.14, fill_color=COLOR_INDEPENDENT,
                          fill_opacity=1, stroke_width=0).align_to(right_box, UP).set_x(right_box.get_x())

        right_title = Text("LINEAR INDEPENDENCE", font_size=20, color=COLOR_INDEPENDENT, weight=BOLD)
        li_1 = Text("● Unique Brand-New Direction", font_size=15, color="#88ffcc", weight=BOLD)
        li_2 = Text("● No vector can be formed from others", font_size=14, color="#b8e8d8")
        li_3 = Text("● Only trivial solution:\n  c₁v₁ + c₂v₂ = 0  ⟹  all cᵢ = 0",
                    font_size=14, color="#b8e8d8", line_spacing=0.75)
        li_4 = Text("● Full span preserved:  Span{v₁, v₂} = ℝ²", font_size=14, color="#b8e8d8")
        li_5 = Text("● Example:  [1, 0]ᵀ  and  [0, 1]ᵀ", font_size=14, color=COLOR_ACCENT)

        right_content = VGroup(right_title, li_1, li_2, li_3, li_4, li_5)
        right_content.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        right_content.move_to(right_box).shift(RIGHT * 0.1)
        right_title.set_x(right_box.get_x())

        # Animate left card
        self.play(
            FadeIn(l_outer), FadeIn(left_box), FadeIn(l_top),
            Write(left_content),
            run_time=1.8
        )
        self.wait(1.0)
        # Animate right card
        self.play(
            FadeIn(r_outer), FadeIn(right_box), FadeIn(r_top),
            Write(right_content),
            run_time=1.8
        )
        self.wait(6.5)

        # ─────────────────────────────────────────────────────────
        # 3. Universal Mathematical Test Card
        # ─────────────────────────────────────────────────────────
        self.play(
            FadeOut(l_outer), FadeOut(left_box), FadeOut(l_top), FadeOut(left_content),
            FadeOut(r_outer), FadeOut(right_box), FadeOut(r_top), FadeOut(right_content),
            run_time=1.0
        )

        t_outer = RoundedRectangle(corner_radius=0.35, width=11.55, height=4.85,
                                   stroke_color=COLOR_GOLD, stroke_width=0.9,
                                   fill_opacity=0).set_stroke(opacity=0.4)
        test_box = create_glass_card(width=11.3, height=4.65,
                                     stroke_color=COLOR_GOLD,
                                     fill_color="#0d0d00", fill_opacity=0.96)
        test_box.shift(DOWN * 0.15)
        t_outer.move_to(test_box)

        t_top = Rectangle(width=11.3, height=0.15, fill_color=COLOR_GOLD,
                          fill_opacity=1, stroke_width=0).align_to(test_box, UP)

        test_heading = Text("THE FUNDAMENTAL MATHEMATICAL TEST",
                            font_size=22, color=COLOR_GOLD, weight=BOLD)
        test_eq = Text("c₁v₁ + c₂v₂ + ... + cₙvₙ = 0",
                       font_size=32, color=COLOR_TEXT, weight=BOLD)
        div_line = Line(LEFT * 4.5, RIGHT * 4.5, stroke_color=COLOR_GOLD,
                        stroke_width=1.2, stroke_opacity=0.5)

        branch1 = Text("ONLY Trivial Solution (all cᵢ = 0)   ⟹   LINEARLY INDEPENDENT",
                       font_size=19, color=COLOR_INDEPENDENT, weight=BOLD)
        branch2 = Text("Any Non-Zero Solution (some cᵢ ≠ 0)  ⟹  LINEARLY DEPENDENT",
                       font_size=19, color=COLOR_DEPENDENT, weight=BOLD)
        quote = Text(
            '"Every vector either contributes a new direction,\nor can be represented using the others."',
            font_size=20, color=COLOR_ACCENT, weight=BOLD, line_spacing=0.8
        )

        test_content = VGroup(test_heading, test_eq, div_line, branch1, branch2, quote)
        test_content.arrange(DOWN, buff=0.3)
        test_content.move_to(test_box)

        self.play(
            FadeIn(t_outer, scale=0.95), FadeIn(test_box, scale=0.97), FadeIn(t_top),
            run_time=0.7
        )
        self.play(Write(test_content), run_time=2.5)
        self.wait(7.5)

        self.play(
            FadeOut(t_outer), FadeOut(test_box), FadeOut(t_top),
            FadeOut(test_content), FadeOut(header_outer),
            FadeOut(header_box), FadeOut(header_top),
            FadeOut(header_text), FadeOut(badge),
            run_time=1.3
        )

        # ─────────────────────────────────────────────────────────
        # 4. Closing Credits Frame — Enhanced
        # ─────────────────────────────────────────────────────────
        c_outer = RoundedRectangle(corner_radius=0.40, width=11.95, height=5.95,
                                   stroke_color=COLOR_ACCENT, stroke_width=1.0,
                                   fill_opacity=0).set_stroke(opacity=0.5)
        close_box = create_glass_card(width=11.6, height=5.7,
                                      stroke_color=COLOR_ACCENT,
                                      fill_color="#060f1e", fill_opacity=0.97)
        c_top = Rectangle(width=11.6, height=0.18, fill_color=COLOR_ACCENT,
                          fill_opacity=1, stroke_width=0).align_to(close_box, UP)
        c_bot = Rectangle(width=11.6, height=0.18, fill_color=COLOR_ACCENT,
                          fill_opacity=1, stroke_width=0).align_to(close_box, DOWN)

        c_title  = Text("LINEAR ALGEBRA AND CALCULUS (M3)",
                        font_size=23, color=COLOR_ACCENT, weight=BOLD)
        c_sub    = Text("Internal Assessment  •  Project Option 1: Mathematical Animation Video",
                        font_size=17, color=COLOR_MUTED)

        # Gold divider
        c_div = Line(LEFT * 4.8, RIGHT * 4.8, stroke_color=COLOR_GOLD,
                     stroke_width=1.4, stroke_opacity=0.7)

        c_name   = Text(f"Student: Gaurangi Srivastava   |   Roll No: E25B070568",
                        font_size=21, color=COLOR_GOLD, weight=BOLD)
        c_topic  = Text("Topic: Linear Dependence & Linear Independence of Vectors",
                        font_size=19, color=COLOR_TEXT)
        c_tech   = Text(
            "Animation: Python Manim Community Edition  •  Resolution: 1920×1080  •  60 fps",
            font_size=15, color=COLOR_MUTED
        )
        c_audio  = Text(
            "Audio Policy: Pure Visual Communication — Zero Spoken Narration (By Specification)",
            font_size=14, color=COLOR_MUTED
        )
        c_ai     = Text(
            "AI Disclosure: AI tools utilized for script verification and animation code generation.",
            font_size=14, color=COLOR_MUTED
        )

        close_group = VGroup(c_title, c_sub, c_div, c_name, c_topic, c_tech, c_audio, c_ai)
        close_group.arrange(DOWN, buff=0.26)
        close_group.move_to(close_box)

        self.play(
            FadeIn(c_outer, scale=0.93), FadeIn(close_box, scale=0.96),
            FadeIn(c_top), FadeIn(c_bot),
            run_time=0.8
        )
        self.play(Write(close_group), run_time=2.2)
        self.wait(7.0)
        self.play(
            FadeOut(c_outer), FadeOut(close_box),
            FadeOut(c_top), FadeOut(c_bot),
            FadeOut(close_group),
            run_time=1.5
        )
