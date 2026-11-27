#!/usr/bin/env python3
"""
Professional PDF Generator for M3 Internal Assessment Storyboard
Generates a multi-page vector PDF: Storyboard_Linear_Algebra_M3.pdf
"""

import cairo
import os

PAGE_WIDTH = 595.28   # A4 Width (points)
PAGE_HEIGHT = 841.89  # A4 Height (points)
MARGIN_X = 45
MARGIN_Y = 50

def draw_header_footer(ctx, page_num, total_pages=3):
    # Header bar
    ctx.set_source_rgb(0.08, 0.12, 0.22)
    ctx.rectangle(0, 0, PAGE_WIDTH, 40)
    ctx.fill()
    
    ctx.set_source_rgb(0.9, 0.95, 1.0)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(11)
    ctx.move_to(MARGIN_X, 25)
    ctx.show_text("LINEAR ALGEBRA & CALCULUS (M3)  •  INTERNAL ASSESSMENT OPTION 1")
    
    # Footer line
    ctx.set_source_rgb(0.8, 0.85, 0.9)
    ctx.set_line_width(0.8)
    ctx.move_to(MARGIN_X, PAGE_HEIGHT - 35)
    ctx.line_to(PAGE_WIDTH - MARGIN_X, PAGE_HEIGHT - 35)
    ctx.stroke()
    
    ctx.set_source_rgb(0.4, 0.45, 0.55)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(9)
    ctx.move_to(MARGIN_X, PAGE_HEIGHT - 20)
    ctx.show_text("Student: Gaurangi Srivastava | Linear Dependence & Independence Animation")
    
    page_str = f"Page {page_num} of {total_pages}"
    ctx.move_to(PAGE_WIDTH - MARGIN_X - 60, PAGE_HEIGHT - 20)
    ctx.show_text(page_str)

def draw_card(ctx, x, y, w, h, bg_rgb, border_rgb):
    ctx.set_source_rgb(*bg_rgb)
    ctx.rectangle(x, y, w, h)
    ctx.fill()
    ctx.set_source_rgb(*border_rgb)
    ctx.set_line_width(1.0)
    ctx.rectangle(x, y, w, h)
    ctx.stroke()

def generate_pdf():
    pdf_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Storyboard_Linear_Algebra_M3.pdf")
    surface = cairo.PDFSurface(pdf_path, PAGE_WIDTH, PAGE_HEIGHT)
    ctx = cairo.Context(surface)
    
    # ====================================================
    # PAGE 1: Course Info, Objective & Scenes 1-2
    # ====================================================
    draw_header_footer(ctx, 1, 3)
    
    # Document Title Block
    ctx.set_source_rgb(0.06, 0.1, 0.2)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(20)
    ctx.move_to(MARGIN_X, 75)
    ctx.show_text("Six-Scene Storyboard & Technical Plan")
    
    ctx.set_source_rgb(0.3, 0.4, 0.5)
    ctx.set_font_size(12)
    ctx.move_to(MARGIN_X, 95)
    ctx.show_text("Concept: Linear Dependence & Linear Independence of Vectors")
    
    # Metadata Box
    draw_card(ctx, MARGIN_X, 115, PAGE_WIDTH - 2*MARGIN_X, 68, (0.96, 0.98, 1.0), (0.7, 0.8, 0.95))
    ctx.set_source_rgb(0.1, 0.15, 0.3)
    ctx.set_font_size(10)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.move_to(MARGIN_X + 15, 133)
    ctx.show_text("Student Name: Gaurangi Srivastava")
    ctx.move_to(MARGIN_X + 270, 133)
    ctx.show_text("Submission Target: Public GitHub Repository")
    
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.move_to(MARGIN_X + 15, 150)
    ctx.show_text("Format: 1920x1080 (16:9 Landscape) MP4")
    ctx.move_to(MARGIN_X + 270, 150)
    ctx.show_text("Duration: 4m 40s (Target: 5 min recommended)")
    
    ctx.move_to(MARGIN_X + 15, 167)
    ctx.show_text("Audio: 100% Visual-Only (Zero Voice-Over/Audio by Spec)")
    ctx.move_to(MARGIN_X + 270, 167)
    ctx.show_text("Animation Toolkit: Python Manim Community Edition")
    
    # Learning Objective
    draw_card(ctx, MARGIN_X, 195, PAGE_WIDTH - 2*MARGIN_X, 48, (0.98, 0.99, 0.95), (0.85, 0.88, 0.7))
    ctx.set_source_rgb(0.3, 0.45, 0.1)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(10)
    ctx.move_to(MARGIN_X + 12, 212)
    ctx.show_text("Learning Objective:")
    ctx.set_source_rgb(0.2, 0.2, 0.2)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(9.5)
    ctx.move_to(MARGIN_X + 12, 228)
    ctx.show_text('"By the end of this video, the viewer will intuitively understand and algebraically test whether')
    ctx.move_to(MARGIN_X + 12, 240)
    ctx.show_text('any vector set is linearly dependent or independent, identifying directional redundancy."')
    
    # Scene 1
    y_s1 = 260
    draw_card(ctx, MARGIN_X, y_s1, PAGE_WIDTH - 2*MARGIN_X, 190, (1.0, 1.0, 1.0), (0.8, 0.85, 0.9))
    ctx.set_source_rgb(0.08, 0.35, 0.7)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(12)
    ctx.move_to(MARGIN_X + 12, y_s1 + 22)
    ctx.show_text("Scene 1: Introduction, Hook & Coordinate Space (0:00 - 0:38)")
    
    ctx.set_source_rgb(0.2, 0.25, 0.3)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(9.5)
    lines_s1 = [
        ("Purpose:", "Spark curiosity, present course metadata, and establish visual coordinate space."),
        ("Visuals:", "1. Formal opening frame with course title, student name, roll number, and specs."),
        ("", "2. Animated NumberPlane emerges on dark mathematical canvas (#0b0f19)."),
        ("", "3. Vectors in cyan, amber, emerald, and pink emerge dynamically from origin (0,0)."),
        ("", "4. Vectors rotate and transform smoothly, showing arbitrary vector space configurations."),
        ("Guiding Q:", '“Can one vector be created using other vectors?” (with glowing callout box).'),
        ("Title Card:", "LINEAR DEPENDENCE & INDEPENDENCE: Understanding Vector Relationships.")
    ]
    cur_y = y_s1 + 42
    for prefix, body in lines_s1:
        if prefix:
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            ctx.move_to(MARGIN_X + 12, cur_y)
            ctx.show_text(prefix)
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            ctx.move_to(MARGIN_X + 80, cur_y)
            ctx.show_text(body)
        else:
            ctx.move_to(MARGIN_X + 80, cur_y)
            ctx.show_text(body)
        cur_y += 18
        
    # Scene 2
    y_s2 = 465
    draw_card(ctx, MARGIN_X, y_s2, PAGE_WIDTH - 2*MARGIN_X, 230, (1.0, 1.0, 1.0), (0.8, 0.85, 0.9))
    ctx.set_source_rgb(0.08, 0.35, 0.7)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(12)
    ctx.move_to(MARGIN_X + 12, y_s2 + 22)
    ctx.show_text("Scene 2: Linear Combinations & Geometric Span (0:38 - 1:30)")
    
    lines_s2 = [
        ("Purpose:", "Build geometric and algebraic intuition for scaling and adding vectors."),
        ("Vectors:", "Vector u = [1, 2]ᵀ (Cyan) and Vector v = [2, 1]ᵀ (Amber) plotted on coordinate plane."),
        ("Step 1:", "Scalar Multiplication: Animate vector u stretching smoothly to 2u = [2, 4]ᵀ."),
        ("Step 2:", "Head-to-Tail Addition: Vector v shifts to the tip of 2u; resultant vector w = 2u + v emerges:"),
        ("", "w = [2 + 2, 4 + 1]ᵀ = [4, 5]ᵀ (Emerald)."),
        ("Span Demo:", "Varying scalar coefficients (a, b) generates a field of points covering the 2D plane."),
        ("Formula:", "w = a·u + b·v (where a, b are scalars; u, v are inputs; w is the resultant)."),
        ("Key Takeaway:", "Linear combinations allow two independent vectors to reach ANY coordinate in ℝ².")
    ]
    cur_y = y_s2 + 42
    for prefix, body in lines_s2:
        if prefix:
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            ctx.move_to(MARGIN_X + 12, cur_y)
            ctx.show_text(prefix)
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            ctx.move_to(MARGIN_X + 80, cur_y)
            ctx.show_text(body)
        else:
            ctx.move_to(MARGIN_X + 80, cur_y)
            ctx.show_text(body)
        cur_y += 20
        
    ctx.show_page()
    
    # ====================================================
    # PAGE 2: Scenes 3 & 4 (Dependence vs Independence)
    # ====================================================
    draw_header_footer(ctx, 2, 3)
    
    # Scene 3
    y_s3 = 60
    draw_card(ctx, MARGIN_X, y_s3, PAGE_WIDTH - 2*MARGIN_X, 320, (1.0, 1.0, 1.0), (0.9, 0.7, 0.7))
    ctx.set_source_rgb(0.8, 0.15, 0.15)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(12)
    ctx.move_to(MARGIN_X + 12, y_s3 + 22)
    ctx.show_text("Scene 3: Linear Dependence — Redundancy & Non-Trivial Solutions (1:30 - 2:25)")
    
    lines_s3 = [
        ("Purpose:", "Illustrate why collinear vectors are redundant and introduce non-trivial solutions."),
        ("Vectors:", "v₁ = [1, 2]ᵀ (Cyan) and v₂ = [2, 4]ᵀ (Gold) plotted from the origin."),
        ("Collinearity:", "Both vectors lie exactly on the line y = 2x. Highlighted with dashed red span line."),
        ("Observation:", "v₂ = 2·v₁ — Vector v₂ is purely a scalar multiple of v₁."),
        ("Test Eq:", "Homogeneous Equation: c₁v₁ + c₂v₂ = 0"),
        ("Non-Trivial:", "Rearranging gives: 2v₁ - 1v₂ = 0  ==>  c₁ = 2 ≠ 0, c₂ = -1 ≠ 0."),
        ("", "A NON-ZERO (non-trivial) solution exists!"),
        ("Limitation:", "Visual demonstration showing off-line point (3, 1) is UNREACHABLE by any combo."),
        ("Span Defect:", "Span{v₁, v₂} collapses into a 1-dimensional line instead of 2D space ℝ²."),
        ("Formal Def:", '"A set of vectors is linearly dependent if at least one vector can be expressed'),
        ("", ' as a linear combination of the other vectors."'),
        ("Takeaway:", "Vector v₂ adds ZERO new directions. It is mathematically redundant.")
    ]
    cur_y = y_s3 + 44
    for prefix, body in lines_s3:
        if prefix:
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            ctx.move_to(MARGIN_X + 12, cur_y)
            ctx.show_text(prefix)
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            ctx.move_to(MARGIN_X + 85, cur_y)
            ctx.show_text(body)
        else:
            ctx.move_to(MARGIN_X + 85, cur_y)
            ctx.show_text(body)
        cur_y += 21
        
    # Scene 4
    y_s4 = 405
    draw_card(ctx, MARGIN_X, y_s4, PAGE_WIDTH - 2*MARGIN_X, 320, (1.0, 1.0, 1.0), (0.7, 0.9, 0.8))
    ctx.set_source_rgb(0.05, 0.55, 0.3)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(12)
    ctx.move_to(MARGIN_X + 12, y_s4 + 22)
    ctx.show_text("Scene 4: Linear Independence — Unique Directions & Trivial Solutions (2:25 - 3:20)")
    
    lines_s4 = [
        ("Purpose:", "Demonstrate orthogonal basis vectors and prove why only trivial solution exists."),
        ("Vectors:", "Standard basis vectors: v₁ = [1, 0]ᵀ (x-axis, Green) and v₂ = [0, 1]ᵀ (y-axis, Purple)."),
        ("Cross-Gen:", "Scaling v₁ = [c, 0]ᵀ can NEVER produce v₂ = [0, 1]ᵀ (vertical component is always 0!)."),
        ("Test Eq:", "Homogeneous Equation: c₁v₁ + c₂v₂ = 0"),
        ("Algebra:", "c₁[1, 0]ᵀ + c₂[0, 1]ᵀ = [0, 0]ᵀ  ==>  [c₁, c₂]ᵀ = [0, 0]ᵀ."),
        ("Deduction:", "This strictly forces: c₁ = 0 and c₂ = 0."),
        ("", "ONLY the TRIVIAL SOLUTION exists!"),
        ("Full Span:", "Any point (x, y) in ℝ² is uniquely reachable via x·v₁ + y·v₂ (demonstrated with (3, 2))."),
        ("Formal Def:", '"A set of vectors is linearly independent if no vector can be expressed as a linear'),
        ("", ' combination of the remaining vectors (i.e. c₁v₁ + ... + cₙvₙ = 0 forces all cᵢ = 0)."'),
        ("Takeaway:", "Every vector contributes a brand new, indispensable dimension with zero redundancy.")
    ]
    cur_y = y_s4 + 44
    for prefix, body in lines_s4:
        if prefix:
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            ctx.move_to(MARGIN_X + 12, cur_y)
            ctx.show_text(prefix)
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            ctx.move_to(MARGIN_X + 85, cur_y)
            ctx.show_text(body)
        else:
            ctx.move_to(MARGIN_X + 85, cur_y)
            ctx.show_text(body)
        cur_y += 21
        
    ctx.show_page()
    
    # ====================================================
    # PAGE 3: Scene 5 (Worked Example) & Scene 6 (Summary & Credits)
    # ====================================================
    draw_header_footer(ctx, 3, 3)
    
    # Scene 5
    y_s5 = 60
    draw_card(ctx, MARGIN_X, y_s5, PAGE_WIDTH - 2*MARGIN_X, 360, (1.0, 1.0, 1.0), (0.85, 0.8, 0.95))
    ctx.set_source_rgb(0.4, 0.15, 0.6)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(12)
    ctx.move_to(MARGIN_X + 12, y_s5 + 22)
    ctx.show_text("Scene 5: Mathematical Worked Example with Step-by-Step Rigor (3:20 - 4:20)")
    
    lines_s5 = [
        ("Problem:", "Determine if the set { v₁ = [1, 2]ᵀ,  v₂ = [3, 4]ᵀ } is linearly dependent or independent."),
        ("Visual Layout:", "Left side: Coordinate plane showing both vectors and their independent directions."),
        ("", "Right side: Progressive algebraic derivation with NO skipped intermediate steps."),
        ("Step 1:", "Vector Equation:  c₁·[1, 2]ᵀ + c₂·[3, 4]ᵀ = [0, 0]ᵀ"),
        ("Step 2:", "System of Scalar Equations:"),
        ("", "(1)   c₁ + 3c₂ = 0"),
        ("", "(2)   2c₁ + 4c₂ = 0"),
        ("Step 3:", "Systematic Solution by Substitution:"),
        ("", "• From equation (1):  c₁ = -3c₂"),
        ("", "• Substitute into (2):  2(-3c₂) + 4c₂ = 0"),
        ("", "• Simplify:  -6c₂ + 4c₂ = 0  ==>  -2c₂ = 0  ==>  c₂ = 0"),
        ("", "• Substitute back:  c₁ = -3(0)  ==>  c₁ = 0"),
        ("Step 4 (Geom):", "Determinant & Parallelogram Area Verification:"),
        ("", "det [ 1  3 ; 2  4 ] = (1)(4) - (3)(2) = 4 - 6 = -2 ≠ 0."),
        ("", "Parallelogram Area = |det(A)| = 2 > 0  (Non-zero area in 2D space!)."),
        ("Conclusion:", "c₁ = 0 and c₂ = 0 ==> ONLY TRIVIAL SOLUTION ==> LINEARLY INDEPENDENT.")
    ]
    cur_y = y_s5 + 42
    for prefix, body in lines_s5:
        if prefix:
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            ctx.move_to(MARGIN_X + 12, cur_y)
            ctx.show_text(prefix)
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            ctx.move_to(MARGIN_X + 85, cur_y)
            ctx.show_text(body)
        else:
            ctx.move_to(MARGIN_X + 85, cur_y)
            ctx.show_text(body)
        cur_y += 18.5
        
    # Scene 6
    y_s6 = 445
    draw_card(ctx, MARGIN_X, y_s6, PAGE_WIDTH - 2*MARGIN_X, 280, (1.0, 1.0, 1.0), (0.8, 0.85, 0.9))
    ctx.set_source_rgb(0.08, 0.35, 0.7)
    ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(12)
    ctx.move_to(MARGIN_X + 12, y_s6 + 22)
    ctx.show_text("Scene 6: Final Comparison, Synthesis & Closing Credits (4:20 - 4:45)")
    
    lines_s6 = [
        ("Split-Screen:", "Side-by-side comparison matrix highlighting differences in redundancy, solution sets,"),
        ("", "spanning dimension, and canonical examples: [1, 2]ᵀ & [2, 4]ᵀ vs [1, 0]ᵀ & [0, 1]ᵀ."),
        ("Master Test:", "The Universal Homogeneous Vector Test:  c₁v₁ + c₂v₂ + ... + cₙvₙ = 0"),
        ("", "• ONLY Trivial Solution (all cᵢ = 0)  ==>  LINEARLY INDEPENDENT"),
        ("", "• Non-Zero Solution (any cᵢ ≠ 0)       ==>  LINEARLY DEPENDENT"),
        ("Synthesis:", '"Every vector either contributes a new direction, or can be represented using the others."'),
        ("Closing Credits:", "Course: Linear Algebra & Calculus (M3) • Internal Assessment Option 1"),
        ("", "Student: Gaurangi Srivastava | Roll No: E25B070568"),
        ("", "Audio Policy: Visual-Only Educational Animation (Zero spoken narration by specification)."),
        ("", "Animation Code: Python Manim Community Edition • 1080p60 MP4."),
        ("", "AI Disclosure: AI tools used for script verification & programmatic animation code.")
    ]
    cur_y = y_s6 + 42
    for prefix, body in lines_s6:
        if prefix:
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            ctx.move_to(MARGIN_X + 12, cur_y)
            ctx.show_text(prefix)
            ctx.select_font_face("Helvetica", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
            ctx.move_to(MARGIN_X + 90, cur_y)
            ctx.show_text(body)
        else:
            ctx.move_to(MARGIN_X + 90, cur_y)
            ctx.show_text(body)
        cur_y += 19
        
    surface.finish()
    print(f"✓ Successfully generated Storyboard PDF: {pdf_path}")

if __name__ == "__main__":
    generate_pdf()
