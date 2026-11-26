from manim import *
import numpy as np

config.background_color = "#101820"


class clip1(Scene):

    def transition(self, new_scene, duration=1):

        if self.mobjects:
            self.play(
                *[FadeOut(mob) for mob in self.mobjects],
                run_time=0.8
            )

        self.play(
            FadeIn(new_scene),
            run_time=duration
        )

    def heading(self, text):
        return Text(
            text,
                   font="Palatino Linotype",
            font_size=38,
            color=YELLOW,
            weight=BOLD
        ).to_edge(UP, buff=0.55)

    

    def construct(self):

        self.wait(8)

        intro = Text(
            "Do you notice the patterns in these?",
            font="Palatino Linotype",
            font_size=48,
            color=WHITE
        )

        intro.to_edge(DOWN, buff=0.5)

        self.play(
            Write(intro),
            run_time=2
        )

        self.wait(4)


from manim import *
import numpy as np

config.background_color = "#101820"



from manim import *
import numpy as np

config.background_color = "#101820"



from manim import *
import numpy as np

config.background_color = "#101820"


from manim import *
import numpy as np

config.background_color = "#101820"

FONT = "Palatino Linotype"
GOLDEN_ANGLE = np.pi * (3 - np.sqrt(5))  # 137.5 degrees in radians


# ======================================================================
# Helpers for the extra animations (white + yellow only)
# ======================================================================
def pt_on_circle(center, radius, deg):
    a = deg * DEGREES
    return center + radius * np.array([np.cos(a), np.sin(a), 0])


def make_pin_cluster(center):
    """Hexagonal cells; PIN arrows point towards the central cell."""
    r = 0.36
    d = np.sqrt(3) * r * 1.05

    hub = RegularPolygon(n=6, radius=r, color=WHITE, stroke_width=2)
    hub.set_fill(WHITE, 0.04).move_to(center)

    cells, arrows, dots, targets = VGroup(), VGroup(), VGroup(), []
    for k in range(6):
        ang = (30 + 60 * k) * DEGREES
        u = np.array([np.cos(ang), np.sin(ang), 0])

        cell = RegularPolygon(n=6, radius=r, color=WHITE, stroke_width=2)
        cell.set_fill(WHITE, 0.04).move_to(center + d * u)
        cells.add(cell)

        arrows.add(
            Arrow(
                center + d * 0.80 * u,
                center + d * 0.38 * u,
                buff=0,
                color=YELLOW,
                stroke_width=3,
                tip_length=0.09,
                max_tip_length_to_length_ratio=0.5,
                max_stroke_width_to_length_ratio=20,
            )
        )
        dots.add(Dot(center + d * u + 0.10 * u, radius=0.05, color=YELLOW))
        targets.append(center + 0.17 * u)

    return hub, cells, arrows, dots, targets


def make_apex(c, R=0.95):
    """Shoot apex: existing primordia, inhibition zones, largest gap."""
    pt = lambda deg: pt_on_circle(c, R, deg)

    rim = DashedVMobject(
        Circle(radius=R, color=WHITE, stroke_width=2).move_to(c),
        num_dashes=40,
    )
    rim.set_opacity(0.7)
    core = Dot(c, radius=0.06, color=WHITE)

    angles = [80, 200, 305]
    dots = VGroup(*[Dot(pt(a), radius=0.13, color=WHITE) for a in angles])
    rings = VGroup(*[
        Circle(radius=0.42).move_to(pt(a))
        .set_fill(WHITE, 0.07).set_stroke(WHITE, 1.5, opacity=0.5)
        for a in angles
    ])

    # largest gap: 305 deg -> 440 deg (=80 deg), 135 deg wide
    gap_arc = Arc(radius=R, start_angle=305 * DEGREES, angle=135 * DEGREES,
                  arc_center=c, color=YELLOW, stroke_width=6)
    new_pos = pt(12.5)
    new_dot = Dot(new_pos, radius=0.13, color=YELLOW)
    new_ring = (Circle(radius=0.42).move_to(new_pos)
                .set_fill(YELLOW, 0.10).set_stroke(YELLOW, 1.5, opacity=0.7))

    return dict(rim=rim, core=core, dots=dots, rings=rings,
                gap_arc=gap_arc, new_dot=new_dot, new_ring=new_ring,
                new_pos=new_pos)


def make_parastichy(center, n_dots=55, radius=0.78):
    """Vogel disc + the 8 and 13 parastichy families."""
    c = radius / np.sqrt(n_dots)
    pts = [
        center + c * np.sqrt(n)
        * np.array([np.cos(n * GOLDEN_ANGLE), np.sin(n * GOLDEN_ANGLE), 0])
        for n in range(1, n_dots + 1)
    ]
    dots = VGroup(*[Dot(p, radius=0.03, color=WHITE) for p in pts])

    def chains(mod, color, width):
        g = VGroup()
        for k in range(mod):
            sel = [pts[n - 1] for n in range(1, n_dots + 1) if n % mod == k]
            if len(sel) >= 3:
                m = VMobject(color=color, stroke_width=width)
                m.set_points_smoothly(np.array(sel))
                g.add(m)
        return g

    return dots, chains(8, YELLOW, 2.2), chains(13, WHITE, 1.6)


def make_fib_spiral(center, u=0.27):
    """Squares 1,1,2,3,5,8 with the golden spiral through them."""
    squares_def = [(0, 0, 1), (1, 0, 1), (0, 1, 2),
                   (-3, 0, 3), (-3, -5, 5), (2, -5, 8)]          # x0, y0, size
    arcs_def = [(1, 1, 1, 180, 90), (1, 1, 1, 270, 90), (0, 1, 2, 0, 90),
                (0, 0, 3, 90, 90), (2, 0, 5, 180, 90), (2, 3, 8, 270, 90)]

    def P(x, y):
        return center + u * np.array([x - 3.5, y + 1, 0])

    squares, arcs = VGroup(), VGroup()
    for x0, y0, s in squares_def:
        sq = Square(side_length=s * u, color=WHITE, stroke_width=2)
        sq.set_fill(WHITE, 0.06).move_to(P(x0 + s / 2, y0 + s / 2))
        squares.add(sq)
    for cx, cy, r, st, sw in arcs_def:
        arcs.add(Arc(radius=r * u, start_angle=st * DEGREES,
                     angle=sw * DEGREES, arc_center=P(cx, cy),
                     color=YELLOW, stroke_width=4))
    return squares, arcs


def make_angle_diagram(center, R=1.3):
    """Circle split into 137.5 deg and 222.5 deg (ratio = golden ratio)."""
    circle = Circle(radius=R, color=WHITE, stroke_width=2).move_to(center)
    circle.set_stroke(opacity=0.5)

    p1, p2 = pt_on_circle(center, R, 90), pt_on_circle(center, R, 227.5)
    r1 = Line(center, p1, color=WHITE, stroke_width=2.5)
    r2 = Line(center, p2, color=WHITE, stroke_width=2.5)
    rim_dots = VGroup(Dot(p1, radius=0.08, color=YELLOW),
                      Dot(p2, radius=0.08, color=YELLOW),
                      Dot(center, radius=0.05, color=WHITE))

    arc_small = Arc(radius=R, start_angle=90 * DEGREES,
                    angle=137.5 * DEGREES, arc_center=center,
                    color=YELLOW, stroke_width=6)
    arc_big = Arc(radius=R, start_angle=227.5 * DEGREES,
                  angle=222.5 * DEGREES, arc_center=center,
                  color=WHITE, stroke_width=6)

    lab_small = MathTex(r"137.5^\circ", color=YELLOW, font_size=30)
    lab_small.move_to(pt_on_circle(center, 0.72, 158.75))
    lab_big = MathTex(r"222.5^\circ", color=WHITE, font_size=30)
    lab_big.move_to(pt_on_circle(center, 0.72, 338.75))

    ratio = MathTex(r"\frac{222.5^\circ}{137.5^\circ}\approx\phi",
                    color=WHITE, font_size=34)
    ratio.next_to(circle, DOWN, buff=0.35)

    return dict(circle=circle, r1=r1, r2=r2, dots=rim_dots,
                arc_small=arc_small, arc_big=arc_big,
                lab_small=lab_small, lab_big=lab_big, ratio=ratio)


def make_sunflower(center, radius=1.7, n_dots=144):
    c = radius / np.sqrt(n_dots)
    dots = VGroup()
    for n in range(1, n_dots + 1):
        r, th = c * np.sqrt(n), n * GOLDEN_ANGLE
        col = interpolate_color(YELLOW, WHITE, n / n_dots)
        dots.add(Dot(center + r * np.array([np.cos(th), np.sin(th), 0]),
                     radius=0.045, color=col))
    return dots


# ======================================================================
# Scene
# ======================================================================
class clip2(Scene):

    def construct(self):

        # 1. Main question
        title = Text(
            "How are leaf primordia formed?",
            font="Palatino Linotype",
            font_size=42,
            color=WHITE
        )

        title.to_edge(UP, buff=0.65)

        self.play(Write(title), run_time=2)
        self.wait(1.5)

        # 2. Auxin distribution
        line1 = Text(
            "Optimization problem!",
            font="Palatino Linotype",
            font_size=34,
            color=WHITE
        )

        line1.next_to(title, DOWN, buff=0.85)

        self.play(Write(line1), run_time=2)
        self.wait(0.8)

        # 3. PIN proteins
        line2 = Text(
            "Auxin distrubution\n"
            "Mediated by PIN proteins",
            font="Palatino Linotype",
            font_size=30,
            color=WHITE
        )

        line2.next_to(line1, DOWN, buff=0.55)

        self.play(Write(line2), run_time=1.8)
        self.wait(1)

        # ---------- EXTRA (left blank space): PIN-mediated auxin convergence
        pin_center = np.array([-5.3, 0.2, 0])
        hub, pin_cells, pin_arrows, auxin, pin_targets = make_pin_cluster(
            pin_center
        )

        self.play(
            Create(hub),
            LaggedStart(*[Create(c) for c in pin_cells], lag_ratio=0.12),
            run_time=1.6
        )
        self.play(
            FadeIn(auxin),
            LaggedStart(*[GrowArrow(a) for a in pin_arrows], lag_ratio=0.1),
            run_time=1.2
        )
        self.play(
            LaggedStart(
                *[d.animate.move_to(t) for d, t in zip(auxin, pin_targets)],
                lag_ratio=0.12
            ),
            hub.animate.set_fill(YELLOW, 0.35),
            run_time=2
        )
        pin_caption = Text(
            "auxin maximum",
            font=FONT,
            font_size=18,
            color=YELLOW
        ).move_to(pin_center + DOWN * 1.4)
        self.play(
            Flash(pin_center, color=YELLOW, flash_radius=0.7),
            FadeIn(pin_caption, shift=UP * 0.1),
            run_time=1
        )
        pin_all = VGroup(hub, pin_cells, pin_arrows, auxin, pin_caption)
        # ----------------------------------------------------------------

        # 4. Inhibition by existing primordia
        line3 = Text(
            "Inhibition by already formed primordia",
            font="Palatino Linotype",
            font_size=30,
            color=WHITE
        )

        line3.next_to(line2, DOWN, buff=0.9)

        self.play(Write(line3), run_time=2)
        self.wait(0.8)

        # ---------- EXTRA (right blank space): primordia + inhibition zones
        apex_c = np.array([5.3, -0.2, 0])
        apex = make_apex(apex_c)

        self.play(Create(apex["rim"]), FadeIn(apex["core"]), run_time=1.2)
        self.play(
            LaggedStart(
                *[
                    AnimationGroup(GrowFromCenter(d), GrowFromCenter(r))
                    for d, r in zip(apex["dots"], apex["rings"])
                ],
                lag_ratio=0.5
            ),
            run_time=2.4
        )
        # ----------------------------------------------------------------

        # 5. Largest available gap
        line4 = Text(
            "Largest Available Gap",
            font="Palatino Linotype",
            font_size=34,
            color=YELLOW
        )

        line4.next_to(line3, DOWN, buff=0.55)

        self.play(Write(line4), run_time=2)

        # ---------- EXTRA: highlight the gap, new primordium appears in it
        self.play(Create(apex["gap_arc"]), run_time=1.2)
        self.play(
            GrowFromCenter(apex["new_dot"]),
            GrowFromCenter(apex["new_ring"]),
            Flash(apex["new_pos"], color=YELLOW, flash_radius=0.45),
            run_time=1.2
        )
        apex_all = VGroup(
            apex["rim"], apex["core"], apex["dots"], apex["rings"],
            apex["gap_arc"], apex["new_dot"], apex["new_ring"]
        )
        # ----------------------------------------------------------------

        self.wait(1.5)

        # 6. Disc packing rule
        line5 = Text(
            "The Disc Packing Rule",
            font="Palatino Linotype",
            font_size=34,
            color=YELLOW
        )

        line5.to_edge(DOWN, buff=0.65)

        self.play(Write(line5), run_time=2.5)
        self.wait(2)

        # ---------- EXTRA: clear the side diagrams
        self.play(FadeOut(pin_all), FadeOut(apex_all), run_time=1)

        # 7. Remove the explanatory text
        self.play(
            FadeOut(title),
            FadeOut(line1),
            FadeOut(line2),
            FadeOut(line3),
            run_time=1
        )

        # 8. Arrange the two main concepts side by side
        left_heading = Text(
            "Largest Available Gap",
            font="Palatino Linotype",
            font_size=29,
            color=YELLOW
        )

        right_heading = Text(
            "Disc Packing Rule",
            font="Palatino Linotype",
            font_size=29,
            color=YELLOW
        )

        left_heading.move_to(LEFT * 3.2 + UP * 2.8)
        right_heading.move_to(RIGHT * 3.2 + UP * 2.8)

        self.play(
            Transform(line4, left_heading),
            Transform(line5, right_heading),
            run_time=1.8,
            rate_func=smooth
        )

        self.wait(0.5)

        # 9. Vertical divider
        divider = Line(
            UP * config.frame_height / 2,
            DOWN *config.frame_height / 2,
            color=WHITE,
            stroke_width=2
        ).move_to(ORIGIN)

        self.play(
            Create(divider),
            run_time=1
        )

        self.wait(0.8)

        # 10. Hofmeister's Rule below Largest Available Gap
        hofmeister = Text(
            "Hofmeister's Rule",
            font="Palatino Linotype",
            font_size=24,
            color=WHITE
        )

        hofmeister.next_to(
            line4,
            DOWN,
            buff=0.55
        )

        self.play(
            Write(hofmeister),
            run_time=2
        )
        explanation = Text(
            "A new plant organ primordium forms at the shoot apex\n"
            "in the largest space available or farthest from\n"
            "existing neighboring primordia",
            font="Palatino Linotype",
            font_size=18,
            color=WHITE,
            line_spacing=0.8,
        )

        explanation.move_to(
            LEFT*(config.frame_width/4)
            + DOWN*(config.frame_height / 2 - explanation.height / 2 - 0.4)

        )

        self.play(
            FadeIn(explanation, shift=UP * 0.2),
            run_time=2
        )

        self.wait(8)



        bullet1_text = Text(
            "Geometrical way of explaining\nprimordia formation",
            font="Palatino Linotype",
            font_size=24,
            color=WHITE
        )

        bullet2_text = Text(
            "Front parastiches!",
            font="Palatino Linotype",
            font_size=26,
            color=WHITE
        )

        # Bullet symbols
        bullet1_dot = Dot(color=WHITE, radius=0.06)
        bullet2_dot = Dot(color=WHITE, radius=0.06)

        bullet1 = VGroup(bullet1_dot, bullet1_text)
        bullet1.arrange(RIGHT, buff=0.2)

        bullet2 = VGroup(bullet2_dot, bullet2_text)
        bullet2.arrange(RIGHT, buff=0.2)

        # Position on right half
        bullet1.move_to(RIGHT * 3.5 + UP * 0.8)
        bullet2.move_to(RIGHT * 3.5 + DOWN * 1)

        self.play(
            FadeIn(bullet1, shift=UP * 0.2),
            run_time=2
        )

        self.wait(1)

        self.play(
            FadeIn(bullet2, shift=UP * 0.2),
            run_time=2
        )

        self.wait(2)

        # 13. Fade out the entire left side and divider
        self.play(
            FadeOut(line4),
            FadeOut(hofmeister),
            FadeOut(explanation),
            FadeOut(divider),
            run_time=1.5
        )

        # 14. Expand right side to occupy the entire screen

        expanded_heading = Text(
            "Disc Packing Rule",
            font="Palatino Linotype",
            font_size=42,
            color=YELLOW
        )
        # Heading stays at the top
        expanded_heading.to_edge(UP, buff=0.7)

        # Keep first bullet at its existing position
        bullet1_target = bullet1.copy()

        # Bring second bullet closer to the first
        bullet2_target = bullet2.copy()

        self.play(
            Transform(line5, expanded_heading),
            Transform(bullet2, bullet2_target),
            run_time=2.5,
            rate_func=smooth
        )

        self.wait(4)

        # 15. Fade out the two bullet points
        self.play(
            FadeOut(bullet1),
            FadeOut(bullet2),
            run_time=1.5
        )

        self.wait(0.5)

        # 16. Create the three examples

        def make_sequence(label, values, font_size=30):
            parts = VGroup(
                Text(
                    label,
                    font="Palatino Linotype",
                    font_size=font_size,
                    color=WHITE
                )
            )

            for value in values:
                parts.add(
                    MathTex(r"\rightarrow", color=WHITE, font_size=font_size)
                )
                parts.add(
                    Text(
                        value,
                        font="Palatino Linotype",
                        font_size=font_size,
                        color=WHITE
                    )
                )

            parts.add(
                Text("...", font="Palatino Linotype",
                     font_size=font_size, color=WHITE)
            )

            parts.arrange(RIGHT, buff=0.18)
            return parts

        pineapple = make_sequence(
            "Pineapple",
            ["(5,8)", "(5,8)"]
        )

        primordia = make_sequence(
            "Primordia",
            ["(1,2)", "(3,2)", "(3,5)", "(8,5)", "(8,13)"],
            font_size=27
        )

        corn_cob = make_sequence(
            "Corn cob",
            ["(5,6)", "(5,6)"]
        )

        # 17. Arrange with aesthetic spacing
        examples = VGroup(
            pineapple,
            primordia,
            corn_cob
        )

        examples.arrange(
            DOWN,
            buff=0.75,
            center=True
        )

        examples.move_to(DOWN * 0.5)

        # 18. Display one by one
        self.play(FadeIn(pineapple, shift=UP * 0.2), run_time=1.8)
        self.wait(0.7)

        self.play(FadeIn(primordia, shift=UP * 0.2), run_time=2)
        self.wait(0.7)

        self.play(FadeIn(corn_cob, shift=UP * 0.2), run_time=1.8)

        self.wait(1)

        # 19. Fade out everything except Primordia and its heading
        self.play(
            FadeOut(line5),
            FadeOut(pineapple),
            FadeOut(corn_cob),
            
            run_time=1.5
        )

        # 20. Move Primordia sequence to the top
        self.play(
            primordia.animate.scale(0.85).to_edge(UP, buff=0.5),
            run_time=2,
            rate_func=smooth
        )

        self.wait(0.5)

        # 21. Create Fibonacci sequence
        fib_parts = VGroup()

        numbers = ["1", "2", "3", "5", "8", "13"]

        for i, number in enumerate(numbers):

            num = Text(
                number,
                font="Palatino Linotype",
                font_size=38,
                color=WHITE
            )

            fib_parts.add(num)

            if i < len(numbers) - 1:
                arrow = MathTex(
                    r"\rightarrow",
                    color=WHITE,
                    font_size=38
                )

                fib_parts.add(arrow)

        fib_parts.arrange(
            RIGHT,
            buff=0.25
        )

        fib_parts.move_to(UP * 0.3)

        # 22. Display Fibonacci sequence
        for part in fib_parts:
            self.play(
                FadeIn(part, shift=UP * 0.15),
                run_time=0.6
            )

        self.wait(0.8)

        # 23. Fibonacci Numbers heading
        fib_heading = Text(
            "Fibonacci Numbers!",
            font="Palatino Linotype",
            font_size=38,
            color=YELLOW
        )

        fib_heading.next_to(
            fib_parts,
            DOWN,
            buff=0.7
        )

        self.play(
            Write(fib_heading),
            run_time=2
        )

        # ---------- EXTRA (bottom blank space): Fibonacci squares + spiral
        fib_squares, fib_arcs = make_fib_spiral(np.array([0, -2.75, 0]))
        for sq, arc in zip(fib_squares, fib_arcs):
            self.play(FadeIn(sq, scale=0.8), Create(arc), run_time=0.7)
        spiral_all = VGroup(fib_squares, fib_arcs)
        # ----------------------------------------------------------------

        self.wait(1)

        # 24. Fade out all existing content
        self.play(
            FadeOut(primordia),
            FadeOut(fib_parts),
            FadeOut(fib_heading),
            FadeOut(spiral_all),
            run_time=1.5
        )

        self.wait(0.5)

        # 25. Divergence angle
        divergence = Text(
            "Divergence Angle",
            font="Palatino Linotype",
            font_size=42,
            color=YELLOW
        )

        divergence.to_edge(UP, buff=0.8)

        self.play(
            Write(divergence),
            run_time=2
        )

        self.wait(0.8)

        # 26. Alpha equation
        alpha_eq = MathTex(
            r"\alpha = 2 - \phi",
            font_size=44,
            color=WHITE
        )

        alpha_eq.next_to(divergence, DOWN, buff=0.9)

        self.play(
            Write(alpha_eq),
            run_time=2
        )

        self.wait(0.8)

        # 27. Divergence angle formula
        angle_eq = MathTex(
            r"2\pi\alpha = 137.5^\circ",
            font_size=44,
            color=WHITE
        )

        angle_eq.next_to(alpha_eq, DOWN, buff=0.8)

        self.play(
            Write(angle_eq),
            run_time=2
        )

        self.wait(0.5)

        # ---------- EXTRA (right blank space): circle split by the angle
        adg = make_angle_diagram(np.array([5.0, 0.6, 0]))
        self.play(
            Create(adg["circle"]),
            Create(adg["r1"]),
            FadeIn(adg["dots"]),
            run_time=1.2
        )
        self.play(
            Create(adg["r2"]),
            Create(adg["arc_small"]),
            FadeIn(adg["lab_small"]),
            run_time=1.6
        )
        self.play(
            Create(adg["arc_big"]),
            FadeIn(adg["lab_big"]),
            run_time=1.6
        )
        self.play(Write(adg["ratio"]), run_time=1.5)
        # ----------------------------------------------------------------

        # 28. Golden angle
        golden = Text(
            "Golden Angle",
            font="Palatino Linotype",
            font_size=34,
            color=YELLOW
        )

        golden.next_to(angle_eq, DOWN, buff=0.45)

        self.play(
            FadeIn(golden, shift=UP * 0.2),
            run_time=1.5
        )

        self.wait(1)

        # ---------- EXTRA (left blank space): sunflower grown with 137.5 deg
        sf_center = np.array([-5.0, 0.5, 0])
        sunflower = make_sunflower(sf_center)
        self.play(
            LaggedStart(*[GrowFromCenter(d) for d in sunflower],
                        lag_ratio=0.03),
            run_time=4.5
        )
        # ----------------------------------------------------------------

        # 29. Fibonacci Sequence <-> Golden Ratio

        left_text = Text(
            "Fibonacci Sequence",
            font="Palatino Linotype",
            font_size=31,
            color=WHITE
        )

        arrow = MathTex(
            r"\leftrightarrow",
            font_size=38,
            color=WHITE
        )

        right_text = Text(
            "Golden Ratio",
            font="Palatino Linotype",
            font_size=31,
            color=WHITE
        )

        connection = VGroup(
            left_text,
            arrow,
            right_text
        ).arrange(
            RIGHT,
            buff=0.3
        )

        connection.move_to(
            DOWN * (config.frame_height / 2 - 0.8)
        )

        # Box around the connection
        connection_box = SurroundingRectangle(
            connection,
            color=YELLOW,
            buff=0.25,
            stroke_width=2
        )

        self.play(
            FadeIn(connection),
            Create(connection_box),
            run_time=2
        )

        # ---------- EXTRA: slow sunflower rotation while the box pulses
        self.play(
            Rotate(sunflower, angle=TAU / 5, about_point=sf_center,
                   rate_func=linear),
            Indicate(connection_box, color=YELLOW, scale_factor=1.05),
            run_time=5
        )


        # Fade out everything
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=2
        )

        self.wait(1)



from manim import *
import numpy as np

config.background_color = "#101820"


class clip3(Scene):

    def construct(self):

        PHI = (1 + np.sqrt(5)) / 2

        # 1. Heading
        title = Text(
            "Golden Rectangle!",
            font="Palatino Linotype",
            font_size=46,
            color=YELLOW
        )

        title.to_edge(UP, buff=0.5)

        self.play(Write(title), run_time=2)
        self.wait(0.5)

        # 2. Golden rectangle dimensions
        rect_width = 5.2
        rect_height = rect_width / PHI

        left_x = -6.1
        bottom_y = -1.9

        # Outer rectangle
        golden_rect = Rectangle(
            width=rect_width,
            height=rect_height,
            color=WHITE,
            stroke_width=3
        )

        golden_rect.move_to(
            RIGHT * (left_x + rect_width / 2)
            + UP * (bottom_y + rect_height / 2)
        )

        self.play(
            Create(golden_rect),
            run_time=2
        )

        self.wait(0.5)

        # 3. Divide into successive squares
        x = left_x
        y = bottom_y
        w = rect_width
        h = rect_height

        squares = VGroup()

        for i in range(6):

            side = min(w, h)

            square = Square(
                side_length=side,
                color=YELLOW,
                stroke_width=2
            )

            if w >= h:
                square.move_to(
                    [x + side / 2, y + h / 2, 0]
                )

                x += side
                w -= side

            else:
                square.move_to(
                    [x + w / 2, y + side / 2, 0]
                )

                y += side
                h -= side

            squares.add(square)

        # Draw the divisions one by one
        for square in squares:
            self.play(
                Create(square),
                run_time=0.8
            )

        self.wait(1)

        # 4. Equations on the right side

        equation1 = MathTex(
            r"\frac{a}{b}=\phi",
            font_size=42,
            color=YELLOW
        )

        equation2 = MathTex(
            r"\frac{a-b}{b}=\phi-1",
            font_size=36,
            color=WHITE
        )

        equation3 = MathTex(
            r"\phi-1=\frac{1}{\phi}",
            font_size=36,
            color=WHITE
        )

        equation4 = MathTex(
            r"\frac{b}{a-b}=\phi",
            font_size=42,
            color=YELLOW
        )

        equations = VGroup(
            equation1,
            equation2,
            equation3,
            equation4
        )

        equations.arrange(
            DOWN,
            buff=0.65
        )

        equations.move_to(
            RIGHT * 3.2 + DOWN * 0.3
        )

        # Display equations one by one
        self.play(
            Write(equation1),
            run_time=1.8
        )

        self.wait(0.8)

        self.play(
            Write(equation2),
            run_time=1.8
        )

        self.wait(0.8)

        self.play(
            Write(equation3),
            run_time=1.8
        )

        self.wait(0.8)

        self.play(
            Write(equation4),
            run_time=1.8
        )

        self.wait(2)

        # 5. Final conclusion
        conclusion = Text(
            "The ratio is maintained!",
            font="Palatino Linotype",
            font_size=30,
            color=YELLOW
        )

        conclusion.to_edge(DOWN, buff=0.35)

        self.play(
            FadeIn(conclusion, shift=UP * 0.2),
            run_time=2
        )

        self.wait(5)



from manim import *
import numpy as np

config.background_color = "#101820"


class clip4(Scene):

    def construct(self):

        # 1. Main heading

        title = Text(
            "The Most Irrational Number",
            font="Palatino Linotype",
            font_size=43,
            color=WHITE
        )

        title.to_edge(UP, buff=0.45)

        self.play(Write(title), run_time=2)

        self.wait(1)

        # 2. Fibonacci ratios

        eq1 = MathTex(
            r"\phi = \lim_{n\to\infty}\frac{F_{n+1}}{F_n}",
            font_size=43,
            color=WHITE
        )

        eq2 = MathTex(
            r"= \lim_{n\to\infty}"
            r"\frac{F_n+F_{n-1}}{F_n}",
            font_size=39,
            color=WHITE
        )

        eq3 = MathTex(
            r"= 1 + \lim_{n\to\infty}"
            r"\frac{F_{n-1}}{F_n}",
            font_size=39,
            color=WHITE
        )

        group1 = VGroup(eq1, eq2, eq3).arrange(
            DOWN,
            buff=0.65
        )

        group1.move_to(DOWN * 0.5)

        for eq in group1:
            self.play(Write(eq), run_time=2)
            self.wait(0.8)

        self.wait(2)

        self.play(
            FadeOut(group1),
            run_time=1.2
        )

        # 3. Finding phi

        eq4 = MathTex(
            r"\phi = 1 + \frac{1}{\phi}",
            font_size=43,
            color=WHITE
        )

        eq5 = MathTex(
            r"\phi^2 = \phi + 1",
            font_size=43,
            color=WHITE
        )

        eq6 = MathTex(
            r"\phi^2-\phi-1=0",
            font_size=43,
            color=WHITE
        )

        eq7 = MathTex(
            r"\phi=\frac{1+\sqrt{5}}{2}",
            font_size=48,
            color=WHITE
        )

        group2 = VGroup(
            eq4, eq5, eq6, eq7
        ).arrange(
            DOWN,
            buff=0.35
        )

        group2.move_to(DOWN * 0.35)

        for eq in group2:
            self.play(Write(eq), run_time=2)
            self.wait(1)

        self.wait(2)

        self.play(
            FadeOut(group2),
            run_time=1.2
        )

        # 4. First substitution

        eq8 = MathTex(
            r"\phi = 1+\frac{F_{n-1}}{F_n}",
            font_size=40,
            color=WHITE
        )

        eq9 = MathTex(
            r"F_n=F_{n-1}+F_{n-2}",
            font_size=37,
            color=WHITE
        )

        eq10 = MathTex(
            r"\phi = 1+\frac{1}{"
            r"1+\frac{F_{n-2}}{F_{n-1}}}",
            font_size=42,
            color=WHITE
        )

        group3 = VGroup(
            eq8, eq9, eq10
        ).arrange(
            DOWN,
            buff=0.7
        )

        group3.move_to(DOWN * 0.4)

        for eq in group3:
            self.play(Write(eq), run_time=2)
            self.wait(1)

        self.wait(2)

        self.play(
            FadeOut(group3),
            run_time=1.2
        )

        # 5. Repeated substitution

        eq11 = MathTex(
            r"\phi=1+\frac{1}{"
            r"1+\frac{F_{n-3}}{F_{n-2}}}",
            font_size=40,
            color=WHITE
        )

        eq12 = MathTex(
            r"\phi=1+\frac{1}{"
            r"1+\frac{1}{"
            r"1+\frac{F_{n-3}}{F_{n-2}}}}",
            font_size=39,
            color=WHITE
        )

        self.play(
            Write(eq11),
            run_time=2.5
        )

        self.wait(1.5)

        self.play(
            Transform(eq11, eq12),
            run_time=2.5
        )

        self.wait(2)

        self.play(
            FadeOut(eq11),
            run_time=1.2
        )

        # 6. Infinite continued fraction

        eq13 = MathTex(
            r"\phi=1+\frac{1}{"
            r"1+\frac{1}{"
            r"1+\frac{1}{1+\cdots}}}",
            font_size=44,
            color=WHITE
        )

        eq13.move_to(DOWN * 0.3)

        self.play(
            Write(eq13),
            run_time=3
        )

        self.wait(2)

        # 7. Continued fraction notation

        eq14 = MathTex(
            r"\phi=[1;1,1,1,1,\ldots]",
            font_size=47,
            color=WHITE
        )

        eq14.move_to(DOWN * 0.3)

        self.play(
            Transform(eq13, eq14),
            run_time=2.5
        )

        self.wait(4)

        # 8. Fade out everything

        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=2
        )

        self.wait(1)


from manim import *
import numpy as np

config.background_color = "#101820"


class clip5(Scene):

    def construct(self):

        # Helper: fit content within the frame
        def fit_group(group, max_width=13.5, max_height=6.5):
            scale_factor = min(
                max_width / group.width,
                max_height / group.height,
                1
            )
            group.scale(scale_factor)
            group.move_to(DOWN * 0.3)
            return group


        # 1. Main heading (ONLY on the first slide)

        title = Text(
            "Continued Fractions",
            font="Palatino Linotype",
            font_size=43,
            color=WHITE
        )

        title.to_edge(UP, buff=0.45)

        self.play(Write(title), run_time=2)
        self.wait(1)


        # 2. General continued fraction representation

        cf_eq = MathTex(
            r"\alpha = a_0 + \frac{1}{"
            r"a_1 + \frac{1}{"
            r"a_2 + \frac{1}{"
            r"a_3 + \frac{1}{\ddots}}}}",
            font_size=38,
            color=WHITE
        )

        bracket_eq = MathTex(
            r"\Rightarrow \quad \alpha = [a_0; a_1, a_2, a_3, \ldots]",
            font_size=38,
            color=WHITE
        )

        cf_row = VGroup(
            cf_eq,
            bracket_eq
        ).arrange(RIGHT, buff=0.8)

        pq_note = VGroup(
            MathTex(
                r"a_i \rightarrow",
                font_size=36,
                color=YELLOW
            ),
            Text(
                "partial quotients (integers)",
                font="Palatino Linotype",
                font_size=28,
                color=WHITE
            )
        ).arrange(RIGHT, buff=0.22)

        group1 = VGroup(
            cf_row,
            pq_note
        ).arrange(DOWN, buff=0.75)

        fit_group(group1)

        self.play(Write(cf_eq), run_time=3)
        self.wait(1)

        self.play(Write(bracket_eq), run_time=2)
        self.wait(1)

        self.play(Write(pq_note), run_time=2)
        self.wait(2.5)

        # Fade out first slide content AND main heading
        self.play(
            FadeOut(group1),
            FadeOut(title),
            run_time=1.2
        )
        self.wait(0.5)


        # 3. Approximation error after n steps
        # No heading on this slide

        cond_text = VGroup(
            Text(
                "If",
                font="Palatino Linotype",
                font_size=30,
                color=WHITE
            ),
            MathTex(
                r"\alpha",
                font_size=36,
                color=WHITE
            ),
            Text(
                "is calculated up to",
                font="Palatino Linotype",
                font_size=30,
                color=WHITE
            ),
            MathTex(
                r"n",
                font_size=36,
                color=WHITE
            ),
            Text(
                "steps, then",
                font="Palatino Linotype",
                font_size=30,
                color=WHITE
            )
        ).arrange(RIGHT, buff=0.18)

        error_row = VGroup(
            Text(
                "Error",
                font="Palatino Linotype",
                font_size=32,
                color=WHITE
            ),
            MathTex(
                r"= \left|\alpha - \frac{p_n}{q_n}\right|"
                r" \le \frac{1}{\alpha_{n+1} q_n^2}",
                font_size=42,
                color=WHITE
            )
        ).arrange(RIGHT, buff=0.22)

        error_box = SurroundingRectangle(
            error_row,
            color=YELLOW,
            buff=0.2
        )

        tail_note = VGroup(
            MathTex(
                r"\alpha_{n+1} \rightarrow",
                font_size=36,
                color=YELLOW
            ),
            Text(
                "Leftover tail after chopping off the first",
                font="Palatino Linotype",
                font_size=27,
                color=WHITE
            ),
            MathTex(
                r"n",
                font_size=34,
                color=WHITE
            ),
            Text(
                "terms",
                font="Palatino Linotype",
                font_size=27,
                color=WHITE
            )
        ).arrange(RIGHT, buff=0.16)

        group2 = VGroup(
            cond_text,
            VGroup(error_row, error_box),
            tail_note
        ).arrange(DOWN, buff=0.65)

        fit_group(group2)

        self.play(Write(cond_text), run_time=2)
        self.wait(1)

        self.play(
            Write(error_row),
            Create(error_box),
            run_time=2.5
        )
        self.wait(1.5)

        self.play(Write(tail_note), run_time=2.5)
        self.wait(3)

        self.play(FadeOut(group2), run_time=1.2)
        self.wait(0.5)


        # 4. Properties of continued fractions
        # Main heading removed

        conv_def = VGroup(
            Text(
                "For the",
                font="Palatino Linotype",
                font_size=28,
                color=WHITE
            ),
            MathTex(
                r"n\text{-th}",
                font_size=34,
                color=YELLOW
            ),
            Text(
                "convergent",
                font="Palatino Linotype",
                font_size=28,
                color=WHITE
            ),
            MathTex(
                r"\frac{p_n}{q_n} = [a_0; a_1, \ldots, a_n]:",
                font_size=34,
                color=WHITE
            )
        ).arrange(RIGHT, buff=0.18)

        identity_eq = MathTex(
            r"\alpha = "
            r"\frac{p_n \alpha_{n+1} + p_{n-1}}"
            r"{q_n \alpha_{n+1} + q_{n-1}}",
            font_size=44,
            color=WHITE
        )

        identity_box = SurroundingRectangle(
            identity_eq,
            color=YELLOW,
            buff=0.22
        )

        group3 = VGroup(
            conv_def,
            VGroup(identity_eq, identity_box)
        ).arrange(DOWN, buff=0.75)

        fit_group(group3)

        self.play(Write(conv_def), run_time=2.2)
        self.wait(0.8)

        self.play(
            Write(identity_eq),
            Create(identity_box),
            run_time=2.5
        )
        self.wait(2.5)

        self.play(FadeOut(group3), run_time=1.2)
        self.wait(0.5)


        # 5. Computing the first convergents

        step0_eq = MathTex(
            r"\alpha_0 = \frac{p_0}{q_0} = a_0",
            r"\quad \Rightarrow \quad",
            r"p_0 = a_0, \;\; q_0 = 1",
            font_size=33,
            color=WHITE
        )
        step0_eq[1].set_color(YELLOW)

        step1_eq = MathTex(
            r"\alpha_1 = \frac{p_1}{q_1} = a_0 + \frac{1}{a_1}"
            r" = \frac{a_1 a_0 + 1}{a_1}",
            r"\quad \Rightarrow \quad",
            r"p_1 = a_1 p_0 + 1",
            font_size=33,
            color=WHITE
        )
        step1_eq[1].set_color(YELLOW)

        step2_eq = MathTex(
            r"\alpha_2 = \frac{p_2}{q_2}"
            r" = a_0 + \frac{1}{a_1 + \frac{1}{a_2}}"
            r" = \frac{a_0(a_1 a_2 + 1) + a_2}"
            r"{a_1 a_2 + 1}",
            font_size=33,
            color=WHITE
        )

        group4 = VGroup(
            step0_eq,
            step1_eq,
            step2_eq
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.65)

        fit_group(group4)

        self.play(Write(step0_eq), run_time=2.2)
        self.wait(0.9)

        self.play(Write(step1_eq), run_time=2.5)
        self.wait(0.9)

        self.play(Write(step2_eq), run_time=2.8)
        self.wait(2.5)

        self.play(FadeOut(group4), run_time=1.2)
        self.wait(0.5)


        # 6. Deriving the numerator pattern

        p2_step1 = MathTex(
            r"p_2 = a_0 a_1 a_2 + a_0 + a_2",
            font_size=38,
            color=WHITE
        )

        p2_step2 = MathTex(
            r"p_2 = a_2(",
            r"a_1 a_0 + 1",
            r") + ",
            r"a_0",
            font_size=38,
            color=WHITE
        )
        p2_step2[1].set_color(YELLOW)
        p2_step2[3].set_color(YELLOW)

        p2_step3 = MathTex(
            r"p_2 = a_2 ",
            r"p_1",
            r" + ",
            r"p_0",
            font_size=40,
            color=WHITE
        )
        p2_step3[1].set_color(YELLOW)
        p2_step3[3].set_color(YELLOW)

        group5 = VGroup(
            p2_step1,
            p2_step2,
            p2_step3
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.65)

        fit_group(group5)

        for eq in group5:
            self.play(Write(eq), run_time=2.2)
            self.wait(1)

        self.wait(2)

        self.play(FadeOut(group5), run_time=1.2)
        self.wait(0.5)


        # 7. General recurrence relations for p_n and q_n
        # No heading

        base_p1 = MathTex(
            r"p_1 = a_1 p_0 + 1",
            font_size=36,
            color=WHITE
        )

        base_p2 = MathTex(
            r"p_2 = a_2 p_1 + p_0",
            font_size=36,
            color=WHITE
        )

        base_group = VGroup(
            base_p1,
            base_p2
        ).arrange(RIGHT, buff=0.9)

        base_box = SurroundingRectangle(
            base_group,
            color=WHITE,
            buff=0.2
        )

        base_section = VGroup(
            base_group,
            base_box
        )

        therefore_tex = MathTex(
            r"\therefore",
            font_size=40,
            color=YELLOW
        )

        pn_final = MathTex(
            r"p_n = a_n p_{n-1} + p_{n-2}",
            font_size=40,
            color=WHITE
        )

        box_pn = SurroundingRectangle(
            pn_final,
            color=YELLOW,
            buff=0.18
        )

        pn_row = VGroup(
            therefore_tex,
            VGroup(pn_final, box_pn)
        ).arrange(RIGHT, buff=0.28)

        sim_text = Text(
            "Similarly,",
            font="Palatino Linotype",
            font_size=30,
            color=WHITE
        )

        qn_final = MathTex(
            r"q_n = a_n q_{n-1} + q_{n-2}",
            font_size=40,
            color=WHITE
        )

        box_qn = SurroundingRectangle(
            qn_final,
            color=YELLOW,
            buff=0.18
        )

        qn_row = VGroup(
            sim_text,
            VGroup(qn_final, box_qn)
        ).arrange(RIGHT, buff=0.28)

        rec_caption = Text(
            "Recurrence Relations for Convergents",
            font="Palatino Linotype",
            font_size=28,
            color=YELLOW
        )

        group6 = VGroup(
            base_section,
            pn_row,
            qn_row,
            rec_caption
        ).arrange(DOWN, buff=0.52)

        fit_group(group6)

        # Create arrow AFTER fitting so the positions are correct
        arrow = CurvedArrow(
            base_box.get_left() + LEFT * 0.15,
            therefore_tex.get_left() + LEFT * 0.15,
            angle=TAU / 5,
            color=YELLOW
        )

        self.play(
            Write(base_group),
            Create(base_box),
            run_time=2.2
        )
        self.wait(1)

        self.play(Create(arrow), run_time=1.5)

        self.play(
            Write(therefore_tex),
            Write(pn_final),
            Create(box_pn),
            run_time=2.2
        )
        self.wait(1)

        self.play(
            Write(sim_text),
            Write(qn_final),
            Create(box_qn),
            run_time=2.2
        )
        self.wait(0.8)

        self.play(Write(rec_caption), run_time=1.8)
        self.wait(5)


        # 8. Fade out everything

        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=2
        )

        self.wait(1)

from manim import *
import numpy as np

config.background_color = "#101820"


class clip6(Scene):

    def construct(self):

        # 1. Main heading

        title = Text(
            "Convergents",
            font="Palatino Linotype",
            font_size=42,
            color=WHITE
        )

        title.to_edge(UP, buff=0.45)

        self.play(Write(title), run_time=2)
        self.wait(1)


        # 2. Convergents of a continued fraction

        cf_intro = MathTex(
            r"\alpha = a_0 + \frac{1}{"
            r"a_1 + \frac{1}{"
            r"a_2 + \frac{1}{"
            r"a_3 + \frac{1}{\ddots}}}}",
            r"\quad \Rightarrow \quad",
            r"\alpha = [a_0; a_1, a_2, a_3, \ldots]",
            font_size=34,
            color=WHITE
        )
        cf_intro[1].set_color(YELLOW)

        conv_nth = MathTex(
            r"\text{For the } n\text{-th convergent } \frac{p_n}{q_n} = [a_0; a_1, a_2, \ldots, a_n]:",
            font_size=32,
            color=YELLOW
        )

        c0 = MathTex(
            r"1.\quad \frac{p_0}{q_0} = \frac{a_0}{1}",
            font_size=34,
            color=WHITE
        )

        c1 = MathTex(
            r"2.\quad \frac{p_1}{q_1} = a_0 + \frac{1}{a_1} = \frac{a_1 a_0 + 1}{a_1}",
            font_size=34,
            color=WHITE
        )

        c2 = MathTex(
            r"3.\quad \frac{p_2}{q_2} = a_0 + \frac{1}{a_1 + \frac{1}{a_2}} = \frac{a_0 a_1 a_2 + a_0 + a_2}{a_1 a_2 + 1}",
            font_size=34,
            color=WHITE
        )

        conv_list = VGroup(c0, c1, c2).arrange(DOWN, aligned_edge=LEFT, buff=0.42)

        group1 = VGroup(
            cf_intro,
            conv_nth,
            conv_list
        ).arrange(DOWN, buff=0.52).move_to(DOWN * 0.4)

        self.play(Write(cf_intro), run_time=2.5)
        self.wait(0.8)
        self.play(Write(conv_nth), run_time=1.8)
        self.wait(0.6)

        for eq in conv_list:
            self.play(Write(eq), run_time=2)
            self.wait(0.7)

        self.wait(2)
        self.play(FadeOut(group1), run_time=1.2)
        self.wait(0.5)


        # 3. Irreducibility & simplified terms

        irred_note = Text(
            "These convergents are already reduced to simplest form:",
            font="Palatino Linotype",
            font_size=28,
            color=YELLOW
        )

        gcd0 = MathTex(
            r"\gcd(1, a_0) = 1",
            font_size=34,
            color=WHITE
        )

        gcd1 = MathTex(
            r"\gcd(a_1 a_0 + 1, a_1) = 1 \qquad (\text{as } a_1 \nmid a_1 a_0 + 1)",
            font_size=34,
            color=WHITE
        )

        gcd2 = MathTex(
            r"\gcd(a_0 a_1 a_2 + a_0 + a_2, a_1 a_2 + 1) = 1",
            font_size=34,
            color=WHITE
        )

        gcd_group = VGroup(gcd0, gcd1, gcd2).arrange(DOWN, aligned_edge=LEFT, buff=0.38)

        pq_summary = MathTex(
            r"p_0 = a_0, \; q_0 = 1 \quad \Big| \quad "
            r"p_1 = a_1 a_0 + 1, \; q_1 = a_1 \quad \Big| \quad "
            r"p_2 = a_0 a_1 a_2 + a_0 + a_2, \; q_2 = a_1 a_2 + 1",
            font_size=27,
            color=YELLOW
        )
        pq_box = SurroundingRectangle(pq_summary, color=WHITE, buff=0.16)

        group2 = VGroup(
            irred_note,
            gcd_group,
            VGroup(pq_summary, pq_box)
        ).arrange(DOWN, buff=0.55).move_to(DOWN * 0.4)

        self.play(Write(irred_note), run_time=2)
        self.wait(0.8)

        for eq in gcd_group:
            self.play(Write(eq), run_time=1.8)
            self.wait(0.6)

        self.play(Write(pq_summary), Create(pq_box), run_time=2.5)
        self.wait(2.5)

        self.play(FadeOut(group2), run_time=1.2)
        self.wait(0.5)


        # 4. Recurrence relations & determinant identity

        init_cond = MathTex(
            r"\text{Set } p_{-2} = 0, \;\; q_{-2} = 1, \;\; p_{-1} = 1, \;\; q_{-1} = 0",
            font_size=33,
            color=WHITE
        )

        rec_defs = MathTex(
            r"p_n = a_n p_{n-1} + p_{n-2}, \qquad q_n = a_n q_{n-1} + q_{n-2}",
            font_size=36,
            color=YELLOW
        )

        prop1 = MathTex(
            r"1.\quad [a_0; a_1, \ldots, a_n] = \frac{p_n}{q_n} \quad (\text{by induction})",
            font_size=34,
            color=WHITE
        )

        prop2 = MathTex(
            r"2.\quad p_{n+1} q_n - p_n q_{n+1} = (-1)^n \quad \Rightarrow \quad \gcd(p_n, q_n) = 1",
            font_size=34,
            color=WHITE
        )
        prop2_box = SurroundingRectangle(prop2, color=YELLOW, buff=0.16)

        det_caption = Text(
            "Determinant Identity — each convergent is in lowest terms",
            font="Palatino Linotype",
            font_size=26,
            color=YELLOW
        )

        group3 = VGroup(
            init_cond,
            rec_defs,
            prop1,
            VGroup(prop2, prop2_box),
            det_caption
        ).arrange(DOWN, buff=0.48).move_to(DOWN * 0.4)

        self.play(Write(init_cond), run_time=2)
        self.wait(0.7)
        self.play(Write(rec_defs), run_time=2.2)
        self.wait(0.8)
        self.play(Write(prop1), run_time=2)
        self.wait(0.8)
        self.play(Write(prop2), Create(prop2_box), run_time=2.4)
        self.wait(0.8)
        self.play(Write(det_caption), run_time=1.8)
        self.wait(2.5)

        self.play(FadeOut(group3), run_time=1.2)
        self.wait(0.5)


        # 5. Error bound derivation (Part 1: exact expression)

        sub_err = Text(
            "The Error",
            font="Palatino Linotype",
            font_size=40,
            color=WHITE
        ).to_edge(UP, buff=0.45)

        self.play(Transform(title, sub_err), run_time=1.6)
        self.wait(0.6)

        tail_def = MathTex(
            r"\alpha_{n+1} = [a_{n+1}; a_{n+2}, a_{n+3}, \ldots] = a_{n+1} + \frac{1}{a_{n+2} + \cdots}",
            r"\quad \Rightarrow \quad",
            r"\alpha_{n+1} > a_{n+1}",
            font_size=32,
            color=WHITE
        )
        tail_def[1].set_color(YELLOW)
        tail_def[2].set_color(YELLOW)

        alpha_sub = MathTex(
            r"\alpha = \frac{p_n \alpha_{n+1} + p_{n-1}}{q_n \alpha_{n+1} + q_{n-1}}",
            font_size=38,
            color=WHITE
        )

        err_step1 = MathTex(
            r"E = \left|\alpha - \frac{p_n}{q_n}\right| = \left|\frac{p_n \alpha_{n+1} + p_{n-1}}{q_n \alpha_{n+1} + q_{n-1}} - \frac{p_n}{q_n}\right|",
            font_size=35,
            color=WHITE
        )

        err_step2 = MathTex(
            r"= \left|\frac{p_{n-1} q_n - p_n q_{n-1}}{q_n(q_n \alpha_{n+1} + q_{n-1})}\right| = \frac{1}{q_n(q_n \alpha_{n+1} + q_{n-1})}",
            font_size=35,
            color=YELLOW
        )

        group4 = VGroup(
            tail_def,
            alpha_sub,
            err_step1,
            err_step2
        ).arrange(DOWN, buff=0.48).move_to(DOWN * 0.4)

        self.play(Write(tail_def), run_time=2.5)
        self.wait(0.8)
        self.play(Write(alpha_sub), run_time=2)
        self.wait(0.8)
        self.play(Write(err_step1), run_time=2.5)
        self.wait(0.8)
        self.play(Write(err_step2), run_time=2.5)
        self.wait(2.5)

        self.play(FadeOut(group4), run_time=1.2)
        self.wait(0.5)


        # 6. Error bound derivation (Part 2: inequality bound)

        ineq_cond = MathTex(
            r"\text{Since } \alpha_{n+1} > a_{n+1} \text{ and } q_{n-1} > 0:",
            font_size=34,
            color=WHITE
        )

        ineq_chain = MathTex(
            r"E = \frac{1}{q_n(q_n \alpha_{n+1} + q_{n-1})} < \frac{1}{q_n(q_n a_{n+1} + q_{n-1})} < \frac{1}{a_{n+1} q_n^2}",
            font_size=34,
            color=WHITE
        )

        final_bound = MathTex(
            r"\left|\alpha - \frac{p_n}{q_n}\right| < \frac{1}{a_{n+1} q_n^2}",
            font_size=44,
            color=YELLOW
        )
        bound_box = SurroundingRectangle(final_bound, color=YELLOW, buff=0.2)

        group5 = VGroup(
            ineq_cond,
            ineq_chain,
            VGroup(final_bound, bound_box)
        ).arrange(DOWN, buff=0.68).move_to(DOWN * 0.35)

        self.play(Write(ineq_cond), run_time=2)
        self.wait(0.8)
        self.play(Write(ineq_chain), run_time=2.8)
        self.wait(1)
        self.play(Write(final_bound), Create(bound_box), run_time=2.4)
        self.wait(2.5)

        self.play(FadeOut(group5), run_time=1.2)
        self.wait(0.5)


        # 7. Hurwitz's Theorem

        sub_hurwitz = Text(
            "Hurwitz's Theorem",
            font="Palatino Linotype",
            font_size=42,
            color=WHITE
        ).to_edge(UP, buff=0.45)

        self.play(Transform(title, sub_hurwitz), run_time=1.6)
        self.wait(0.6)

        hurwitz_stmt = Text(
            "For every irrational number α,\n there exist infinitely many\n rational approximations p/q such that:",
            font="Palatino Linotype",
            font_size=25,
            color=WHITE
        )

        hurwitz_eq = MathTex(
            r"\left|\alpha - \frac{p}{q}\right| < \frac{1}{\sqrt{5}\, q^2}",
            font_size=44,
            color=YELLOW
        )
        hurwitz_box = SurroundingRectangle(hurwitz_eq, color=YELLOW, buff=0.2)

        sqrt5_rel = MathTex(
            r"\sqrt{5} = \phi + \frac{1}{\phi}",
            font_size=38,
            color=WHITE
        )

        extreme_note = VGroup(
            MathTex(
                r"\phi \rightarrow",
                font_size=40,
                color=YELLOW
            ),
            Text(
                "Exact mathematical extreme of irrationality",
                font="Palatino Linotype",
                font_size=29,
                color=WHITE
            )
        ).arrange(RIGHT, buff=0.25)

        group6 = VGroup(
            hurwitz_stmt,
            VGroup(hurwitz_eq, hurwitz_box),
            sqrt5_rel,
            extreme_note
        ).arrange(DOWN, buff=0.55).move_to(DOWN * 0.4)

        self.play(Write(hurwitz_stmt), run_time=2.5)
        self.wait(0.8)
        self.play(Write(hurwitz_eq), Create(hurwitz_box), run_time=2.4)
        self.wait(1)
        self.play(Write(sqrt5_rel), run_time=2)
        self.wait(0.8)
        self.play(Write(extreme_note), run_time=2.2)
        self.wait(2.5)

        self.play(FadeOut(group6), run_time=1.2)
        self.wait(0.5)


        # 8. Asymptotic Error for phi

        sub_asym = Text(
            "Extreme of irrationality",
            font="Palatino Linotype",
            font_size=40,
            color=WHITE
        ).to_edge(UP, buff=0.45)

        self.play(Transform(title, sub_asym), run_time=1.6)
        self.wait(0.6)

        asym_step1 = MathTex(
            r"\left|\alpha - \frac{p_n}{q_n}\right| = \frac{1}{q_n(q_n \alpha_{n+1} + q_{n-1})} = \frac{1}{q_n^2 \left(\alpha_{n+1} + \frac{q_{n-1}}{q_n}\right)}",
            font_size=35,
            color=WHITE
        )

        fib_limits = MathTex(
            r"\text{For } \alpha = \phi = [1; 1, 1, \ldots]: \qquad \frac{q_{n-1}}{q_n} \to \frac{1}{\phi}, \qquad \alpha_{n+1} = [1; 1, 1, \ldots] = \phi",
            font_size=31,
            color=YELLOW
        )

        asym_final = MathTex(
            r"\therefore \quad E \approx \frac{1}{q_n^2 \left(\phi + \frac{1}{\phi}\right)} = \frac{1}{\sqrt{5}\, q_n^2}",
            font_size=42,
            color=WHITE
        )
        asym_box = SurroundingRectangle(asym_final, color=YELLOW, buff=0.2)

        group7 = VGroup(
            asym_step1,
            fib_limits,
            VGroup(asym_final, asym_box)
        ).arrange(DOWN, buff=0.65).move_to(DOWN * 0.35)

        self.play(Write(asym_step1), run_time=2.5)
        self.wait(1)
        self.play(Write(fib_limits), run_time=2.5)
        self.wait(1)
        self.play(Write(asym_final), Create(asym_box), run_time=2.5)
        self.wait(5)


        # 9. Fade out everything

        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=2
        )

        self.wait(1)


from manim import *
import numpy as np

config.background_color = "#101820"


class clip7(Scene):

    def construct(self):

        # 1. Main heading

        title = Text(
            "Vogel's Model",
            font="Palatino Linotype",
            font_size=43,
            color=WHITE
        )

        title.to_edge(UP, buff=0.45)

        self.play(Write(title), run_time=2)
        self.wait(1)


        # 2. Vogel's Model: Polar coordinates & sunflower visualization

        phi = (1 + np.sqrt(5)) / 2
        golden_angle = 2 * np.pi * (2 - phi)

        # Left side: Sunflower dot pattern
        seeds = VGroup()
        num_seeds = 260
        c_scale = 0.14

        for n in range(1, num_seeds + 1):
            r = c_scale * np.sqrt(n)
            theta = n * golden_angle
            pos = np.array([r * np.cos(theta), r * np.sin(theta), 0])
            dot = Dot(
                point=pos,
                radius=0.042,
                color=YELLOW if n % 13 == 0 else WHITE
            )
            seeds.add(dot)

        seeds.move_to(LEFT * 3.4 + DOWN * 0.35)

        # Right side: Polar coordinate equations
        r_eq = MathTex(
            r"r_n = c\sqrt{n}",
            font_size=38,
            color=WHITE
        )

        theta_eq1 = MathTex(
            r"\theta_n = n\alpha(2\pi) = 2\pi n(2 - \phi)",
            font_size=34,
            color=WHITE
        )

        theta_eq2 = MathTex(
            r"\theta_n \approx (137.5^\circ)n",
            font_size=36,
            color=YELLOW
        )

        coord_caption = Text(
            "Polar Coordinates of the n-th Seed",
            font="Palatino Linotype",
            font_size=26,
            color=WHITE
        )

        coord_group = VGroup(
            coord_caption,
            r_eq,
            theta_eq1,
            theta_eq2
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.48).move_to(RIGHT * 2.6 + DOWN * 0.35)

        self.play(
            LaggedStart(*[FadeIn(dot, scale=0.5) for dot in seeds], lag_ratio=0.012),
            run_time=4
        )
        self.wait(0.5)

        self.play(Write(coord_caption), run_time=1.8)
        self.play(Write(r_eq), run_time=2)
        self.wait(0.8)
        self.play(Write(theta_eq1), run_time=2.2)
        self.wait(0.8)
        self.play(Write(theta_eq2), run_time=2)
        self.wait(2.5)

        self.play(
            FadeOut(seeds),
            FadeOut(coord_group),
            run_time=1.2
        )
        self.wait(0.5)


        # 3. Golden Ratio & Golden Fraction (alpha)

        gr_eq = MathTex(
            r"\frac{a+b}{a} = \frac{a}{b} = \phi",
            r"\quad \Rightarrow \quad",
            r"\phi^2 = \phi + 1",
            r"\quad \Rightarrow \quad",
            r"\phi = \frac{\sqrt{5}+1}{2}",
            font_size=35,
            color=WHITE
        )
        gr_eq[1].set_color(YELLOW)
        gr_eq[3].set_color(YELLOW)

        alpha_eq = MathTex(
            r"\alpha = \frac{1}{\phi^2} = \frac{1}{\phi+1} = 2 - \phi = \frac{3-\sqrt{5}}{2} \approx 0.3819",
            font_size=35,
            color=WHITE
        )

        angle_eq = MathTex(
            r"2\pi\alpha \approx 137.5^\circ",
            font_size=40,
            color=YELLOW
        )
        angle_box = SurroundingRectangle(angle_eq, color=YELLOW, buff=0.18)

        rational_note = Text(
            "If α were a simple rational fraction, seed positions would repeat.",
            font="Palatino Linotype",
            font_size=26,
            color=WHITE
        )

        group_alpha = VGroup(
            gr_eq,
            alpha_eq,
            VGroup(angle_eq, angle_box),
            rational_note
        ).arrange(DOWN, buff=0.58).move_to(DOWN * 0.35)

        self.play(Write(gr_eq), run_time=2.8)
        self.wait(1)
        self.play(Write(alpha_eq), run_time=2.8)
        self.wait(1)
        self.play(Write(angle_eq), Create(angle_box), run_time=2)
        self.wait(1)
        self.play(Write(rational_note), run_time=2.2)
        self.wait(2.5)

        self.play(FadeOut(group_alpha), run_time=1.2)
        self.wait(0.5)


        # 4. Uniform Seed Density

        area_eq1 = MathTex(
            r"r_n = c\sqrt{n}",
            r"\quad \Rightarrow \quad",
            r"A_n = \pi r_n^2 = \pi c^2 n",
            font_size=37,
            color=WHITE
        )
        area_eq1[1].set_color(YELLOW)

        area_eq2 = MathTex(
            r"\Delta A = A_{n+1} - A_n = \pi c^2",
            r"\quad (\text{independent of } n)",
            font_size=37,
            color=WHITE
        )
        area_eq2[1].set_color(YELLOW)

        density_eq = MathTex(
            r"\rho = \frac{n}{\pi r_n^2} = \frac{1}{\pi c^2}",
            font_size=40,
            color=WHITE
        )
        density_box = SurroundingRectangle(density_eq, color=YELLOW, buff=0.18)

        density_note = Text(
            "Each seed adds equal area — preventing overcrowding",
            font="Palatino Linotype",
            font_size=28,
            color=YELLOW
        )

        group_density = VGroup(
            area_eq1,
            area_eq2,
            VGroup(density_eq, density_box),
            density_note
        ).arrange(DOWN, buff=0.55).move_to(DOWN * 0.35)

        self.play(Write(area_eq1), run_time=2.2)
        self.wait(0.9)
        self.play(Write(area_eq2), run_time=2.2)
        self.wait(0.9)
        self.play(Write(density_eq), Create(density_box), run_time=2.2)
        self.wait(0.9)
        self.play(Write(density_note), run_time=2)
        self.wait(2.5)

        self.play(FadeOut(group_density), run_time=1.2)
        self.wait(0.5)


        # 5. Continued Fractions & Fibonacci Numbers

        sub_fib = Text(
            "Continued Fractions",
            font="Palatino Linotype",
            font_size=40,
            color=WHITE
        ).to_edge(UP, buff=0.45)

        self.play(Transform(title, sub_fib), run_time=1.6)
        self.wait(0.6)

        cf_golden = MathTex(
            r"\alpha = \frac{1}{\phi^2} = [0; 2, 1, 1, \ldots] = \frac{1}{2 + \frac{1}{1 + \frac{1}{1 + \cdots}}}",
            font_size=35,
            color=WHITE
        )

        pq_vals = MathTex(
            r"a_0 = 0, \;\; a_1 = 2, \;\; a_2 = a_3 = \cdots = 1",
            font_size=33,
            color=YELLOW
        )

        q_rec = MathTex(
            r"q_0 = 1, \;\; q_1 = 2, \quad q_k = q_{k-1} + q_{k-2}",
            font_size=35,
            color=WHITE
        )

        fib_seq = MathTex(
            r"\text{Fibonacci Denominators: } 1, 2, 3, 5, 8, 13, 21, 34, \ldots",
            font_size=34,
            color=YELLOW
        )

        group_fib = VGroup(
            cf_golden,
            pq_vals,
            q_rec,
            fib_seq
        ).arrange(DOWN, buff=0.52).move_to(DOWN * 0.4)

        self.play(Write(cf_golden), run_time=2.8)
        self.wait(1)
        self.play(Write(pq_vals), run_time=2)
        self.wait(0.8)
        self.play(Write(q_rec), run_time=2.2)
        self.wait(0.8)
        self.play(Write(fib_seq), run_time=2.2)
        self.wait(2.5)

        self.play(FadeOut(group_fib), run_time=1.2)
        self.wait(0.5)


        # 6. Formation of Spiral Families

        spiral_seeds = MathTex(
            r"\theta_n = 2n\pi\alpha, \qquad \theta_{n+q} = 2(n+q)\pi\alpha",
            font_size=36,
            color=WHITE
        )

        delta_theta = MathTex(
            r"\Delta\theta = 2\pi q\alpha",
            font_size=38,
            color=YELLOW
        )

        approx_cond = MathTex(
            r"\text{If } q\alpha \approx p \;\; (p \in \mathbb{Z}) \quad \Rightarrow \quad \Delta\theta \approx 2\pi p",
            font_size=36,
            color=WHITE
        )

        spiral_note = Text(
            "Seeds align nearly radially — forming visible spiral families",
            font="Palatino Linotype",
            font_size=27,
            color=WHITE
        )

        convergents_list = MathTex(
            r"\alpha \approx \frac{p}{q} = \frac{1}{2}, \frac{1}{3}, \frac{2}{5}, \frac{3}{8}, \frac{5}{13}, \frac{8}{21}, \frac{13}{34}, \ldots",
            font_size=36,
            color=YELLOW
        )

        group_spiral = VGroup(
            spiral_seeds,
            delta_theta,
            approx_cond,
            spiral_note,
            convergents_list
        ).arrange(DOWN, buff=0.45).move_to(DOWN * 0.4)

        self.play(Write(spiral_seeds), run_time=2.2)
        self.wait(0.8)
        self.play(Write(delta_theta), run_time=1.8)
        self.wait(0.8)
        self.play(Write(approx_cond), run_time=2.2)
        self.wait(0.8)
        self.play(Write(spiral_note), run_time=2)
        self.wait(0.8)
        self.play(Write(convergents_list), run_time=2.5)
        self.wait(2.5)

        self.play(FadeOut(group_spiral), run_time=1.2)
        self.wait(0.5)


        # 7. Alternative Divergence Angles & Lucas Numbers

        sub_lucas = Text(
            "Divergence Angles",
            font="Palatino Linotype",
            font_size=40,
            color=WHITE
        ).to_edge(UP, buff=0.45)

        self.play(Transform(title, sub_lucas), run_time=1.6)
        self.wait(0.6)

        lucas_alpha = MathTex(
            r"\alpha = \frac{1}{\phi + 2} = \frac{5 - \sqrt{5}}{10} = [0; 3, 1, 1, 1, \ldots]",
            r"\quad \Rightarrow \quad",
            r"\theta \approx 99.502^\circ",
            font_size=33,
            color=WHITE
        )
        lucas_alpha[1].set_color(YELLOW)
        lucas_alpha[2].set_color(YELLOW)

        lucas_conv = MathTex(
            r"\alpha_1 = \frac{1}{3}, \;\; \alpha_2 = \frac{1}{4}, \;\; \alpha_3 = \frac{2}{7}, \;\; \alpha_4 = \frac{3}{11}, \;\; \alpha_5 = \frac{5}{18}, \ldots",
            font_size=34,
            color=WHITE
        )

        lucas_lim = MathTex(
            r"R = \lim_{n\to\infty}\frac{L_{n+1}}{L_n} = 1 + \frac{1}{R}",
            r"\quad \Rightarrow \quad",
            r"R^2 = 1 + R",
            r"\quad \Rightarrow \quad",
            r"R = \phi",
            font_size=35,
            color=WHITE
        )
        lucas_lim[1].set_color(YELLOW)
        lucas_lim[3].set_color(YELLOW)
        lucas_lim[4].set_color(YELLOW)

        lucas_note = Text(
            "Different divergence angles give different spiral counts,\n yet ratios still converge to φ",
            font="Palatino Linotype",
            font_size=25,
            color=WHITE
        )

        group_lucas = VGroup(
            lucas_alpha,
            lucas_conv,
            lucas_lim,
            lucas_note
        ).arrange(DOWN, buff=0.55).move_to(DOWN * 0.4)

        self.play(Write(lucas_alpha), run_time=2.5)
        self.wait(0.9)
        self.play(Write(lucas_conv), run_time=2.5)
        self.wait(0.9)
        self.play(Write(lucas_lim), run_time=2.5)
        self.wait(0.9)
        self.play(Write(lucas_note), run_time=2.2)
        self.wait(2.5)

        self.play(FadeOut(group_lucas), run_time=1.2)
        self.wait(0.5)


        # 8. Noble Numbers

        sub_noble = Text(
            "Noble Numbers",
            font="Palatino Linotype",
            font_size=42,
            color=WHITE
        ).to_edge(UP, buff=0.45)

        self.play(Transform(title, sub_noble), run_time=1.6)
        self.wait(0.6)

        noble_def = MathTex(
            r"\alpha = [a_0; a_1, a_2, \ldots, a_m, ",
            r"1, 1, 1, 1, \ldots",
            r"]",
            font_size=40,
            color=WHITE
        )
        noble_def[1].set_color(YELLOW)

        noble_tail = Text(
            "Continued tail of 1's  ->  denominators eventually follow:",
            font="Palatino Linotype",
            font_size=28,
            color=WHITE
        )

        noble_rec = MathTex(
            r"q_{n+1} = q_n + q_{n-1}",
            font_size=40,
            color=WHITE
        )

        noble_lim = MathTex(
            r"\therefore \quad \lim_{n\to\infty} \frac{q_{n+1}}{q_n} = \phi",
            font_size=44,
            color=YELLOW
        )
        noble_box = SurroundingRectangle(noble_lim, color=YELLOW, buff=0.2)

        group_noble = VGroup(
            noble_def,
            noble_tail,
            noble_rec,
            VGroup(noble_lim, noble_box)
        ).arrange(DOWN, buff=0.55).move_to(DOWN * 0.4)

        self.play(Write(noble_def), run_time=2.5)
        self.wait(1)
        self.play(Write(noble_tail), run_time=2)
        self.wait(0.8)
        self.play(Write(noble_rec), run_time=2)
        self.wait(0.8)
        self.play(Write(noble_lim), Create(noble_box), run_time=2.5)
        self.wait(5)


        # 9. Fade out everything

        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=2
        )

        self.wait(1)

from manim import *
import numpy as np

config.background_color = "#101820"


class clip8(Scene):

    def construct(self):

        # 1. Main heading

        title = Text(
            "Binet's Formula",
            font="Palatino Linotype",
            font_size=39,
            color=WHITE
        )

        title.to_edge(UP, buff=0.45)

        self.play(Write(title), run_time=2)
        self.wait(1)


        # 2. Binet's Formula: Characteristic Equation & Roots

        rec_eq = MathTex(
            r"F_n = F_{n-1} + F_{n-2} \qquad (\text{Assume } F_n = r^n)",
            font_size=35,
            color=WHITE
        )

        char_eq = MathTex(
            r"r^n = r^{n-1} + r^{n-2}",
            r"\quad \Rightarrow \quad",
            r"r^2 = r + 1",
            font_size=36,
            color=WHITE
        )
        char_eq[1].set_color(YELLOW)

        roots_eq = MathTex(
            r"r = \frac{1 \pm \sqrt{5}}{2}",
            r"\quad \Rightarrow \quad",
            r"r_1 = \frac{1 + \sqrt{5}}{2} = \phi, \qquad r_2 = \frac{1 - \sqrt{5}}{2} = \psi",
            font_size=34,
            color=WHITE
        )
        roots_eq[1].set_color(YELLOW)
        roots_eq[2].set_color(YELLOW)

        gen_sol = MathTex(
            r"F_n = \alpha r_1^n + \beta r_2^n = \alpha\left(\frac{1+\sqrt{5}}{2}\right)^n + \beta\left(\frac{1-\sqrt{5}}{2}\right)^n",
            font_size=33,
            color=WHITE
        )

        group1 = VGroup(
            rec_eq,
            char_eq,
            roots_eq,
            gen_sol
        ).arrange(DOWN, buff=0.52).move_to(DOWN * 0.4)

        self.play(Write(rec_eq), run_time=2)
        self.wait(0.8)
        self.play(Write(char_eq), run_time=2.2)
        self.wait(0.8)
        self.play(Write(roots_eq), run_time=2.5)
        self.wait(0.8)
        self.play(Write(gen_sol), run_time=2.5)
        self.wait(2.5)

        self.play(FadeOut(group1), run_time=1.2)
        self.wait(0.5)


        # 3. Binet's Formula & Asymptotic Ratio

        init_eq = MathTex(
            r"F_0 = 0, \;\; F_1 = 1",
            r"\quad \Rightarrow \quad",
            r"\alpha = \frac{1}{\sqrt{5}}, \;\; \beta = -\frac{1}{\sqrt{5}}",
            font_size=35,
            color=WHITE
        )
        init_eq[1].set_color(YELLOW)

        binet_eq = MathTex(
            r"F_n = \frac{\phi^n - \psi^n}{\sqrt{5}}",
            font_size=44,
            color=YELLOW
        )
        binet_box = SurroundingRectangle(binet_eq, color=YELLOW, buff=0.2)

        psi_limit = MathTex(
            r"\psi \approx -0.618 \;\; (|\psi| < 1) \quad \Rightarrow \quad \lim_{n\to\infty} \psi^n = 0 \quad \Rightarrow \quad F_n \sim \frac{\phi^n}{\sqrt{5}}",
            font_size=30,
            color=WHITE
        )

        ratio_lim = MathTex(
            r"\therefore \quad \lim_{n\to\infty} \frac{F_{n+1}}{F_n} = \phi",
            font_size=40,
            color=YELLOW
        )

        group2 = VGroup(
            init_eq,
            VGroup(binet_eq, binet_box),
            psi_limit,
            ratio_lim
        ).arrange(DOWN, buff=0.52).move_to(DOWN * 0.4)

        self.play(Write(init_eq), run_time=2.2)
        self.wait(0.8)
        self.play(Write(binet_eq), Create(binet_box), run_time=2.4)
        self.wait(1)
        self.play(Write(psi_limit), run_time=2.5)
        self.wait(0.8)
        self.play(Write(ratio_lim), run_time=2.2)
        self.wait(2.5)

        self.play(FadeOut(group2), run_time=1.2)
        self.wait(0.5)


        # 4. Coprimality of Consecutive Fibonacci Numbers

        sub_gcd = Text(
            "Consecutive Fibonacci Numbers",
            font="Palatino Linotype",
            font_size=38,
            color=WHITE
        ).to_edge(UP, buff=0.45)

        self.play(Transform(title, sub_gcd), run_time=1.6)
        self.wait(0.6)

        gcd_claim = MathTex(
            r"\text{Claim: } \gcd(F_n, F_{n+1}) = 1",
            font_size=38,
            color=YELLOW
        )

        gcd_step1 = MathTex(
            r"\gcd(F_n, F_{n+1}) = \gcd(F_n, F_n + F_{n-1}) = \gcd(F_n, F_{n-1})",
            font_size=34,
            color=WHITE
        )

        gcd_step2 = MathTex(
            r"= \gcd(F_{n-1} + F_{n-2}, F_{n-1}) = \gcd(F_{n-2}, F_{n-1})",
            font_size=34,
            color=WHITE
        )

        gcd_step3 = MathTex(
            r"= \cdots = \gcd(F_2, F_1) = \gcd(1, 1) = 1",
            font_size=36,
            color=YELLOW
        )
        gcd_box = SurroundingRectangle(gcd_step3, color=YELLOW, buff=0.18)

        group3 = VGroup(
            gcd_claim,
            gcd_step1,
            gcd_step2,
            VGroup(gcd_step3, gcd_box)
        ).arrange(DOWN, buff=0.55).move_to(DOWN * 0.4)

        self.play(Write(gcd_claim), run_time=2)
        self.wait(0.8)
        self.play(Write(gcd_step1), run_time=2.4)
        self.wait(0.8)
        self.play(Write(gcd_step2), run_time=2.4)
        self.wait(0.8)
        self.play(Write(gcd_step3), Create(gcd_box), run_time=2.4)
        self.wait(2.5)

        self.play(FadeOut(group3), run_time=1.2)
        self.wait(0.5)


        # 5. Cassini's Identity (Proof via Binet's Formula)

        sub_cassini = Text(
            "Cassini's Identity",
            font="Palatino Linotype",
            font_size=42,
            color=WHITE
        ).to_edge(UP, buff=0.45)

        self.play(Transform(title, sub_cassini), run_time=1.6)
        self.wait(0.6)

        cassini_stmt = MathTex(
            r"F_{n+1}F_{n-1} - F_n^2 = (-1)^n",
            font_size=40,
            color=YELLOW
        )

        cas_step1 = MathTex(
            r"F_{n+1}F_{n-1} - F_n^2 = \left(\frac{\phi^{n+1}-\psi^{n+1}}{\sqrt{5}}\right)\left(\frac{\phi^{n-1}-\psi^{n-1}}{\sqrt{5}}\right) - \left(\frac{\phi^n-\psi^n}{\sqrt{5}}\right)^2",
            font_size=29,
            color=WHITE
        )

        cas_step2 = MathTex(
            r"= \frac{-(\psi\phi)^{n-1}(\phi^2 + \psi^2 - 2\phi\psi)}{5} = \frac{-(\psi\phi)^{n-1}(\phi - \psi)^2}{5}",
            font_size=32,
            color=WHITE
        )

        cas_step3 = MathTex(
            r"\text{Since } \psi\phi = -1 \text{ and } \phi - \psi = \sqrt{5}: \quad \frac{-(-1)^{n-1}(\sqrt{5})^2}{5} = (-1)^n",
            font_size=32,
            color=YELLOW
        )
        cas_box = SurroundingRectangle(cas_step3, color=YELLOW, buff=0.16)

        group4 = VGroup(
            cassini_stmt,
            cas_step1,
            cas_step2,
            VGroup(cas_step3, cas_box)
        ).arrange(DOWN, buff=0.48).move_to(DOWN * 0.4)

        self.play(Write(cassini_stmt), run_time=2)
        self.wait(0.8)
        self.play(Write(cas_step1), run_time=2.8)
        self.wait(0.8)
        self.play(Write(cas_step2), run_time=2.6)
        self.wait(0.8)
        self.play(Write(cas_step3), Create(cas_box), run_time=2.6)
        self.wait(2.5)

        self.play(FadeOut(group4), run_time=1.2)
        self.wait(0.5)


        # 6. Cassini's Identity via Matrix Determinant

        q_mat = MathTex(
            r"\text{Define } Q = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}, \qquad \det Q = -1",
            font_size=36,
            color=WHITE
        )

        qn_mat = MathTex(
            r"Q^n = \begin{pmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{pmatrix}",
            font_size=38,
            color=YELLOW
        )

        det_eq = MathTex(
            r"\det(Q^n) = (\det Q)^n = (-1)^n",
            font_size=36,
            color=WHITE
        )

        det_res = MathTex(
            r"\therefore \quad F_{n+1}F_{n-1} - F_n^2 = (-1)^n",
            font_size=40,
            color=YELLOW
        )
        det_box = SurroundingRectangle(det_res, color=YELLOW, buff=0.18)

        group5 = VGroup(
            q_mat,
            qn_mat,
            det_eq,
            VGroup(det_res, det_box)
        ).arrange(DOWN, buff=0.52).move_to(DOWN * 0.4)

        self.play(Write(q_mat), run_time=2.2)
        self.wait(0.8)
        self.play(Write(qn_mat), run_time=2.2)
        self.wait(0.8)
        self.play(Write(det_eq), run_time=2)
        self.wait(0.8)
        self.play(Write(det_res), Create(det_box), run_time=2.4)
        self.wait(2.5)

        self.play(FadeOut(group5), run_time=1.2)
        self.wait(0.5)


        # 7. Hyperbolic Conic Locus of (F_n, F_{n+1})

        sub_conic = Text(
            "Locus of Fibonacci Pairs",
            font="Palatino Linotype",
            font_size=38,
            color=WHITE
        ).to_edge(UP, buff=0.45)

        self.play(Transform(title, sub_conic), run_time=1.6)
        self.wait(0.6)

        # Left side: Algebraic derivation
        conic_sub = MathTex(
            r"F_{n+1}(F_{n+1} - F_n) - F_n^2 = (-1)^n",
            font_size=31,
            color=WHITE
        )

        conic_exp = MathTex(
            r"F_{n+1}^2 - F_n F_{n+1} - F_n^2 = (-1)^n",
            font_size=31,
            color=WHITE
        )

        conic_pair = MathTex(
            r"\text{Let } (x, y) = (F_n, F_{n+1}):",
            font_size=31,
            color=YELLOW
        )

        conic_eq = MathTex(
            r"y^2 - xy - x^2 = \pm 1",
            font_size=38,
            color=YELLOW
        )
        conic_box = SurroundingRectangle(conic_eq, color=YELLOW, buff=0.16)

        left_conic = VGroup(
            conic_sub,
            conic_exp,
            conic_pair,
            VGroup(conic_eq, conic_box)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to(LEFT * 3.1 + DOWN * 0.35)

        # Right side: Hyperbola plot with (F_n, F_{n+1}) points
        axes = Axes(
            x_range=[-1, 9, 2],
            y_range=[-1, 14, 2],
            x_length=4.8,
            y_length=4.6,
            axis_config={
                "color": WHITE,
                "include_numbers": True,
                "font_size": 18,
            },
            tips=False
        ).move_to(RIGHT * 3.4 + DOWN * 0.35)

        # y = (x + sqrt(5x^2 + 4))/2  (even n: +1)
        curve_even = axes.plot(
            lambda x: 0.5 * (x + np.sqrt(5 * x**2 + 4)),
            x_range=[0, 8.2],
            color=WHITE,
            stroke_width=2.5
        )

        # y = (x + sqrt(5x^2 - 4))/2  (odd n: -1)
        curve_odd = axes.plot(
            lambda x: 0.5 * (x + np.sqrt(5 * x**2 - 4)),
            x_range=[0.895, 8.2],
            color=YELLOW,
            stroke_width=2.5
        )

        fib_pts = [(1, 1), (1, 2), (2, 3), (3, 5), (5, 8), (8, 13)]
        dots = VGroup(*[
            Dot(axes.c2p(x, y), color=YELLOW, radius=0.065)
            for x, y in fib_pts
        ])

        self.play(Write(conic_sub), run_time=2)
        self.wait(0.6)
        self.play(Write(conic_exp), run_time=2)
        self.wait(0.6)
        self.play(Write(conic_pair), run_time=1.8)
        self.play(Write(conic_eq), Create(conic_box), run_time=2)

        self.play(Create(axes), run_time=1.5)
        self.play(Create(curve_even), Create(curve_odd), run_time=2)
        self.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in dots], lag_ratio=0.15), run_time=2)
        self.wait(3)

        self.play(
            FadeOut(left_conic),
            FadeOut(axes),
            FadeOut(curve_even),
            FadeOut(curve_odd),
            FadeOut(dots),
            run_time=1.2
        )
        self.wait(0.5)


        # 8. Telescoping Fibonacci Series — Slide 1: Setting up the Telescoping Term

        sub_series = Text(
            "Telescoping Fibonacci Series",
            font="Palatino Linotype",
            font_size=40,
            color=WHITE
        ).to_edge(UP, buff=0.45)

        self.play(Transform(title, sub_series), run_time=1.6)
        self.wait(0.6)

        tel_cassini = MathTex(
            r"\text{Recall Cassini's Identity:} \qquad F_{n+1}F_{n-1} - F_n^2 = (-1)^n",
            font_size=35,
            color=WHITE
        )

        tel_div_note = MathTex(
            r"\text{Divide both sides by } F_n F_{n+1}:",
            font_size=33,
            color=YELLOW
        )

        tel_div_step1 = MathTex(
            r"\frac{F_{n+1}F_{n-1} - F_n^2}{F_n F_{n+1}} = \frac{(-1)^n}{F_n F_{n+1}}",
            r"\quad \Rightarrow \quad",
            r"\frac{F_{n-1}}{F_n} - \frac{F_n}{F_{n+1}} = \frac{(-1)^n}{F_n F_{n+1}}",
            font_size=33,
            color=WHITE
        )
        tel_div_step1[1].set_color(YELLOW)

        tel_div_step2 = MathTex(
            r"\frac{(-1)^{n+1}}{F_n F_{n+1}} = \frac{F_n}{F_{n+1}} - \frac{F_{n-1}}{F_n}",
            font_size=38,
            color=YELLOW
        )
        tel_div_box = SurroundingRectangle(tel_div_step2, color=YELLOW, buff=0.18)

        group6_slide1 = VGroup(
            tel_cassini,
            tel_div_note,
            tel_div_step1,
            VGroup(tel_div_step2, tel_div_box)
        ).arrange(DOWN, buff=0.52).move_to(DOWN * 0.4)

        self.play(Write(tel_cassini), run_time=2.2)
        self.wait(0.8)
        self.play(Write(tel_div_note), run_time=1.8)
        self.wait(0.6)
        self.play(Write(tel_div_step1), run_time=2.6)
        self.wait(0.8)
        self.play(Write(tel_div_step2), Create(tel_div_box), run_time=2.4)
        self.wait(2.5)

        self.play(FadeOut(group6_slide1), run_time=1.2)
        self.wait(0.5)


        # 9. Telescoping Fibonacci Series — Slide 2: Evaluating the Infinite Sum

        sum_setup = MathTex(
            r"S = \sum_{n=1}^{\infty} \frac{(-1)^{n+1}}{F_n F_{n+1}} = \sum_{n=1}^{\infty} \left(\frac{F_n}{F_{n+1}} - \frac{F_{n-1}}{F_n}\right)",
            font_size=35,
            color=WHITE
        )

        sum_expand = MathTex(
            r"= \left(\frac{F_1}{F_2} - \frac{F_0}{F_1}\right) + \left(\frac{F_2}{F_3} - \frac{F_1}{F_2}\right) + \cdots + \lim_{n\to\infty}\left(\frac{F_n}{F_{n+1}} - \frac{F_{n-1}}{F_n}\right)",
            font_size=26,
            color=WHITE
        )

        sum_limit = MathTex(
            r"= \lim_{n\to\infty}\frac{F_n}{F_{n+1}} - \frac{F_0}{F_1} = \frac{1}{\phi} - 0 = \phi - 1",
            font_size=36,
            color=WHITE
        )

        series_final = MathTex(
            r"S = \sum_{n=1}^{\infty} \frac{(-1)^{n+1}}{F_n F_{n+1}} = \phi - 1 = [0; 1, 1, 1, \ldots]",
            font_size=38,
            color=YELLOW
        )
        series_box = SurroundingRectangle(series_final, color=YELLOW, buff=0.2)

        group6_slide2 = VGroup(
            sum_setup,
            sum_expand,
            sum_limit,
            VGroup(series_final, series_box)
        ).arrange(DOWN, buff=0.52).move_to(DOWN * 0.4)

        self.play(Write(sum_setup), run_time=2.4)
        self.wait(0.8)
        self.play(Write(sum_expand), run_time=2.8)
        self.wait(0.8)
        self.play(Write(sum_limit), run_time=2.4)
        self.wait(0.8)
        self.play(Write(series_final), Create(series_box), run_time=2.6)
        self.wait(5)


        # 10. Fade out everything

        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=2
        )

        self.wait(1)

from manim import *
import numpy as np

config.background_color = "#101820"

FONT = "Palatino Linotype"
PHI = (1 + np.sqrt(5)) / 2
BG = "#101820"


# ----------------------------------------------------------------------
# Small layout helpers (white + yellow only)
# ----------------------------------------------------------------------
def card(content, color=WHITE, buff=0.3, fill=0.06, corner=0.18,
         min_width=0, stroke=2.5):
    """Rounded card around `content`; returns VGroup(box, content)."""
    w = max(content.width + 2 * buff, min_width)
    h = content.height + 1.6 * buff
    box = RoundedRectangle(corner_radius=corner, width=w, height=h,
                           color=color, stroke_width=stroke)
    box.set_fill(color, fill)
    box.move_to(content.get_center())
    return VGroup(box, content)


def link(a, b, color=WHITE, vertical=True):
    """Arrow joining two cards."""
    if vertical:
        s, e = a.get_bottom(), b.get_top()
    else:
        s, e = a.get_right(), b.get_left()
    return Arrow(s, e, buff=0.1, color=color, stroke_width=4,
                 tip_length=0.2, max_tip_length_to_length_ratio=0.5,
                 max_stroke_width_to_length_ratio=20)


def txt(s, size=28, color=WHITE, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)


class clip9(Scene):

    def construct(self):

        # ---------------------------------------------------------
        # HELPER: FIT CONTENT
        # ---------------------------------------------------------

        def fit_group(group, max_width=12.5, max_height=5.8):
            group.arrange(DOWN, buff=0.35, center=True)

            scale_factor = min(
                max_width / max(group.width, 0.001),
                max_height / max(group.height, 0.001),
                1.0
            )

            group.scale(scale_factor)
            group.move_to(DOWN * 0.35)

            return group

        # ---------------------------------------------------------
        # HELPER: SECTION TITLE
        # ---------------------------------------------------------

        def change_title(new_title):

            heading = Text(
                new_title,
                font="Palatino Linotype",
                font_size=36,
                color=WHITE
            ).to_edge(UP, buff=0.45)

            self.play(
                Transform(title, heading),
                run_time=1.3
            )

            self.wait(0.5)

        # ---------------------------------------------------------
        # HELPER: FADE EVERYTHING EXCEPT THE HEADING
        # ---------------------------------------------------------

        def clear_section(run_time=1.2):
            others = [m for m in self.mobjects if m is not title]
            self.play(*[FadeOut(m) for m in others], run_time=run_time)
            self.wait(0.5)

        # ---------------------------------------------------------
        # 1. MAIN HEADING
        # ---------------------------------------------------------

        title = Text(
            "Fibonacci Divisibility Property",
            font="Palatino Linotype",
            font_size=36,
            color=WHITE
        )

        title.to_edge(UP, buff=0.45)

        self.play(Write(title), run_time=2)
        self.wait(1)

      # 2. Addition Identity & Induction Steps

        add_id = MathTex(
            r"F_{m+n}=F_{m-1}F_n+F_mF_{n+1}",
            font_size=38,
            color=WHITE
        )

        add_box = SurroundingRectangle(
            add_id,
            color=YELLOW,
            buff=0.16
        )

        base_case = MathTex(
            r"\text{Base Case }(n=0):",
            r"\quad F_m=F_{m-1}F_0+F_mF_1",
            font_size=30,
            color=WHITE
        )

        base_result = MathTex(
            r"=F_{m-1}(0)+F_m(1)=F_m",
            font_size=34,
            color=YELLOW
        )

        ind_hyp = MathTex(
            "Assume true for n",
            font_size=32,
            color=WHITE
        )

        ind_step = MathTex(
            r"\text{Prove for }n+1",
            font_size=34,
            color=YELLOW
        )

        group1 = VGroup(
            VGroup(add_id, add_box),
            base_case,
            base_result,
            ind_hyp,
            ind_step
        ).arrange(DOWN, buff=0.48).move_to(DOWN * 0.4)

        self.play(
            Write(add_id),
            Create(add_box),
            run_time=2.2
        )
        self.wait(0.8)

        self.play(Write(base_case), run_time=2)
        self.wait(0.6)

        self.play(Write(base_result), run_time=2)
        self.wait(0.8)

        self.play(Write(ind_hyp), run_time=2)
        self.wait(0.8)

        self.play(Write(ind_step), run_time=2)
        self.wait(2.5)

        self.play(FadeOut(group1), run_time=1.2)
        self.wait(0.5)


        # =========================================================
        # 3. INDUCTIVE STEP
        # =========================================================

        ind_title = Text(
            "Inductive Step",
            font="Palatino Linotype",
            font_size=32,
            color=YELLOW
        )

        step1 = MathTex(
            r"F_{m+n+1}=F_{m+n}+F_{m+n-1}",
            font_size=36,
            color=WHITE
        )

        step2 = MathTex(
            r"=(F_{m-1}F_n+F_mF_{n+1})",
            r"+(F_{m-1}F_{n-1}+F_mF_n)",
            font_size=32,
            color=WHITE
        )

        step3 = MathTex(
            r"=F_{m-1}(F_n+F_{n-1})",
            r"+F_m(F_{n+1}+F_n)",
            font_size=34,
            color=WHITE
        )

        step4 = MathTex(
            r"=F_{m-1}F_{n+1}+F_mF_{n+2}",
            font_size=38,
            color=YELLOW
        )

        step4_box = SurroundingRectangle(
            step4,
            color=YELLOW,
            buff=0.16
        )

        group2 = VGroup(
            ind_title,
            step1,
            step2,
            step3,
            VGroup(step4, step4_box)
        )

        fit_group(group2)

        self.play(Write(ind_title), run_time=1.5)
        self.wait(0.5)

        self.play(Write(step1), run_time=2)
        self.wait(0.5)

        self.play(Write(step2), run_time=2.2)
        self.wait(0.5)

        self.play(Write(step3), run_time=2.2)
        self.wait(0.5)

        self.play(
            Write(step4),
            Create(step4_box),
            run_time=2.2
        )

        self.wait(2.5)

        self.play(FadeOut(group2), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 4. DIVISIBILITY PROOF
        # =========================================================

        div_setup = MathTex(
            r"m\mid n\Rightarrow n=km",
            font_size=38,
            color=WHITE
        )

        k_base = MathTex(
            r"k=1:\quad F_m\mid F_m",
            font_size=36,
            color=WHITE
        )

        k_ind1 = MathTex(
            r"\text{Assume }F_m\mid F_{km}",
            font_size=34,
            color=YELLOW
        )

        k_ind2 = MathTex(
            r"F_{(k+1)m}=F_{km+m}",
            font_size=36,
            color=WHITE
        )

        k_ind3 = MathTex(
            r"=F_{m-1}F_{km}+F_mF_{km+1}",
            font_size=34,
            color=WHITE
        )

        k_ind4 = MathTex(
            r"F_m\mid F_{(k+1)m}",
            font_size=38,
            color=YELLOW
        )

        div_final = MathTex(
            r"\boxed{m\mid n\Rightarrow F_m\mid F_n}",
            font_size=42,
            color=YELLOW
        )

        div_box = SurroundingRectangle(
            div_final,
            color=YELLOW,
            buff=0.18
        )

        group3 = VGroup(
            div_setup,
            k_base,
            k_ind1,
            k_ind2,
            k_ind3,
            k_ind4,
            VGroup(div_final, div_box)
        )

        fit_group(group3)

        self.play(Write(div_setup), run_time=2)
        self.wait(0.6)

        self.play(Write(k_base), run_time=1.8)
        self.wait(0.6)

        self.play(Write(k_ind1), run_time=2)
        self.wait(0.6)

        self.play(Write(k_ind2), run_time=2)
        self.wait(0.6)

        self.play(Write(k_ind3), run_time=2.2)
        self.wait(0.6)

        self.play(Write(k_ind4), run_time=2)
        self.wait(0.6)

        self.play(
            Write(div_final),
            Create(div_box),
            run_time=2.2
        )

        self.wait(2.5)

        self.play(FadeOut(group3), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 5. LUCAS & PELL   (unchanged)
        # =========================================================

        change_title("Pell-type Equation")

        lucas_seq = MathTex(
            r"L_n:\quad 1,3,4,7,11,18,\ldots",
            font_size=38,
            color=YELLOW
        )

        binet_pair = MathTex(
            r"L_n=\phi^n+\psi^n",
            r"\qquad",
            r"\sqrt5F_n=\phi^n-\psi^n",
            font_size=36,
            color=WHITE
        )

        pell_step1 = MathTex(
            r"L_n^2-5F_n^2",
            r"=(\phi^n+\psi^n)^2",
            r"-(\phi^n-\psi^n)^2",
            font_size=34,
            color=WHITE
        )

        pell_step2 = MathTex(
            r"=4\phi^n\psi^n",
            font_size=38,
            color=WHITE
        )

        pell_final = MathTex(
            r"\boxed{L_n^2-5F_n^2=4(-1)^n}",
            font_size=44,
            color=YELLOW
        )

        pell_box = SurroundingRectangle(
            pell_final,
            color=YELLOW,
            buff=0.2
        )

        pell_note = MathTex(
            r"L_n^2-5F_n^2=\pm4",
            font_size=38,
            color=WHITE
        )

        group4 = VGroup(
            lucas_seq,
            binet_pair,
            pell_step1,
            pell_step2,
            VGroup(pell_final, pell_box),
            pell_note
        )

        fit_group(group4)

        self.play(Write(lucas_seq), run_time=2)
        self.wait(0.6)

        self.play(Write(binet_pair), run_time=2.2)
        self.wait(0.6)

        self.play(Write(pell_step1), run_time=2.2)
        self.wait(0.6)

        self.play(Write(pell_step2), run_time=2)
        self.wait(0.6)

        self.play(
            Write(pell_final),
            Create(pell_box),
            run_time=2.2
        )

        self.wait(0.8)

        self.play(Write(pell_note), run_time=2)
        self.wait(3)

        self.play(FadeOut(group4), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 6. DIOPHANTINE EQUATIONS  (statement + lattice picture)
        # =========================================================

        change_title("Diophantine Equations")

        dio1 = MathTex(r"P(x_1,x_2,\ldots,x_n)=0",
                       font_size=40, color=WHITE)
        dio2 = MathTex(r"x_1,x_2,\ldots,x_n\in\mathbb Z",
                       font_size=36, color=YELLOW)
        dio_card = card(VGroup(dio1, dio2).arrange(DOWN, buff=0.4),
                        WHITE, buff=0.35)
        dio_card.move_to(LEFT * 3.6 + UP * 1.35)

        dio3 = MathTex(r"x^2+y^2=25", font_size=46, color=WHITE)
        dio3.move_to(LEFT * 3.6 + DOWN * 0.55)
        dio4 = txt("Integer solutions?", 30, YELLOW)
        dio4.move_to(LEFT * 3.6 + DOWN * 1.5)
        dio_note = txt("polynomial equations,\nwhole-number answers only",
                       20, WHITE, line_spacing=0.8)
        dio_note.set_opacity(0.75).move_to(LEFT * 3.6 + DOWN * 2.6)

        axes = Axes(
            x_range=[-6, 6, 1], y_range=[-6, 6, 1],
            x_length=5.0, y_length=5.0,
            axis_config={"color": WHITE, "stroke_width": 1.5,
                         "include_ticks": False, "include_tip": False},
        ).move_to(RIGHT * 3.4 + DOWN * 0.15)

        lattice = VGroup(*[
            Dot(axes.c2p(i, j), radius=0.022, color=WHITE).set_opacity(0.3)
            for i in range(-6, 7) for j in range(-6, 7)
        ])

        r_px = np.linalg.norm(axes.c2p(5, 0) - axes.c2p(0, 0))
        circle = Circle(radius=r_px, color=WHITE, stroke_width=3)
        circle.move_to(axes.c2p(0, 0))

        sols = [(5, 0), (-5, 0), (0, 5), (0, -5)]
        for a, b in [(3, 4), (4, 3)]:
            for sx in (1, -1):
                for sy in (1, -1):
                    sols.append((sx * a, sy * b))
        sol_dots = VGroup(*[
            Dot(axes.c2p(x, y), radius=0.09, color=YELLOW) for x, y in sols
        ])
        count_lab = txt("12 integer points", 24, YELLOW)
        count_lab.next_to(axes, DOWN, buff=0.12)

        self.play(Create(dio_card[0]), Write(dio1), run_time=2)
        self.wait(0.4)
        self.play(Write(dio2), run_time=1.8)
        self.wait(0.5)

        self.play(Create(axes), FadeIn(lattice), FadeIn(dio_note),
                  run_time=1.6)
        self.play(Write(dio3), run_time=1.6)
        self.play(Create(circle), run_time=1.6)
        self.play(Write(dio4), run_time=1.2)
        self.play(LaggedStart(*[GrowFromCenter(d) for d in sol_dots],
                              lag_ratio=0.12), run_time=2.4)
        self.play(Write(count_lab), run_time=1.2)
        self.wait(3)

        clear_section()

        # =========================================================
        # 7. HILBERT'S TENTH  (the black-box question)
        # =========================================================

        change_title("Hilbert's Tenth Problem")

        year = txt("one of Hilbert's 23 problems · 1900", 24, WHITE)
        year.set_opacity(0.8).move_to(UP * 2.55)

        inp_math = MathTex(r"P(x_1,\ldots,x_n)=0", font_size=30,
                           color=WHITE)
        inp = card(inp_math, WHITE, buff=0.3).move_to(LEFT * 4.7 + UP * 0.2)
        inp_lab = txt("input", 20, WHITE).set_opacity(0.7)
        inp_lab.next_to(inp, UP, buff=0.15)

        algo_in = VGroup(txt("Algorithm", 34, YELLOW),
                         txt("?", 64, YELLOW)).arrange(DOWN, buff=0.05)
        algo = card(algo_in, YELLOW, buff=0.32, fill=0.1, min_width=3.2,
                    stroke=3.5).move_to(LEFT * 0.2 + UP * 0.2)

        yes_c = VGroup(
            txt("YES", 30, YELLOW),
            MathTex(r"\exists\,x_1,\ldots,x_n\in\mathbb Z",
                    font_size=28, color=YELLOW)
        ).arrange(DOWN, buff=0.15)
        yes = card(yes_c, YELLOW, buff=0.28, fill=0.1)
        yes.move_to(RIGHT * 4.9 + UP * 1.35)

        no_c = VGroup(txt("NO", 30, WHITE),
                      txt("no integer solution", 22, WHITE)
                      ).arrange(DOWN, buff=0.15)
        no = card(no_c, WHITE, buff=0.28).move_to(RIGHT * 4.9 + DOWN * 0.95)

        a_in = link(inp, algo, WHITE, vertical=False)
        a_yes = link(algo, yes, YELLOW, vertical=False)
        a_no = link(algo, no, WHITE, vertical=False)

        question = txt("Is there ONE procedure that always answers "
                       "in finite time?", 30, YELLOW)
        question.move_to(DOWN * 2.6)

        self.play(Write(year), run_time=1.5)
        self.play(Create(inp[0]), Write(inp_math), FadeIn(inp_lab),
                  run_time=1.8)
        self.play(GrowArrow(a_in), run_time=0.8)
        self.play(GrowFromCenter(algo), run_time=1.2)
        self.play(Indicate(algo_in[1], color=YELLOW, scale_factor=1.4),
                  run_time=1.2)
        self.play(GrowArrow(a_yes), GrowArrow(a_no), run_time=0.9)
        self.play(FadeIn(yes, shift=LEFT * 0.2), FadeIn(no, shift=LEFT * 0.2),
                  run_time=1.2)
        self.wait(0.5)
        self.play(Write(question), run_time=2.2)
        self.wait(3)

        clear_section()

        # =========================================================
        # 8. PELL-TYPE EQUATIONS   (unchanged)
        # =========================================================

        change_title("Pell-Type Equations")

        pell8_1 = MathTex(
            r"L_{2n}^2-5F_{2n}^2=4",
            font_size=46,
            color=YELLOW
        )

        pell8_2 = MathTex(
            r"x^2-Dy^2=1",
            font_size=42,
            color=WHITE
        )

        pell8_3 = MathTex(
            r"(L_{2n},F_{2n})",
            font_size=42,
            color=WHITE
        )

        pell8_4 = MathTex(
            r"\text{Integer solutions}",
            font_size=36,
            color=YELLOW
        )

        group7 = VGroup(
            pell8_1,
            pell8_2,
            pell8_3,
            pell8_4
        )

        fit_group(group7)

        self.play(Write(pell8_1), run_time=2)
        self.wait(0.6)

        self.play(Write(pell8_2), run_time=2)
        self.wait(0.6)

        self.play(Write(pell8_3), run_time=2)
        self.wait(0.6)

        self.play(Write(pell8_4), run_time=2)
        self.wait(3)

        self.play(FadeOut(group7), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 9. EXPONENTIAL GROWTH  (bars + curve)
        # =========================================================

        change_title("Exponential Growth")

        growth1 = MathTex(r"F_n\sim\frac{\phi^n}{\sqrt5}",
                          font_size=56, color=YELLOW)
        g_card = card(growth1, YELLOW, buff=0.35, fill=0.1)
        g_card.move_to(LEFT * 3.7 + UP * 1.2)
        growth2 = MathTex(r"\phi=\frac{1+\sqrt5}{2}\approx1.618",
                          font_size=38, color=WHITE)
        growth2.move_to(LEFT * 3.7 + DOWN * 0.35)
        g_tag = txt("Exponential growth:\nthe missing ingredient", 26, YELLOW,
                    line_spacing=0.9).move_to(LEFT * 3.7 + DOWN * 1.9)

        g_axes = Axes(
            x_range=[0, 11, 1], y_range=[0, 60, 10],
            x_length=6.2, y_length=4.0,
            axis_config={"color": WHITE, "stroke_width": 2,
                         "include_ticks": False, "include_tip": False},
        ).move_to(RIGHT * 3.6 + DOWN * 0.3)
        x_lab = MathTex("n", font_size=30, color=WHITE).next_to(
            g_axes.x_axis.get_end(), DOWN, buff=0.15)
        y_lab = MathTex("F_n", font_size=30, color=WHITE).next_to(
            g_axes.y_axis.get_end(), LEFT, buff=0.15)

        fibs = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        unit_x = g_axes.c2p(1, 0)[0] - g_axes.c2p(0, 0)[0]
        bars = VGroup()
        idx = VGroup()
        for n, f in enumerate(fibs, start=1):
            h = g_axes.c2p(0, f)[1] - g_axes.c2p(0, 0)[1]
            bar = Rectangle(width=unit_x * 0.6, height=h, color=WHITE,
                            stroke_width=2)
            bar.set_fill(WHITE, 0.25)
            bar.move_to(g_axes.c2p(n, 0), aligned_edge=DOWN)
            bars.add(bar)
            idx.add(MathTex(str(n), font_size=18, color=WHITE)
                    .next_to(g_axes.c2p(n, 0), DOWN, buff=0.1))

        curve = g_axes.plot(lambda x: PHI ** x / np.sqrt(5),
                            x_range=[0.5, 10.1], color=YELLOW,
                            stroke_width=4)
        fib_row = txt("1, 1, 2, 3, 5, 8, 13, 21, 34, 55 …", 22, WHITE)
        fib_row.set_opacity(0.85).move_to(RIGHT * 3.6 + DOWN * 3.05)

        self.play(Create(g_card[0]), Write(growth1), run_time=2)
        self.wait(0.4)
        self.play(Write(growth2), run_time=1.8)
        self.play(Create(g_axes), FadeIn(x_lab), FadeIn(y_lab), FadeIn(idx),
                  run_time=1.4)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars],
                              lag_ratio=0.15), run_time=2.4)
        self.play(Create(curve), run_time=2)
        self.play(Write(g_tag), FadeIn(fib_row), run_time=1.6)
        self.wait(3)

        clear_section()

        # =========================================================
        # 10. MATIYASEVICH'S CONTRIBUTION
        # =========================================================

        change_title("Matiyasevich's Contribution")

        mati_tag = txt("Yuri Matiyasevich · 1970", 22, WHITE)
        mati_tag.set_opacity(0.8).move_to(UP * 2.6)

        mati1 = MathTex(r"v=F_{2u}", font_size=54, color=YELLOW)
        m_card1 = card(mati1, YELLOW, buff=0.3, fill=0.1, min_width=4.6)

        mati2 = MathTex(r"\exists\,x_1,\ldots,x_k", font_size=36,
                        color=WHITE)
        mati3 = MathTex(r"P(u,v,x_1,\ldots,x_k)=0", font_size=40,
                        color=WHITE)
        m_card2 = card(VGroup(mati2, mati3).arrange(DOWN, buff=0.22),
                       WHITE, buff=0.3, min_width=4.6)

        mati4 = MathTex(r"v=F_{2u}\iff\text{Diophantine}", font_size=38,
                        color=YELLOW)
        m_card3 = card(mati4, YELLOW, buff=0.3, fill=0.1, min_width=4.6,
                       stroke=3.5)

        m_stack = VGroup(m_card1, m_card2, m_card3).arrange(DOWN, buff=0.7)
        m_stack.move_to(DOWN * 0.35)

        m_arr1 = link(m_card1, m_card2, YELLOW)
        m_arr2 = link(m_card2, m_card3, WHITE)
        m_side = txt("via Pell-type equations\n+ the divisibility property",
                     22, WHITE, line_spacing=0.85).set_opacity(0.85)
        m_side.next_to(m_arr1, RIGHT, buff=0.4)

        self.play(FadeIn(mati_tag), run_time=1)
        self.play(Create(m_card1[0]), Write(mati1), run_time=1.8)
        self.wait(0.4)
        self.play(GrowArrow(m_arr1), FadeIn(m_side), run_time=1.2)
        self.play(Create(m_card2[0]), Write(mati2), Write(mati3),
                  run_time=2.4)
        self.wait(0.4)
        self.play(GrowArrow(m_arr2), run_time=0.8)
        self.play(Create(m_card3[0]), Write(mati4), run_time=2)
        self.play(Indicate(m_card3[0], color=YELLOW, scale_factor=1.05),
                  run_time=1.2)
        self.wait(3)

        clear_section()

        # =========================================================
        # 11. DPRM THEOREM
        # =========================================================

        change_title("DPRM Theorem")

        names = txt("Davis · Putnam · Robinson · Matiyasevich", 24, YELLOW)
        names.move_to(UP * 2.55)
        dprm1 = MathTex(r"S\subseteq\mathbb N", font_size=44, color=WHITE)
        dprm1.move_to(UP * 1.75)

        l_title = txt("Recursively enumerable", 28, WHITE)
        l_math = MathTex(r"S=\{\,n_1,n_2,n_3,\ldots\,\}", font_size=36,
                         color=WHITE)
        l_note = txt("a program lists every member of S", 20, WHITE)
        l_note.set_opacity(0.8)
        left_card = card(VGroup(l_title, l_math, l_note).arrange(
            DOWN, buff=0.28), WHITE, buff=0.32, min_width=4.9)
        left_card.move_to(LEFT * 3.7 + DOWN * 0.1)

        r_title = txt("Diophantine", 28, YELLOW)
        r_math1 = MathTex(r"n\in S\iff\exists\,x_1,\ldots,x_k\in\mathbb Z",
                          font_size=30, color=WHITE)
        r_math2 = MathTex(r"D(n,x_1,\ldots,x_k)=0", font_size=34,
                          color=YELLOW)
        right_card = card(VGroup(r_title, r_math1, r_math2).arrange(
            DOWN, buff=0.28), YELLOW, buff=0.32, fill=0.1, min_width=4.9,
            stroke=3.5)
        right_card.move_to(RIGHT * 3.7 + DOWN * 0.1)

        equiv = MathTex(r"\Longleftrightarrow", font_size=64, color=YELLOW)
        equiv.move_to(DOWN * 0.1)

        d_cap1 = txt("Every computable listing is secretly "
                     "an integer-root problem", 26, YELLOW)
        d_cap1.move_to(DOWN * 2.55)
        d_cap2 = txt("Matiyasevich closed the gap using Fibonacci growth",
                     22, WHITE).set_opacity(0.8)
        d_cap2.move_to(DOWN * 3.15)

        self.play(FadeIn(names), Write(dprm1), run_time=2)
        self.wait(0.4)
        self.play(Create(left_card[0]), Write(l_title), run_time=1.6)
        self.play(Write(l_math), run_time=1.6)
        self.play(FadeIn(l_note), run_time=1)
        self.wait(0.4)
        self.play(Write(equiv), run_time=1.4)
        self.play(Create(right_card[0]), Write(r_title), run_time=1.6)
        self.play(Write(r_math1), run_time=2)
        self.play(Write(r_math2), run_time=1.6)
        self.wait(0.5)
        self.play(Write(d_cap1), run_time=2.2)
        self.play(FadeIn(d_cap2), run_time=1.2)
        self.wait(3)

        clear_section()

        # =========================================================
        # 12. HALTING PROBLEM
        # =========================================================

        change_title("Halting Problem")

        halt_def = MathTex(
            r"K=\{\,n:\ \text{program }n\text{ halts}\,\}",
            font_size=36, color=WHITE
        ).move_to(UP * 2.45)

        lane_ys = [1.35, 0.68, 0.01, -0.66]
        track_w, track_x0 = 4.0, -5.0
        specs = [  # n, fill fraction, duration, halts?
            (1, 1.0, 1.6, True),
            (2, 0.55, 4.2, False),
            (3, 1.0, 2.8, True),
            (4, 1.0, 4.0, True),
        ]

        k_box = RoundedRectangle(corner_radius=0.2, width=3.2, height=2.5,
                                 color=YELLOW, stroke_width=3)
        k_box.set_fill(YELLOW, 0.06).move_to([4.5, 0.3, 0])
        k_label = MathTex("K", font_size=40, color=YELLOW)
        k_label.move_to([4.5, 1.15, 0])
        slots = [np.array([4.5, 0.6, 0]), np.array([4.5, 0.15, 0]),
                 np.array([4.5, -0.3, 0])]

        lane_static, lane_tasks = VGroup(), []
        slot_i = 0
        for (n, frac, rt, halts), y in zip(specs, lane_ys):
            lab = MathTex(f"n={n}", font_size=28, color=WHITE)
            lab.move_to([-5.95, y, 0])
            track = RoundedRectangle(corner_radius=0.1, width=track_w,
                                     height=0.26, color=WHITE,
                                     stroke_width=2)
            track.move_to([track_x0 + track_w / 2, y, 0])
            lane_static.add(lab, track)

            fill = Rectangle(width=track_w * frac, height=0.26,
                             color=YELLOW, stroke_width=0)
            fill.set_fill(YELLOW, 0.85)
            fill.move_to([track_x0 + track_w * frac / 2, y, 0])

            end_x = track_x0 + track_w
            grow = GrowFromEdge(fill, LEFT, run_time=rt, rate_func=linear)
            if halts:
                status = txt("halts", 22, YELLOW)
                status.move_to([end_x + 0.95, y, 0])
                token = MathTex(str(n), font_size=30, color=YELLOW)
                token.move_to([end_x + 0.4, y, 0])
                lane_tasks.append(Succession(
                    grow,
                    FadeIn(status, run_time=0.3),
                    FadeIn(token, run_time=0.2),
                    token.animate(run_time=0.9).move_to(slots[slot_i]),
                ))
                slot_i += 1
            else:
                status = VGroup(
                    MathTex(r"\infty", font_size=30, color=WHITE),
                    txt("running", 22, WHITE)
                ).arrange(RIGHT, buff=0.15)
                status.move_to([end_x + 1.0, y, 0])
                lane_tasks.append(Succession(
                    grow, FadeIn(status, run_time=0.3)
                ))

        vdots = MathTex(r"\vdots", font_size=36, color=YELLOW)
        vdots.move_to([4.5, -0.75, 0])

        h_cap = txt("Run every program in parallel —\n"
                    "list n the moment program n halts", 22, WHITE,
                    line_spacing=0.9).set_opacity(0.85)
        h_cap.move_to(LEFT * 3.0 + DOWN * 1.75)

        hcard1 = card(txt("K is recursively enumerable", 24, WHITE),
                      WHITE, buff=0.28)
        dprm_arrow = VGroup(
            Arrow(LEFT * 0.7, RIGHT * 0.7, buff=0, color=YELLOW,
                  stroke_width=4, tip_length=0.2,
                  max_stroke_width_to_length_ratio=20),
            txt("DPRM", 20, YELLOW)
        ).arrange(DOWN, buff=0.05)
        hcard2 = card(
            MathTex(r"n\in K\iff D(n,x_1,\ldots,x_k)=0", font_size=32,
                    color=YELLOW),
            YELLOW, buff=0.28, fill=0.1, stroke=3.5)
        h_row = VGroup(hcard1, dprm_arrow, hcard2).arrange(RIGHT, buff=0.3)
        h_row.move_to(DOWN * 3.1)

        self.play(Write(halt_def), run_time=2)
        self.wait(0.4)
        self.play(FadeIn(lane_static), Create(k_box), FadeIn(k_label),
                  run_time=1.4)
        self.play(*lane_tasks)            # parallel simulation
        self.play(FadeIn(vdots), FadeIn(h_cap), run_time=1.2)
        self.wait(0.6)
        self.play(FadeIn(hcard1, shift=UP * 0.2), run_time=1.2)
        self.play(GrowArrow(dprm_arrow[0]), Write(dprm_arrow[1]),
                  run_time=1)
        self.play(FadeIn(hcard2, shift=UP * 0.2), run_time=1.4)
        self.wait(3)

        clear_section()

        # =========================================================
        # 13. CONTRADICTION
        # =========================================================

        change_title("Contradiction")

        c1 = card(txt("Assume H10 is decidable", 28, WHITE),
                  WHITE, buff=0.3, min_width=5.4)
        c2 = card(VGroup(
            txt("Feed this into the algorithm:", 24, WHITE),
            MathTex(r"D(n,x_1,\ldots,x_k)=0", font_size=34, color=WHITE)
        ).arrange(DOWN, buff=0.18), WHITE, buff=0.3, min_width=5.4)
        c3 = card(txt("Now we could decide whether\nany program n halts!",
                      26, YELLOW, line_spacing=0.9),
                  YELLOW, buff=0.3, fill=0.1, min_width=5.4)
        col = VGroup(c1, c2, c3).arrange(DOWN, buff=0.65)
        col.move_to(LEFT * 3.9 + DOWN * 0.2)

        col_a1 = link(c1, c2, WHITE)
        col_a2 = link(c2, c3, YELLOW)

        turing = card(VGroup(
            txt("Alan Turing · 1936", 22, WHITE),
            txt("The Halting Problem\nis undecidable", 32, YELLOW,
                line_spacing=0.9)
        ).arrange(DOWN, buff=0.25), YELLOW, buff=0.35, fill=0.12,
            min_width=4.8, stroke=3.5)
        turing.move_to(RIGHT * 4.2 + UP * c2.get_center()[1])

        clash = DoubleArrow(c3.get_right(), turing.get_left(), buff=0.12,
                            color=WHITE, stroke_width=4, tip_length=0.2,
                            max_tip_length_to_length_ratio=0.3,
                            max_stroke_width_to_length_ratio=20)
        mid = clash.get_center()
        ring = Circle(radius=0.45, color=YELLOW, stroke_width=3)
        ring.set_fill(BG, 1).move_to(mid)
        cross = VGroup(Line(UL * 0.28, DR * 0.28),
                       Line(UR * 0.28, DL * 0.28))
        cross.set_stroke(YELLOW, 9).move_to(mid)
        contra = txt("Contradiction!", 38, YELLOW)
        contra.move_to(RIGHT * 4.2 + DOWN * 1.9)

        self.play(Create(c1[0]), Write(c1[1]), run_time=1.8)
        self.wait(0.4)
        self.play(GrowArrow(col_a1), run_time=0.7)
        self.play(Create(c2[0]), Write(c2[1]), run_time=2)
        self.wait(0.4)
        self.play(GrowArrow(col_a2), run_time=0.7)
        self.play(Create(c3[0]), Write(c3[1]), run_time=2)
        self.wait(0.6)
        self.play(FadeIn(turing, shift=LEFT * 0.4), run_time=1.5)
        self.wait(0.4)
        self.play(GrowArrow(clash), run_time=1)
        self.play(FadeIn(ring), Create(cross),
                  Flash(mid, color=YELLOW, flash_radius=0.8),
                  run_time=1.2)
        self.play(Write(contra), run_time=1.6)
        self.wait(3.5)

        clear_section()

        # =========================================================
        # 14. UNDECIDABILITY
        # =========================================================

        change_title("Undecidability")

        final1 = txt("Hilbert's Tenth Problem", 46, YELLOW)
        final2 = txt("is undecidable", 54, YELLOW)
        fin_card = card(VGroup(final1, final2).arrange(DOWN, buff=0.3),
                        YELLOW, buff=0.45, fill=0.08, stroke=4)
        fin_card.move_to(UP * 1.0)
        fin_outer = RoundedRectangle(
            corner_radius=0.3, width=fin_card[0].width + 0.35,
            height=fin_card[0].height + 0.35, color=WHITE, stroke_width=1.5)
        fin_outer.set_stroke(opacity=0.5).move_to(fin_card[0])

        final3 = txt("No universal algorithm can exist", 32, WHITE)
        final3.move_to(DOWN * 0.95)
        final4 = txt("to decide whether an arbitrary polynomial "
                     "has integer solutions", 26, WHITE).set_opacity(0.85)
        final4.move_to(DOWN * 1.55)

        mp = card(MathTex(r"P=0", font_size=30, color=WHITE), WHITE,
                  buff=0.25)
        malg = card(txt("Algorithm", 26, YELLOW), YELLOW, buff=0.25,
                    fill=0.1)
        mres = card(MathTex(r"\exists\,x\in\mathbb Z^n\,?", font_size=30,
                            color=WHITE), WHITE, buff=0.25)
        m_a1 = Arrow(LEFT * 0.5, RIGHT * 0.5, buff=0, color=WHITE,
                     stroke_width=3, tip_length=0.18,
                     max_stroke_width_to_length_ratio=20)
        m_a2 = m_a1.copy()
        mini = VGroup(mp, m_a1, malg, m_a2, mres).arrange(RIGHT, buff=0.3)
        mini.move_to(DOWN * 2.85)
        mini_cross = VGroup(
            Line(malg[0].get_corner(UL), malg[0].get_corner(DR)),
            Line(malg[0].get_corner(UR), malg[0].get_corner(DL)),
        ).set_stroke(YELLOW, 7)

        self.play(Write(final1), run_time=2)
        self.play(Write(final2), Create(fin_card[0]), run_time=2.2)
        self.play(Create(fin_outer),
                  Flash(fin_card.get_center(), color=YELLOW,
                        flash_radius=2.2, line_length=0.3, num_lines=20),
                  run_time=1.4)
        self.wait(0.5)
        self.play(Write(final3), run_time=1.8)
        self.play(FadeIn(final4), run_time=1.4)
        self.wait(0.4)
        self.play(FadeIn(mini, lag_ratio=0.2), run_time=1.6)
        self.play(Create(mini_cross), run_time=1)
        self.wait(5)

        clear_section()

        # =========================================================
        # 15. THE COMPLETE CHAIN
        # =========================================================

        change_title("From Fibonacci to Undecidability")

        items = [
            (MathTex(r"L_n^2-5F_n^2=4(-1)^n", font_size=34, color=YELLOW),
             "Fibonacci meets Lucas"),
            (txt("Pell-type equations", 30, WHITE),
             "integer solutions encode Fibonacci numbers"),
            (MathTex(r"v=F_{2u}\text{ is Diophantine}", font_size=34,
                     color=WHITE),
             "exponential growth is Diophantine"),
            (txt("DPRM Theorem", 30, WHITE),
             "r.e. sets are Diophantine sets"),
            (txt("Halting Problem", 30, WHITE),
             "K is r.e., so it has a polynomial D"),
            (txt("H10 is undecidable", 34, YELLOW),
             "no algorithm for integer roots"),
        ]
        ys = [2.1 - 0.95 * i for i in range(len(items))]

        circles, rows = [], []
        for i, ((item, note_s), y) in enumerate(zip(items, ys)):
            circ = Circle(radius=0.26, color=YELLOW, stroke_width=3)
            circ.set_fill(BG, 1).move_to([-5.0, y, 0])
            num = txt(str(i + 1), 22, YELLOW).move_to(circ)
            item.next_to(circ, RIGHT, buff=0.3)
            note = txt(note_s, 20, WHITE).set_opacity(0.65)
            note.move_to([1.6 + note.width / 2, y, 0])
            circles.append(circ)
            rows.append((circ, num, item, note))

        spine = [Line(circles[i].get_bottom(), circles[i + 1].get_top(),
                      color=YELLOW, stroke_width=3)
                 for i in range(len(circles) - 1)]

        for i, (circ, num, item, note) in enumerate(rows):
            if i > 0:
                self.play(Create(spine[i - 1]), run_time=0.4)
            self.play(Create(circ), FadeIn(num), Write(item),
                      FadeIn(note, shift=LEFT * 0.15), run_time=1)
            self.wait(0.2)

        final_box = SurroundingRectangle(rows[-1][2], color=YELLOW,
                                         buff=0.18, stroke_width=3)
        self.play(Create(final_box), run_time=1)
        self.wait(5)

        # =========================================================
        # FINAL FADE
        # =========================================================

        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=2
        )

        self.wait(1)