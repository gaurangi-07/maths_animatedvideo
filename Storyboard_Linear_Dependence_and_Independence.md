# Storyboard: Linear Dependence & Linear Independence of Vectors
**Course:** Linear Algebra and Calculus (M3) • Internal Assessment Project Option 1  
**Target Duration:** 4–5 Minutes (1920 × 1080 Full HD, 16:9 Landscape)  
**Animation Engine:** Python Manim Community Edition  
**Format:** Visual-Only Mathematical Animation (No Spoken Audio / Narration; 100% Visual Communication)  
**Student Name:** Gaurangi Srivastava  
**Topic:** Linear Dependence and Linear Independence  

---

## 1. Learning Objective
> *"By the end of this video, the viewer will be able to geometrically visualize and algebraically verify whether any set of vectors is linearly dependent or linearly independent, understand linear combinations and span, solve vector equations without skipping steps, and recognize the presence or absence of directional redundancy."*

---

## 2. Six-Scene Detailed Storyboard Breakdown

### Scene 1: Hook & Introduction (0:00 – 0:35)
- **Visual Action:**
  1. Opening Title Frame displays formal course details:
     - "LINEAR ALGEBRA & CALCULUS (M3)"
     - "CONCEPT: LINEAR DEPENDENCE & LINEAR INDEPENDENCE"
     - "Student: Gaurangi Srivastava | Target: 1080p 16:9 Landscape"
  2. Dark mathematical grid appears with glowing axes.
  3. Vectors emerge from the origin $(0,0)$ in multiple directions (cyan, amber, emerald).
  4. Vectors dynamically rotate and change lengths to represent arbitrary vector spaces.
  5. Centered pulsing question:
     $$\text{“Can one vector be created using other vectors?”}$$
  6. Title Card:
     $$\mathbf{LINEAR \; DEPENDENCE \; \& \; INDEPENDENCE}$$
     $$\textit{Understanding geometric relationships and directional redundancy}$$

### Scene 2: Linear Combinations & Geometric Span (0:35 – 1:20)
- **Visual Action:**
  1. Coordinate grid established with clear tick labels and axes.
  2. Two distinct non-collinear vectors introduced:
     $$\mathbf{u} = \begin{bmatrix} 1 \\ 2 \end{bmatrix} \quad (\text{Cyan}), \quad \mathbf{v} = \begin{bmatrix} 2 \\ 1 \end{bmatrix} \quad (\text{Amber})$$
  3. Visual demonstration of **Scalar Multiplication**:
     - $\mathbf{u}$ scales smoothly to $2\mathbf{u} = \begin{bmatrix} 2 \\ 4 \end{bmatrix}$.
  4. Visual demonstration of **Vector Addition (Head-to-Tail)**:
     - Vector $\mathbf{v}$ translates to the tip of $2\mathbf{u}$.
     - Resultant vector $\mathbf{w}$ emerges from origin to $(4, 5)$:
       $$\mathbf{w} = 2\mathbf{u} + \mathbf{v} = \begin{bmatrix} 4 \\ 5 \end{bmatrix}$$
  5. Progressive Mathematical Formula Box:
     $$\mathbf{w} = a\mathbf{u} + b\mathbf{v}$$
     - $a, b \in \mathbb{R}$: Scalar coefficients (scaling factors)
     - $\mathbf{u}, \mathbf{v}$: Original spanning vectors
     - $\mathbf{w}$: Resulting linear combination
  6. Key Insight: By varying $a$ and $b$, the linear combination can reach *any* point in the 2D plane ($\text{Span}\{\mathbf{u}, \mathbf{v}\} = \mathbb{R}^2$).

### Scene 3: Linear Dependence — The Concept of Redundancy (1:20 – 2:10)
- **Visual Action:**
  1. Fresh coordinate grid.
  2. Vector $\mathbf{v}_1 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}$ appears from origin (Cyan).
  3. Vector $\mathbf{v}_2 = \begin{bmatrix} 2 \\ 4 \end{bmatrix}$ appears from origin (Gold/Yellow).
  4. Visual alignment: Both vectors lie exactly on the same line $y = 2x$.
  5. Direct scalar relationship highlighted:
     $$\mathbf{v}_2 = 2\mathbf{v}_1$$
  6. Formal Mathematical Definition Card:
     > *"A set of vectors is **Linearly Dependent** if at least one vector can be expressed as a linear combination of the other vectors."*
  7. Fundamental Homogeneous Equation:
     $$c_1\mathbf{v}_1 + c_2\mathbf{v}_2 = \mathbf{0}$$
  8. Demonstration of the **Non-Trivial Solution**:
     $$2\mathbf{v}_1 - 1\mathbf{v}_2 = \mathbf{0} \quad \implies \quad c_1 = 2 \neq 0, \; c_2 = -1 \neq 0$$
  9. Core Geometric Takeaway:
     - $\mathbf{v}_2$ adds **NO new direction**.
     - It is **REDUNDANT**.
     - Span collapses to a 1D line instead of filling 2D space.
     - Status: **LINEARLY DEPENDENT**.

### Scene 4: Linear Independence — Unique Directions (2:10 – 3:00)
- **Visual Action:**
  1. Fresh coordinate grid.
  2. Standard basis vectors introduced:
     $$\mathbf{v}_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix} \quad (\text{along } x\text{-axis, Green}), \quad \mathbf{v}_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix} \quad (\text{along } y\text{-axis, Purple})$$
  3. Animation shows scaling $\mathbf{v}_1$ moves strictly along the horizontal axis, while scaling $\mathbf{v}_2$ moves strictly along the vertical axis.
  4. Neither vector can *ever* produce the other through scalar multiplication!
  5. Vector Equation:
     $$c_1\mathbf{v}_1 + c_2\mathbf{v}_2 = \mathbf{0}$$
     $$c_1 \begin{bmatrix} 1 \\ 0 \end{bmatrix} + c_2 \begin{bmatrix} 0 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies \begin{bmatrix} c_1 \\ c_2 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$
  6. Crucial Deduction:
     $$c_1 = 0 \quad \text{and} \quad c_2 = 0$$
  7. Only the **TRIVIAL SOLUTION** exists!
  8. Formal Definition Card:
     > *"A set of vectors is **Linearly Independent** if the ONLY solution to $c_1\mathbf{v}_1 + c_2\mathbf{v}_2 + \dots + c_n\mathbf{v}_n = \mathbf{0}$ is $c_1 = c_2 = \dots = c_n = 0$."*
  9. Geometric Takeaway: Every vector contributes a genuinely independent dimension.

### Scene 5: Mathematical Worked Example (3:00 – 4:05)
- **Visual Action (Split Screen: Graph on Left, Step-by-Step Algebra on Right):**
  1. Question Banner:
     $$\text{Determine if } \mathbf{v}_1 = \begin{bmatrix} 1 \\ 2 \end{bmatrix} \text{ and } \mathbf{v}_2 = \begin{bmatrix} 3 \\ 4 \end{bmatrix} \text{ are linearly dependent or independent.}$$
  2. Plot both vectors with distinct colors and coordinate callouts.
  3. **Step 1:** Form the linear combination equation:
     $$c_1\begin{bmatrix} 1 \\ 2 \end{bmatrix} + c_2\begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$
  4. **Step 2:** Form algebraic system:
     $$\begin{cases} c_1 + 3c_2 = 0 & \text{--- (1)} \\ 2c_1 + 4c_2 = 0 & \text{--- (2)} \end{cases}$$
  5. **Step 3:** Solve step-by-step (never skip intermediate math!):
     - From (1): $c_1 = -3c_2$
     - Substitute into (2):
       $$2(-3c_2) + 4c_2 = 0$$
       $$-6c_2 + 4c_2 = 0$$
       $$-2c_2 = 0 \implies c_2 = 0$$
     - Substitute back:
       $$c_1 = -3(0) \implies c_1 = 0$$
  6. **Step 4:** Determinant Verification (Cross-check):
     $$\det\begin{bmatrix} 1 & 3 \\ 2 & 4 \end{bmatrix} = (1)(4) - (3)(2) = 4 - 6 = -2 \neq 0$$
  7. Final Boxed Verdict:
     $$\mathbf{c_1 = 0, \; c_2 = 0} \quad \implies \quad \mathbf{LINEARLY \; INDEPENDENT}$$

### Scene 6: Comprehensive Comparison, Summary & Closing Credits (4:05 – 4:45)
- **Visual Action:**
  1. Animated Side-by-Side Comparison Matrix:
     | Feature | Linearly Dependent | Linearly Independent |
     | :--- | :--- | :--- |
     | **Geometric Meaning** | Collinear / In plane of others | Adds new direction |
     | **Information** | Contains redundancy | Zero redundancy |
     | **Equation** $\sum c_i\mathbf{v}_i = \mathbf{0}$ | **Non-trivial** solution exists ($c_i \neq 0$) | **Only trivial** solution ($c_i = 0 \ \forall i$) |
     | **Span Impact** | Collapsed subspace ($\dim < n$) | Full subspace ($\dim = n$) |
     | **Key Example** | $\begin{bmatrix} 1 \\ 2 \end{bmatrix}, \begin{bmatrix} 2 \\ 4 \end{bmatrix}$ | $\begin{bmatrix} 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ |
  2. Final Synthesis Quote:
     $$\text{“Every vector either contributes a new direction, or can be represented using the others.”}$$
  3. Closing Credits & Assessment Metadata Frame:
     - Linear Algebra and Calculus (M3) Internal Assessment
     - Student: Gaurangi Srivastava
     - Animation Toolkit: Python Manim Community Edition
     - Rendering Engine: FFmpeg 1080p60 MP4
     - AI Disclosure: AI tools utilized for script verification and programmatic animation generation.

---

## 3. Mathematical Verification Checklist
- [x] $\mathbf{u} = [1, 2]^T, \mathbf{v} = [2, 1]^T \implies 2\mathbf{u} + \mathbf{v} = [2(1)+2, 2(2)+1]^T = [4, 5]^T$ (Verified correct)
- [x] $\mathbf{v}_1 = [1, 2]^T, \mathbf{v}_2 = [2, 4]^T \implies \mathbf{v}_2 = 2\mathbf{v}_1 \implies 2\mathbf{v}_1 - \mathbf{v}_2 = \mathbf{0}$ (Non-trivial solution verified)
- [x] $\mathbf{v}_1 = [1, 0]^T, \mathbf{v}_2 = [0, 1]^T \implies c_1=0, c_2=0$ (Trivial solution only verified)
- [x] $\mathbf{v}_1 = [1, 2]^T, \mathbf{v}_2 = [3, 4]^T$: $\det = 4 - 6 = -2 \neq 0 \implies$ Unique trivial solution $c_1=c_2=0$ (Verified correct)
