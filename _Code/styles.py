"""
Design system and reusable components for 3Blue1Brown-style Manim animations.
Visual-Only Mathematical Animation — Enhanced UI Edition
Roll: E25B070568
"""

from manim import *

# ── Color Palette: Cosmic Dark with Neon Accents ──────────────────────────────
COLOR_BG       = "#050a14"          # Deeper black for extra contrast
COLOR_BG2      = "#0d1526"          # Slightly lighter panel BG
COLOR_GRID     = "#152136"          # Subtle blue-tinted grid
COLOR_AXES     = "#334f70"          # Cool steel axes
COLOR_TEXT     = "#f0f6ff"          # Crisp near-white
COLOR_MUTED    = "#7ea8cc"          # Muted info text
COLOR_ACCENT   = "#38d5ff"          # Electric cyan accent
COLOR_GOLD     = "#ffcc44"          # Vivid gold for highlights
COLOR_PURPLE   = "#a78bfa"          # Violet accent

# Vector Colors
COLOR_U          = "#38d5ff"        # Electric cyan  — u / v₁
COLOR_V          = "#ffcc44"        # Gold            — v / v₂
COLOR_W          = "#34eea0"        # Neon green      — resultant w
COLOR_V1         = "#38d5ff"
COLOR_V2         = "#ffcc44"
COLOR_V3         = "#f472b6"        # Pink
COLOR_DEPENDENT   = "#ff4d4d"       # Vivid red
COLOR_INDEPENDENT = "#34eea0"       # Neon green

STUDENT_NAME = "Gaurangi Srivastava"
ROLL_NO      = "E25B070568"

# ── Glass Card ────────────────────────────────────────────────────────────────
def create_glass_card(width=6.0, height=3.5,
                      stroke_color="#334155",
                      fill_color="#0a1628",
                      fill_opacity=0.90):
    """Sleek frosted-glass card with rounded corners and neon stroke."""
    return RoundedRectangle(
        corner_radius=0.25,
        width=width, height=height,
        stroke_color=stroke_color,
        stroke_width=2.2,
        fill_color=fill_color,
        fill_opacity=fill_opacity,
    )

# ── Neon Glow Card (double-border glow effect) ────────────────────────────────
def create_glow_card(width=6.0, height=3.5, glow_color="#38d5ff", fill_opacity=0.92):
    """Card with an outer glow ring for extra visual pop."""
    outer = RoundedRectangle(
        corner_radius=0.30, width=width + 0.14, height=height + 0.14,
        stroke_color=glow_color, stroke_width=1.0,
        fill_opacity=0.0,
    ).set_stroke(opacity=0.4)
    inner = RoundedRectangle(
        corner_radius=0.25, width=width, height=height,
        stroke_color=glow_color, stroke_width=2.4,
        fill_color="#0a1628", fill_opacity=fill_opacity,
    )
    return VGroup(outer, inner)

# ── Section Badge ─────────────────────────────────────────────────────────────
def create_scene_badge(label: str, color: str = "#38d5ff"):
    """Small pill badge for scene numbering, e.g. 'SCENE 01'."""
    bg = RoundedRectangle(corner_radius=0.18, width=2.6, height=0.52,
                           stroke_color=color, stroke_width=1.8,
                           fill_color="#0a1628", fill_opacity=0.95)
    txt = Text(label, font_size=16, color=color, weight=BOLD)
    txt.move_to(bg)
    return VGroup(bg, txt)

# ── Animated NumberPlane factory ──────────────────────────────────────────────
def create_axes(x_range=(-6,6,1), y_range=(-4,4,1)):
    return NumberPlane(
        x_range=[*x_range], y_range=[*y_range],
        background_line_style={
            "stroke_color": COLOR_GRID,
            "stroke_width": 1.2,
            "stroke_opacity": 0.55,
        },
        axis_config={
            "color": COLOR_AXES,
            "stroke_width": 2.2,
            "include_numbers": False,
        },
    )

# ── Vector helper ─────────────────────────────────────────────────────────────
def create_vector_2d(axes, coords, color, label_text=None,
                     label_direction=UR, stroke_width=5.5):
    start = axes.c2p(0, 0)
    end   = axes.c2p(coords[0], coords[1])
    vec   = Arrow(start=start, end=end, buff=0, color=color,
                  stroke_width=stroke_width,
                  max_tip_length_to_length_ratio=0.22,
                  max_stroke_width_to_length_ratio=5)
    if label_text:
        label = Text(label_text, font_size=24, color=color, weight=BOLD)
        label.next_to(vec.get_end(), label_direction, buff=0.15)
        return VGroup(vec, label), vec, label
    return vec

# ── Column-vector formatter ───────────────────────────────────────────────────
def format_col_vector(v1, v2, name=None, color=COLOR_TEXT, font_size=24):
    num1 = Text(str(v1), font_size=font_size, color=color, weight=BOLD)
    num2 = Text(str(v2), font_size=font_size, color=color, weight=BOLD)
    col  = VGroup(num1, num2).arrange(DOWN, buff=0.2)
    lb   = Text("[", font_size=font_size * 2.2, color=color)
    rb   = Text("]", font_size=font_size * 2.2, color=color)
    lb.next_to(col, LEFT, buff=0.1)
    rb.next_to(col, RIGHT, buff=0.1)
    grp  = VGroup(lb, col, rb)
    if name:
        lbl = Text(f"{name} =", font_size=font_size, color=color, weight=BOLD)
        lbl.next_to(grp, LEFT, buff=0.15)
        return VGroup(lbl, grp)
    return grp
