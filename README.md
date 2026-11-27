# Linear Dependence and Linear Independence of Vectors
## M3 Internal Assessment • Project Option 1: Mathematical Animation Video

[![Subject](https://img.shields.io/badge/Subject-Linear%20Algebra%20%26%20Calculus%20(M3)-blue.svg)]()
[![Assessment](https://img.shields.io/badge/Assessment-Internal%20Assessment-green.svg)]()
[![Resolution](https://img.shields.io/badge/Resolution-1080p%20(1920x1080)%2060fps-purple.svg)]()
[![Duration](https://img.shields.io/badge/Duration-3m%2052s-orange.svg)]()
[![Format](https://img.shields.io/badge/Format-Visual--Only%20MP4-red.svg)]()

> **Student Name:** Gaurangi Srivastava  
> **Roll No:** `E25B070568`  
> **Repository:** [`gaurangi-07/maths_animatedvideo`](https://github.com/gaurangi-07/maths_animatedvideo)  
> **Topic:** Linear Algebra — *Linear Dependence and Linear Independence of Vectors*  

---

## 📽️ Project Overview & Specification

This project is a **3Blue1Brown-inspired 2D mathematical animation video** built with **Python Manim Community Edition**, explaining **Linear Combinations**, **Linear Dependence**, and **Linear Independence** of vectors in $\mathbb{R}^2$.

### Key Specifications
- **100% Visual-Only Video:** Zero voice-over, zero spoken narration, zero background music, and zero audio streams (verified via `ffprobe`). Every concept, geometric intuition, algebraic derivation, and definition is taught through animated vectors, coordinate planes, progressive equation reveals, and high-contrast visual cards.
- **Duration:** `3m 51.9s` (`231.90 seconds`) across 6 modular scenes.
- **Resolution & Frame Rate:** Full HD **1920 × 1080** (16:9 landscape), **60 fps**, H.264 MP4 (`_Video.mp4`).
- **Enhanced Neon Cosmic UI:** Deep cosmic dark background (`#050a14`) with dot-grid texture, double-border neon glow cards, colored top accent bars, pill-shaped scene badges (`SCENE 01`–`SCENE 06`), and origin/vector-tip glow dots.
- **Assessment Framing:** Includes formal opening metadata and closing credits frames with student details (`Gaurangi Srivastava | Roll No: E25B070568`).

---

## 📂 Repository Structure

```
├── _Video.mp4                                        # Final 1080p60 Full HD MP4 Video (3m 51.9s, visual-only)
├── README.md                                         # Project documentation, math proofs & Viva prep
├── Narration_Script_Linear_Independence.md           # Optional timestamp-synced narration script
├── Storyboard_Linear_Algebra_M3.pdf                  # Official 6-Scene Storyboard Document (PDF)
├── Storyboard_Linear_Dependence_and_Independence.md  # Markdown source of the Storyboard
├── generate_storyboard_pdf.py                        # PyCairo vector PDF generator script
├── screenshots/                                      # Extracted 1080p verification frames
└── _Code/                                            # Modular Manim Source Code
    ├── styles.py                                     # Design system, neon palette, glow cards & badges
    ├── scene1_intro.py                               # Scene 1: Opening Metadata, Hook & Title
    ├── scene2_linear_combinations.py                 # Scene 2: Scaling, Head-to-Tail Addition & Span
    ├── scene3_linear_dependence.py                   # Scene 3: Collinearity, Redundancy & Non-Trivial Soln
    ├── scene4_linear_independence.py                 # Scene 4: Orthogonal Basis & Trivial Solution
    ├── scene5_worked_example.py                      # Scene 5: Step-by-Step Derivation & Determinant
    ├── scene6_summary_credits.py                     # Scene 6: Split Comparison, Master Test & Credits
    ├── full_video.py                                 # Unified single-class Manim script
    ├── render_and_combine.py                         # Automated 1080p60 render & lossless FFmpeg concat
    └── render_all.sh                                 # One-click build script
```

---

## 🎬 Scene-by-Scene Breakdown

| Scene | Timecode | Duration | Focus & Visual / Mathematical Elements |
| :--- | :--- | :--- | :--- |
| **Scene 01** | `0:00.0 – 0:36.6` | `36.6s` | **Introduction & Hook:** Opening assessment card (`E25B070568`), animated coordinate plane, 4 vectors emerging and morphing from $(0,0)$, motivating question *"Can one vector be created using other vectors?"*, and gold-accented Title Banner. |
| **Scene 02** | `0:36.6 – 1:15.8` | `39.2s` | **Linear Combinations:** Vectors $\mathbf{u} = [1, 2]^T$ (cyan) and $\mathbf{v} = [2, 1]^T$ (gold). Scalar scaling $2\mathbf{u} = [2, 4]^T$, animated head-to-tail addition $\mathbf{w} = 2\mathbf{u} + \mathbf{v} = [4, 5]^T$, sample span points, and general form $\mathbf{w} = a\mathbf{u} + b\mathbf{v}$. |
| **Scene 03** | `1:15.8 – 1:53.9` | `38.1s` | **Linear Dependence:** $\mathbf{v}_1 = [1, 2]^T$ and $\mathbf{v}_2 = [2, 4]^T$ along dashed collinear line $y = 2x$. Highlights $\mathbf{v}_2 = 2\mathbf{v}_1$, non-trivial solution $2\mathbf{v}_1 - \mathbf{v}_2 = \mathbf{0}$ ($c_1=2, c_2=-1$), unreachable point $(3,1)$, and formal definition. |
| **Scene 04** | `1:53.9 – 2:32.6` | `38.7s` | **Linear Independence:** Standard basis $\mathbf{v}_1 = [1, 0]^T$ and $\mathbf{v}_2 = [0, 1]^T$. Cross-generation test showing scaling $\mathbf{v}_1$ cannot leave the $x$-axis, homogeneous test yielding only $c_1 = c_2 = 0$, unique reachability of $(3,2)$, and formal definition. |
| **Scene 05** | `2:32.6 – 3:15.1` | `42.5s` | **Worked Example:** Tests $\mathbf{v}_1 = [1, 2]^T$ and $\mathbf{v}_2 = [3, 4]^T$ without skipping steps: (1) vector equation, (2) scalar system, (3) substitution ($c_1=-3c_2 \Rightarrow -2c_2=0 \Rightarrow c_1=c_2=0$), (4) determinant $\det = -2 \neq 0$ with shaded parallelogram ($\text{Area} = 2$). |
| **Scene 06** | `3:15.1 – 3:51.9` | `36.8s` | **Summary & Credits:** Side-by-side comparison (Dependence vs. Independence), Fundamental Mathematical Test ($c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n = \mathbf{0}$), closing takeaway quote, and official credits frame. |

---

## 🧮 Mathematical Verification

1. **Linear Combination (Scene 02):**
   $$2\mathbf{u} + \mathbf{v} = 2\begin{bmatrix} 1 \\ 2 \end{bmatrix} + \begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 4 \\ 5 \end{bmatrix}$$

2. **Linear Dependence (Scene 03):**
   $$c_1\begin{bmatrix} 1 \\ 2 \end{bmatrix} + c_2\begin{bmatrix} 2 \\ 4 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies 2\mathbf{v}_1 - 1\mathbf{v}_2 = \mathbf{0} \quad (c_1 = 2 \neq 0,\; c_2 = -1 \neq 0)$$

3. **Worked Example (Scene 05):**
   $$c_1\begin{bmatrix} 1 \\ 2 \end{bmatrix} + c_2\begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies \begin{cases} c_1 + 3c_2 = 0 \\ 2c_1 + 4c_2 = 0 \end{cases} \implies c_1 = 0,\; c_2 = 0$$
   $$\det\begin{bmatrix} 1 & 3 \\ 2 & 4 \end{bmatrix} = (1)(4) - (3)(2) = -2 \neq 0 \quad (\text{Parallelogram Area} = 2 > 0)$$

---

## 🎨 Visual Design & Color Semantics

- **Background & Cards:** Deep cosmic dark (`#050a14`) with dot-grid texture and double-border neon glass cards (`styles.py`).
- **Electric Cyan (`#38d5ff`):** Vector $\mathbf{u}$, $\mathbf{v}_1$, and primary accents.
- **Vivid Gold (`#ffcc44`):** Vector $\mathbf{v}$, $\mathbf{v}_2$, and key highlights.
- **Neon Green (`#34eea0`):** Resultant vector $\mathbf{w}$ and Linear Independence indicators.
- **Vivid Red (`#ff4d4d`):** Collinear span line, unreachable points, and Linear Dependence indicators.
- **Violet (`#a78bfa`):** Orthogonal $y$-axis vector and determinant parallelogram area.

---

## 🛠️ How to Run & Re-render Locally

### Prerequisites
- Python 3.10+
- [Manim Community Edition](https://www.manim.community/) (`brew install manim` or `pip install manim`)
- [FFmpeg](https://ffmpeg.org/) (`brew install ffmpeg`)

### Build Full 1080p60 Video
```bash
./_Code/render_all.sh
```
Or directly with Python:
```bash
python3 _Code/render_and_combine.py
```

### Preview an Individual Scene
```bash
# Low-resolution fast preview (480p15):
manim -ql _Code/scene1_intro.py Scene1Intro

# Full HD render (1080p60):
manim -qh _Code/scene5_worked_example.py Scene5WorkedExample
```

---

## 🎤 Viva / Q&A Quick Reference

- **Geometrically, what is linear dependence?** In 2D, two vectors are linearly dependent if they are collinear (lie on the same line through the origin), collapsing their span to 1D. In 3D, three vectors are dependent if they are coplanar ($\det = 0$, volume $= 0$).
- **Why does $c_1\mathbf{v}_1 + \dots + c_k\mathbf{v}_k = \mathbf{0}$ with some $c_j \neq 0$ imply redundancy?** Because you can divide by $c_j$ and isolate $\mathbf{v}_j = -\sum_{i \neq j} \frac{c_i}{c_j}\mathbf{v}_i$ as a linear combination of the rest.
- **Max independent vectors in $\mathbb{R}^n$?** At most $n$ vectors; any $m > n$ vectors in $\mathbb{R}^n$ guarantee free variables in $A\mathbf{c} = \mathbf{0}$ and therefore non-trivial solutions.

---

## 📄 Academic Integrity & AI Disclosure
- **Course:** Linear Algebra and Calculus (M3)
- **Student:** Gaurangi Srivastava (`E25B070568`)
- **AI Disclosure:** AI tools were utilized as an educational design and coding assistant for mathematical verification, Unicode formatting, and Python Manim script architecture. All calculations, storyboard logic, and geometric interpretations were independently validated.
