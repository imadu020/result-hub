#!/usr/bin/env python3
"""Result Hub — original study material generator.
Writes in-house solved notes as PDFs (original explanations and worked
examples, written for this site — no textbook text). Run:
  PYTHONPATH=/tmp/pylibs python3 tools/gen_study.py
Output: assets/study/*.pdf"""
import os, sys
sys.path.insert(0, "/tmp/pylibs")
from fpdf import FPDF

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "study")
ACCENT = (238, 255, 65)
INK = (16, 20, 24)


class Notes(FPDF):
    def __init__(self, title, subtitle):
        super().__init__()
        self.add_font("dejavu", "", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
        self.add_font("dejavu", "B", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
        self.title = title
        self.subtitle = subtitle
        self.set_auto_page_break(True, 22)
        self.add_page()
        self.set_fill_color(*INK)
        self.rect(0, 0, 210, 30, "F")
        self.set_y(8)
        self.set_font("dejavu", "B", 17)
        self.set_text_color(*ACCENT)
        self.cell(0, 8, "Result Hub — Free Study Material", new_x="LMARGIN", new_y="NEXT")
        self.set_font("dejavu", "", 10)
        self.set_text_color(255, 255, 255)
        self.cell(0, 6, "Original solved notes, written in-house. Free to download and share.", new_x="LMARGIN", new_y="NEXT")
        self.ln(8)
        self.set_text_color(*INK)
        self.set_font("dejavu", "B", 19)
        self.multi_cell(0, 9, title, new_x="LMARGIN", new_y="NEXT")
        self.set_font("dejavu", "", 11.5)
        self.set_text_color(70, 80, 90)
        self.multi_cell(0, 6, subtitle, new_x="LMARGIN", new_y="NEXT")
        self.ln(3)
        self.set_draw_color(*INK)
        self.set_line_width(0.7)
        self.line(self.l_margin, self.get_y(), 210 - self.r_margin, self.get_y())
        self.ln(4)

    def h2(self, text):
        self.ln(3)
        self.set_font("dejavu", "B", 13.5)
        self.set_text_color(*INK)
        self.cell(0, 7, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def p(self, text):
        self.set_font("dejavu", "", 11)
        self.set_text_color(25, 32, 40)
        self.multi_cell(0, 5.8, text, new_x="LMARGIN", new_y="NEXT")
        self.ln(1.2)

    def ex(self, label, text):
        self.set_fill_color(247, 248, 242)
        self.set_font("dejavu", "B", 11)
        self.set_text_color(*INK)
        x, y = self.get_x(), self.get_y()
        self.multi_cell(0, 5.8, f"{label}:  {text}", fill=True, new_x="LMARGIN", new_y="NEXT")
        self.ln(1.5)

    def footer(self):
        self.set_y(-16)
        self.set_font("dejavu", "", 8.5)
        self.set_text_color(120, 128, 136)
        self.cell(0, 8, f"Result Hub — result-hub.pages.dev/study-material/  ·  Page {self.page_no()}", align="C")


def save(pdf, name):
    path = os.path.join(OUT, name)
    pdf.output(path)
    print("wrote", name, os.path.getsize(path), "bytes")


# ---------------------------------------------------------------- 1. Class 9 Maths: Matrices
pdf = Notes("Class 9 Maths — Matrices & Determinants, Solved",
            "Unit 1 · For all BISE boards and FBISE · Addition, subtraction, multiplication, transpose and 2x2 determinants, with fully worked examples.")
pdf.h2("1. What a matrix is")
pdf.p("A matrix is a rectangular arrangement of numbers in rows and columns, written inside brackets. The order of a matrix is (number of rows) x (number of columns). A matrix with order 2 x 3 has 2 rows and 3 columns, so it holds 6 numbers, called its elements. The element aij sits in row i and column j — so a23 is the element in row 2, column 3.")
pdf.h2("2. Adding and subtracting matrices")
pdf.p("Two matrices can be added or subtracted only when they have the same order. You simply add or subtract the matching elements, position by position.")
pdf.ex("Example 1", "A = [3 5; 2 -1] and B = [1 -2; 4 6]. Then A + B = [3+1, 5+(-2); 2+4, -1+6] = [4 3; 6 5]. And A - B = [3-1, 5-(-2); 2-4, -1-6] = [2 7; -2 -7].")
pdf.ex("Example 2", "If A = [0 7; -3 2] and B = [5 -7; 3 9], then A + B = [5 0; 0 11]. Notice the zero entries — adding a matrix to a suitable partner can cancel elements, which is exactly how the additive inverse works: the additive inverse of A is -A, the matrix with every sign flipped.")
pdf.h2("3. Scalar multiplication")
pdf.p("Multiplying a matrix by a number (a scalar) means multiplying every element by that number.")
pdf.ex("Example 3", "If A = [2 -4; 6 0], then 3A = [6 -12; 18 0] and -1/2 A = [-1 2; -3 0].")
pdf.h2("4. Multiplying two matrices")
pdf.p("Matrix A (order m x n) can multiply matrix B (order n x p) only when the number of columns of A equals the number of rows of B. Each element of the answer is a row of A dotted with a column of B: multiply across, then add. Matrix multiplication is NOT commutative — in general AB is not equal to BA, and sometimes one of them cannot even be formed.")
pdf.ex("Example 4", "A = [1 2; 3 4] (2x2), B = [5 6; 7 8] (2x2). AB: top-left = 1x5 + 2x7 = 19; top-right = 1x6 + 2x8 = 22; bottom-left = 3x5 + 4x7 = 43; bottom-right = 3x6 + 4x8 = 50. So AB = [19 22; 43 50]. Check BA: top-left = 5x1 + 6x3 = 23, which is already different from 19 — proof that AB and BA differ.")
pdf.ex("Example 5", "A is 2x3 and B is 3x1. AB is possible (3 = 3) and the answer is 2x1. BA is impossible, because B has 1 column but A has 2 rows. Always check the inner numbers of the orders: they must match, and the outer numbers give the order of the answer.")
pdf.h2("5. Transpose")
pdf.p("The transpose of a matrix, written A^t, swaps its rows and columns: row 1 becomes column 1, and so on. A 2x3 matrix becomes 3x2.")
pdf.ex("Example 6", "A = [1 4 7; 2 5 8]. Then A^t = [1 2; 4 5; 7 8]. A matrix equal to its own transpose (A = A^t) is called symmetric; a matrix with A^t = -A is skew-symmetric.")
pdf.h2("6. Determinant of a 2x2 matrix")
pdf.p("For A = [a b; c d], the determinant is |A| = ad - bc: multiply the main diagonal, multiply the other diagonal, subtract. If |A| = 0 the matrix is singular and has no inverse; if |A| is not 0 it is non-singular.")
pdf.ex("Example 7", "A = [3 8; 4 6]: |A| = 3x6 - 8x4 = 18 - 32 = -14. Not zero, so A is non-singular.")
pdf.ex("Example 8", "B = [2 4; 1 2]: |B| = 2x2 - 4x1 = 0. B is singular — its second row is a multiple of the first, which is the most common way a 2x2 matrix becomes singular.")
pdf.h2("Practice (answers in brackets)")
pdf.p("1) A = [5 -1; 0 3], B = [2 1; -4 3]. Find A + B and A - B.  (A+B = [7 0; -4 6]; A-B = [3 -2; 4 0])")
pdf.p("2) A = [1 0; 2 -3]. Find 4A and |A|.  (4A = [4 0; 8 -12]; |A| = -3)")
pdf.p("3) A = [2 1; 0 5], B = [3 -2; 1 4]. Find AB.  (AB = [7 0; 5 20])")
pdf.p("Exam tip: in the paper, write the order check before every multiplication question — one line that saves the whole question when the product is impossible.")
save(pdf, "class-9-maths-matrices-solved-notes.pdf")

# ---------------------------------------------------------------- 2. Class 9 Maths: Real & Complex Numbers
pdf = Notes("Class 9 Maths — Real & Complex Numbers, Solved",
            "Unit 2 · For all BISE boards and FBISE · Rational and irrational numbers, radicals, and an introduction to complex numbers, with worked examples.")
pdf.h2("1. Rational and irrational numbers")
pdf.p("A rational number can be written as p/q where p and q are integers and q is not 0: 3/4, -7, 0.25 and 5 are all rational. An irrational number cannot be written that way — its decimal goes on forever without repeating, like sqrt(2) = 1.4142135... and pi = 3.14159265... Together, rational and irrational numbers make the real numbers, which fill the whole number line with no gaps.")
pdf.ex("Example 1", "Is 0.333... rational? Yes: the decimal repeats, and 0.333... = 1/3. Every terminating or repeating decimal is rational; every non-repeating, non-terminating decimal is irrational.")
pdf.ex("Example 2", "Between 1 and 2 there are infinitely many irrational numbers — for instance sqrt(2), sqrt(3), and 1.010010001... (a pattern that never repeats as a block). 'Irrational' does not mean rare; between any two rationals there are infinitely many irrationals.")
pdf.h2("2. Radicals and surds")
pdf.p("A radical is a root sign expression such as sqrt(5) or the cube root of 9. Rules that do most of the work: sqrt(a x b) = sqrt(a) x sqrt(b); sqrt(a/b) = sqrt(a)/sqrt(b); and (sqrt(a))^2 = a for a >= 0. To simplify a surd, pull out the largest perfect square factor.")
pdf.ex("Example 3", "Simplify sqrt(72). 72 = 36 x 2, so sqrt(72) = sqrt(36) x sqrt(2) = 6 sqrt(2).")
pdf.ex("Example 4", "Simplify sqrt(20) + sqrt(45). sqrt(20) = 2 sqrt(5) and sqrt(45) = 3 sqrt(5), so the sum is 5 sqrt(5). Surds can only be added when the part under the root matches — exactly like collecting like terms in algebra.")
pdf.h2("3. Rationalising the denominator")
pdf.p("Examiners want denominators free of roots. Multiply top and bottom by the root itself (for a single root) or by the conjugate (for a sum or difference of roots). The conjugate of a + sqrt(b) is a - sqrt(b).")
pdf.ex("Example 5", "1/sqrt(3) = (1 x sqrt(3)) / (sqrt(3) x sqrt(3)) = sqrt(3)/3.")
pdf.ex("Example 6", "2 / (3 - sqrt(5)): multiply top and bottom by (3 + sqrt(5)). Denominator: 9 - 5 = 4. Answer: 2(3 + sqrt(5))/4 = (3 + sqrt(5))/2.")
pdf.h2("4. Complex numbers")
pdf.p("The imaginary unit i is defined by i^2 = -1, so i = sqrt(-1). A complex number has the form z = a + bi, where a is the real part and b is the imaginary part. Powers of i repeat every four: i, -1, -i, 1, i, ... So i^23 = i^(20) x i^3 = 1 x (-i) = -i. The conjugate of a + bi is a - bi, and z x (conjugate of z) = a^2 + b^2, always a real number.")
pdf.ex("Example 7", "Add (3 + 2i) and (5 - 4i): real parts 3 + 5 = 8, imaginary parts 2 - 4 = -2. Sum = 8 - 2i.")
pdf.ex("Example 8", "Multiply (2 + 3i)(1 - i) = 2 - 2i + 3i - 3i^2 = 2 + i - 3(-1) = 5 + i. The key step is replacing i^2 with -1.")
pdf.ex("Example 9", "Divide (4 + 2i) / (1 + i): multiply top and bottom by the conjugate (1 - i). Top: (4 + 2i)(1 - i) = 4 - 4i + 2i - 2i^2 = 6 - 2i. Bottom: (1 + i)(1 - i) = 2. Answer: 3 - i.")
pdf.h2("Practice (answers in brackets)")
pdf.p("1) Simplify sqrt(50) - sqrt(18).  (5 sqrt(2) - 3 sqrt(2) = 2 sqrt(2))")
pdf.p("2) Rationalise 5/sqrt(7).  (5 sqrt(7)/7)")
pdf.p("3) Find i^37.  (i^36 = 1, so i^37 = i)")
pdf.p("4) Multiply (4 - i)(4 + i).  (16 + 1 = 17 — conjugates always give a real answer)")
save(pdf, "class-9-maths-real-complex-numbers-solved-notes.pdf")

# ---------------------------------------------------------------- 3. Class 10 Maths: Quadratic Equations
pdf = Notes("Class 10 Maths — Quadratic Equations, Solved",
            "Unit 1 · For all BISE boards and FBISE · Factorisation, completing the square and the quadratic formula, with fully worked examples.")
pdf.h2("1. The standard form")
pdf.p("A quadratic equation has the form ax^2 + bx + c = 0 with a not equal to 0. It has two roots (solutions), which may be real and different, real and equal, or not real. Three methods solve it: factorisation (fastest when it works), completing the square (always works), and the quadratic formula (always works, and tells you the nature of the roots before you finish).")
pdf.h2("2. Method one — factorisation")
pdf.p("Split the middle term into two parts whose sum is b and whose product is a x c, then factor by grouping.")
pdf.ex("Example 1", "Solve x^2 - 5x + 6 = 0. Need two numbers with sum -5 and product +6: -2 and -3. So (x - 2)(x - 3) = 0, giving x = 2 or x = 3. Check: 4 - 10 + 6 = 0 ✓ and 9 - 15 + 6 = 0 ✓.")
pdf.ex("Example 2", "Solve 2x^2 + 7x + 3 = 0. a x c = 6; split 7x into 6x + x: 2x^2 + 6x + x + 3 = 2x(x + 3) + 1(x + 3) = (2x + 1)(x + 3) = 0. So x = -1/2 or x = -3.")
pdf.h2("3. Method two — completing the square")
pdf.p("Move the constant to the right, add (half of b/a)^2... in practice: divide by a first, then add the square of half the x-coefficient to both sides so the left becomes a perfect square.")
pdf.ex("Example 3", "Solve x^2 + 6x + 2 = 0. x^2 + 6x = -2. Add (6/2)^2 = 9 to both sides: x^2 + 6x + 9 = 7, so (x + 3)^2 = 7. Take square roots: x + 3 = ± sqrt(7), so x = -3 + sqrt(7) or x = -3 - sqrt(7) (about -0.35 and -5.65).")
pdf.h2("4. Method three — the quadratic formula")
pdf.p("x = [ -b ± sqrt(b^2 - 4ac) ] / (2a). The part under the root, D = b^2 - 4ac, is the discriminant: D > 0 means two different real roots; D = 0 means two equal real roots; D < 0 means the roots are not real.")
pdf.ex("Example 4", "Solve 3x^2 - 2x - 8 = 0 by formula. a = 3, b = -2, c = -8. D = 4 - 4(3)(-8) = 4 + 96 = 100, sqrt(D) = 10. x = (2 ± 10)/6, so x = 12/6 = 2 or x = -8/6 = -4/3.")
pdf.ex("Example 5", "Nature of roots of x^2 - 4x + 4 = 0: D = 16 - 16 = 0, so the roots are real and equal. Indeed (x - 2)^2 = 0 gives x = 2, 2.")
pdf.ex("Example 6", "For what value of k does x^2 + kx + 9 = 0 have equal roots? Equal roots need D = 0: k^2 - 36 = 0, so k = 6 or k = -6. This 'find k' pattern appears in board papers almost every year.")
pdf.h2("5. Forming an equation from its roots")
pdf.p("If the roots are alpha and beta, the equation is x^2 - (alpha + beta)x + (alpha x beta) = 0. Sum and product can also be read straight from a given equation: alpha + beta = -b/a and alpha x beta = c/a.")
pdf.ex("Example 7", "Roots 4 and -5: sum = -1, product = -20. Equation: x^2 - (-1)x + (-20) = x^2 + x - 20 = 0.")
pdf.h2("Practice (answers in brackets)")
pdf.p("1) Solve x^2 - x - 12 = 0.  ((x - 4)(x + 3) = 0; x = 4 or -3)")
pdf.p("2) Solve 5x^2 - 3x - 2 = 0 by formula.  (D = 9 + 40 = 49; x = 1 or -2/5)")
pdf.p("3) State the nature of the roots of 2x^2 + 3x + 4 = 0.  (D = 9 - 32 = -23 < 0; roots are not real)")
pdf.p("Exam tip: when a question only asks for the nature of the roots, stop at the discriminant — solving fully wastes paper time.")
save(pdf, "class-10-maths-quadratic-equations-solved-notes.pdf")

# ---------------------------------------------------------------- 4. Class 9 Physics: Kinematics numericals
pdf = Notes("Class 9 Physics — Motion: Solved Numericals",
            "Unit 2 (Kinematics) · For all BISE boards and FBISE · The three equations of motion, used step by step on board-style numericals.")
pdf.h2("The three equations of motion")
pdf.p("For motion in a straight line with constant acceleration: (1) v = u + at. (2) S = ut + (1/2)at^2. (3) 2aS = v^2 - u^2. Here u = initial velocity, v = final velocity, a = acceleration, t = time, S = distance (displacement). Choose the equation that contains the three quantities you know and the one you want. Sign rule: take the starting direction as positive; anything opposite (like deceleration, or gravity on the way up) is negative. For a freely falling body use a = g = 10 m/s^2 (boards accept 9.8 or 10 — use the value your question states).")
pdf.ex("Numerical 1", "A car starts from rest and accelerates at 2 m/s^2 for 5 s. Find its final velocity and the distance covered. Given: u = 0, a = 2, t = 5. v = u + at = 0 + 2x5 = 10 m/s. S = ut + (1/2)at^2 = 0 + (1/2)(2)(25) = 25 m.")
pdf.ex("Numerical 2", "A train moving at 20 m/s brakes to a stop in 10 s. Find its retardation and stopping distance. v = 0, u = 20, t = 10. a = (v - u)/t = (0 - 20)/10 = -2 m/s^2, i.e. retardation of 2 m/s^2. S = ut + (1/2)at^2 = 20x10 + (1/2)(-2)(100) = 200 - 100 = 100 m.")
pdf.ex("Numerical 3", "A stone is dropped from a 45 m high building. How long does it take to reach the ground, and with what velocity? (g = 10 m/s^2.) u = 0, S = 45, a = 10. S = (1/2)gt^2 gives 45 = 5t^2, so t^2 = 9 and t = 3 s. v = u + gt = 0 + 10x3 = 30 m/s.")
pdf.ex("Numerical 4", "A ball is thrown straight up with velocity 30 m/s. Find the maximum height and the total time to return. (g = 10 m/s^2.) At the top v = 0 and a = -10. 2aS = v^2 - u^2 gives -20S = 0 - 900, so S = 45 m. Time up: t = (v - u)/a = (0 - 30)/(-10) = 3 s; total time = 2 x 3 = 6 s (up and down times are equal when it lands at the same level).")
pdf.ex("Numerical 5", "A cyclist covers the first half of a journey at 12 km/h and the second half at 8 km/h. Find the average speed. For equal distances, average speed = 2 x v1 x v2 / (v1 + v2) = 2x12x8 / 20 = 9.6 km/h. Note: it is NOT the simple average (10 km/h) — that shortcut only works for equal times, not equal distances.")
pdf.h2("Reading distance–time and speed–time graphs")
pdf.p("On a distance–time graph, the slope (steepness) is the speed: a straight sloping line means constant speed, a flat line means the body is at rest, and a curve that gets steeper means acceleration. On a speed–time graph, the slope is the acceleration, and the area under the graph is the distance travelled — a favourite short question in board papers.")
pdf.h2("Practice (answers in brackets)")
pdf.p("1) A body starts from rest and reaches 25 m/s in 5 s with uniform acceleration. Find a and S.  (a = 5 m/s^2; S = 62.5 m)")
pdf.p("2) A car at 15 m/s accelerates at 3 m/s^2 over a distance of 84 m. Find its final velocity.  (2aS = v^2 - u^2 → 504 = v^2 - 225 → v = 27 m/s)")
pdf.p("3) A stone thrown up returns to the hand after 4 s. With what velocity was it thrown? (g = 10)  (Time up = 2 s; u = gt = 20 m/s)")
pdf.p("Exam tip: write 'Given' and 'To find' lines before touching a formula — board marking schemes award a step mark for them.")
save(pdf, "class-9-physics-motion-solved-numericals.pdf")

# ---------------------------------------------------------------- 5. English: Tenses
pdf = Notes("English Grammar — The 12 Tenses, Solved",
            "For SSC and HSSC students of all boards · Every tense with its structure, signal words and solved exercises in board-paper style.")
pdf.h2("How the 12 tenses are built")
pdf.p("Every tense answers two questions: WHEN (present, past or future) and HOW the action sits in time (simple, continuous, perfect, or perfect continuous). Learn the helping-verb pattern of each row and you can build any sentence: Simple = base form / did / will + base. Continuous = be + verb-ing. Perfect = have/has/had + 3rd form. Perfect continuous = have/has/had + been + verb-ing.")
pdf.h2("Present tenses")
pdf.p("Present Simple (subject + 1st form; he/she/it adds s/es): habits and facts — 'The sun rises in the east.' Present Continuous (is/am/are + verb-ing): happening now — 'She is reading now.' Present Perfect (has/have + 3rd form): finished with a present result — 'I have lost my keys' (they are still lost). Present Perfect Continuous (has/have + been + verb-ing): started in the past, still going, usually with since/for — 'It has been raining since morning.' Use since with a point of time (since Monday, since 2020) and for with a period (for two hours).")
pdf.h2("Past tenses")
pdf.p("Past Simple (2nd form; questions and negatives use did + 1st form): finished actions with a past time — 'He visited Lahore last year.' Never use did with the 2nd form: 'Did you went?' is wrong; 'Did you go?' is right. Past Continuous (was/were + verb-ing): an action in progress at a past moment, often interrupted by a Past Simple action — 'We were playing when the rain started.' Past Perfect (had + 3rd form): the earlier of two past actions — 'The train had left before we reached the station.' Past Perfect Continuous (had + been + verb-ing): 'He had been waiting for an hour before the bus came.'")
pdf.h2("Future tenses")
pdf.p("Future Simple (will/shall + 1st form): 'I shall return tomorrow' — shall is traditional with I/we, will with all subjects in modern usage. Future Continuous (will be + verb-ing): 'At this time tomorrow, we shall be travelling.' Future Perfect (will have + 3rd form): completed by a future time — 'She will have finished by Friday.' Future Perfect Continuous (will have been + verb-ing): 'By June, he will have been teaching for ten years.'")
pdf.h2("Solved exercise — choose the correct form")
pdf.ex("Q1", "'He ___ (go) to school daily.' → goes. (Habit = Present Simple; he takes -s.)")
pdf.ex("Q2", "'She ___ (write) a letter since 9 o'clock.' → has been writing. (Since + still going = Present Perfect Continuous.)")
pdf.ex("Q3", "'The patient ___ (die) before the doctor arrived.' → had died. (Earlier of two past actions = Past Perfect.)")
pdf.ex("Q4", "'We ___ (watch) TV when the light went out.' → were watching. (Action in progress, interrupted.)")
pdf.ex("Q5", "'He ___ (not finish) his work yet.' → has not finished. (Yet in a present-perfect sentence.)")
pdf.ex("Q6", "'By next year, they ___ (build) the bridge.' → will have built. (Completed by a future time = Future Perfect.)")
pdf.h2("The five mistakes boards catch most")
pdf.p("1) 'Did you went' — did always takes the 1st form. 2) 'Since two hours' — periods take for. 3) 'He is senior than me' — senior/junior take to, not than. 4) 'One of my friend' — one of + plural noun (friends) + singular verb. 5) Using Present Perfect with a finished time word: 'I have seen him yesterday' is wrong — yesterday forces Past Simple: 'I saw him yesterday.'")
pdf.h2("Practice (answers in brackets)")
pdf.p("1) She ___ (teach) in this school for ten years.  (has been teaching)")
pdf.p("2) The match ___ (start) before we reached the ground.  (had started)")
pdf.p("3) He ___ (sleep) when I called him.  (was sleeping)")
pdf.p("4) I ___ (complete) my degree by 2028.  (shall/will have completed)")
save(pdf, "english-tenses-solved-notes.pdf")

print("done")
