from manim import *
import numpy as np

config.background_color = "#000000"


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
            font_size=38,
            color=YELLOW,
            weight=BOLD
        ).to_edge(UP, buff=0.55)

    

    def construct(self):

        self.wait(8)

        intro = Text(
            "Do you notice the patterns in these?",
            font="Bodoni MT",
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

config.background_color = "#000000"



from manim import *
import numpy as np

config.background_color = "#000000"



from manim import *
import numpy as np

config.background_color = "#000000"


class clip2(Scene):

    def construct(self):

        # 1. Main question
        title = Text(
            "How are leaf primordia formed?",
            font="Georgia",
            font_size=42,
            color=WHITE
        )

        title.to_edge(UP, buff=0.65)

        self.play(Write(title), run_time=2)
        self.wait(1.5)

        # 2. Auxin distribution
        line1 = Text(
            "Optimization problem!",
            font="Georgia",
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
            font="Georgia",
            font_size=30,
            color=WHITE
        )

        line2.next_to(line1, DOWN, buff=0.55)

        self.play(Write(line2), run_time=1.8)
        self.wait(1)

        # 4. Inhibition by existing primordia
        line3 = Text(
            "Inhibition by already formed primordia",
            font="Georgia",
            font_size=30,
            color=WHITE
        )

        line3.next_to(line2, DOWN, buff=0.9)

        self.play(Write(line3), run_time=2)
        self.wait(0.8)

        # 5. Largest available gap
        line4 = Text(
            "Largest Available Gap",
            font="Georgia",
            font_size=34,
            color=YELLOW
        )

        line4.next_to(line3, DOWN, buff=0.55)

        self.play(Write(line4), run_time=2)
        self.wait(1.5)

        # 6. Disc packing rule
        line5 = Text(
            "The Disc Packing Rule",
            font="Georgia",
            font_size=34,
            color=YELLOW
        )

        line5.to_edge(DOWN, buff=0.65)

        self.play(Write(line5), run_time=2.5)
        self.wait(2)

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
            font="Georgia",
            font_size=29,
            color=YELLOW
        )

        right_heading = Text(
            "Disc Packing Rule",
            font="Georgia",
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
            font="Georgia",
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
            font="Georgia",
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
            font="Georgia",
            font_size=24,
            color=WHITE
        )

        bullet2_text = Text(
            "Front parastiches!",
            font="Georgia",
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
            font="Georgia",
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

        self.wait(4)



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

        self.wait(4)

        # 24. Fade out all existing content
        self.play(
            FadeOut(primordia),
            FadeOut(fib_parts),
            FadeOut(fib_heading),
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

        self.wait(5)


        # Fade out everything
        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=2
        )

        self.wait(1)



from manim import *
import numpy as np

config.background_color = "#000000"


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

config.background_color = BLACK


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

config.background_color = BLACK


class clip6(Scene):

    def construct(self):

        # 1. Main heading

        title = Text(
            "Convergents & Hurwitz's Theorem",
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
            "Approximation Error Bound",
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
            "Asymptotic Error for the Golden Ratio",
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

config.background_color = BLACK


class clip7(Scene):

    def construct(self):

        # 1. Main heading

        title = Text(
            "Vogel's Model & Phyllotaxis",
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
            "Continued Fractions & Fibonacci Numbers",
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
            "Alternative Angles & Lucas Numbers",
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

config.background_color = BLACK


class clip8(Scene):

    def construct(self):

        # 1. Main heading

        title = Text(
            "Fibonacci Identities, Binet's Formula & Series",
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
            "Coprimality of Consecutive Fibonacci Numbers",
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
            "Hyperbolic Conic Locus of Fibonacci Pairs",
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

config.background_color = BLACK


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
        # 5. LUCAS & PELL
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
        # 6. DIOPHANTINE EQUATIONS
        # =========================================================

        change_title("Diophantine Equations")

        dio1 = MathTex(
            r"P(x_1,x_2,\ldots,x_n)=0",
            font_size=42,
            color=WHITE
        )

        dio2 = MathTex(
            r"x_1,x_2,\ldots,x_n\in\mathbb Z",
            font_size=38,
            color=YELLOW
        )

        dio3 = MathTex(
            r"x^2+y^2=25",
            font_size=44,
            color=WHITE
        )

        dio4 = MathTex(
            r"\text{Integer solutions?}",
            font_size=38,
            color=YELLOW
        )

        group5 = VGroup(
            dio1,
            dio2,
            dio3,
            dio4
        )

        fit_group(group5)

        self.play(Write(dio1), run_time=2)
        self.wait(0.6)

        self.play(Write(dio2), run_time=2)
        self.wait(0.6)

        self.play(Write(dio3), run_time=2)
        self.wait(0.6)

        self.play(Write(dio4), run_time=2)
        self.wait(3)

        self.play(FadeOut(group5), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 7. HILBERT'S TENTH
        # =========================================================

        change_title("Hilbert's Tenth Problem")

        h10_1 = MathTex(
            r"\text{Given }P(x_1,\ldots,x_n)",
            font_size=38,
            color=WHITE
        )

        h10_2 = MathTex(
            r"P(x_1,\ldots,x_n)=0",
            font_size=44,
            color=WHITE
        )

        h10_3 = MathTex(
            r"\exists\,x_1,\ldots,x_n\in\mathbb Z?",
            font_size=40,
            color=YELLOW
        )

        h10_4 = MathTex(
            r"\boxed{\text{Algorithm?}}",
            font_size=42,
            color=YELLOW
        )

        group6 = VGroup(
            h10_1,
            h10_2,
            h10_3,
            h10_4
        )

        fit_group(group6)

        self.play(Write(h10_1), run_time=2)
        self.wait(0.6)

        self.play(Write(h10_2), run_time=2)
        self.wait(0.6)

        self.play(Write(h10_3), run_time=2)
        self.wait(0.6)

        self.play(Write(h10_4), run_time=2)
        self.wait(3)

        self.play(FadeOut(group6), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 8. PELL-TYPE EQUATIONS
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
        # 9. FIBONACCI GROWTH
        # =========================================================

        change_title("ExponentialGrowth")

        growth1 = MathTex(
            r"F_n\sim\frac{\phi^n}{\sqrt5}",
            font_size=48,
            color=YELLOW
        )

        growth2 = MathTex(
            r"\phi=\frac{1+\sqrt5}{2}",
            font_size=42,
            color=WHITE
        )

    
        group8 = VGroup(
            growth1,
            growth2,
           
        )

        fit_group(group8)

        self.play(Write(growth1), run_time=2)
        self.wait(0.6)

        self.play(Write(growth2), run_time=2)
        self.wait(0.6)


        self.play(FadeOut(group8), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 10. MATIYASEVICH
        # =========================================================

        change_title("Matiyasevich's contribution")

        mati1 = MathTex(
            r"v=F_{2u}",
            font_size=52,
            color=YELLOW
        )

        mati2 = MathTex(
            r"\exists\,x_1,\ldots,x_k",
            font_size=40,
            color=WHITE
        )

        mati3 = MathTex(
            r"P(u,v,x_1,\ldots,x_k)=0",
            font_size=42,
            color=WHITE
        )

        mati4 = MathTex(
            r"\boxed{v=F_{2u}\iff\text{Diophantine}}",
            font_size=38,
            color=YELLOW
        )

        group9 = VGroup(
            mati1,
            mati2,
            mati3,
            mati4
        )

        fit_group(group9)

        self.play(Write(mati1), run_time=2)
        self.wait(0.6)

        self.play(Write(mati2), run_time=2)
        self.wait(0.6)

        self.play(Write(mati3), run_time=2)
        self.wait(0.6)

        self.play(Write(mati4), run_time=2)
        self.wait(3)

        self.play(FadeOut(group9), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 11. DPRM
        # =========================================================

        change_title("DPRM Theorem")

        dprm1 = MathTex(
            r"S\subseteq\mathbb N",
            font_size=42,
            color=WHITE
        )

        dprm2 = MathTex(
            r"\text{Recursively enumerable}",
            font_size=36,
            color=WHITE
        )

        dprm3 = MathTex(
            r"\Downarrow",
            font_size=42,
            color=YELLOW
        )

        dprm4 = MathTex(
            r"\exists\,D(n,x_1,\ldots,x_k)",
            font_size=40,
            color=WHITE
        )

        dprm5 = MathTex(
            r"\boxed{n\in S\iff D(n,x_1,\ldots,x_k)=0}",
            font_size=38,
            color=YELLOW
        )

        group10 = VGroup(
            dprm1,
            dprm2,
            dprm3,
            dprm4,
            dprm5
        )

        fit_group(group10)

        self.play(Write(dprm1), run_time=2)
        self.wait(0.6)

        self.play(Write(dprm2), run_time=2)
        self.wait(0.6)

        self.play(Write(dprm3), run_time=1.5)
        self.wait(0.6)

        self.play(Write(dprm4), run_time=2)
        self.wait(0.6)

        self.play(Write(dprm5), run_time=2)
        self.wait(3)

        self.play(FadeOut(group10), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 12. HALTING PROBLEM
        # =========================================================

        change_title("Halting Problem")

        halt1 = MathTex(
            r"K=\{n:\text{program }n\text{ halts}\}",
            font_size=38,
            color=WHITE
        )

        halt2 = MathTex(
            r"K\text{ is recursively enumerable}",
            font_size=36,
            color=WHITE
        )

        halt3 = MathTex(
            r"\Downarrow",
            font_size=42,
            color=YELLOW
        )

        halt4 = MathTex(
            r"\exists\,D(n,x_1,\ldots,x_k)",
            font_size=40,
            color=WHITE
        )

        halt5 = MathTex(
            r"\boxed{n\in K\iff D(n,x_1,\ldots,x_k)=0}",
            font_size=36,
            color=YELLOW
        )

        group11 = VGroup(
            halt1,
            halt2,
            halt3,
            halt4,
            halt5
        )

        fit_group(group11)

        self.play(Write(halt1), run_time=2)
        self.wait(0.6)

        self.play(Write(halt2), run_time=2)
        self.wait(0.6)

        self.play(Write(halt3), run_time=1.5)
        self.wait(0.6)

        self.play(Write(halt4), run_time=2)
        self.wait(0.6)

        self.play(Write(halt5), run_time=2)
        self.wait(3)

        self.play(FadeOut(group11), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 13. CONTRADICTION
        # =========================================================

        change_title("Contradiction")

        contra1 = MathTex(
            r"\text{Assume H10 is decidable}",
            font_size=38,
            color=WHITE
        )

        contra2 = MathTex(
            r"\Downarrow",
            font_size=42,
            color=YELLOW
        )

        contra3 = MathTex(
            r"\text{Decide }D(n,x_1,\ldots,x_k)=0",
            font_size=36,
            color=WHITE
        )

        contra4 = MathTex(
            r"\Downarrow",
            font_size=42,
            color=YELLOW
        )

        contra5 = MathTex(
            r"\text{Decide whether program }n\text{ halts}",
            font_size=34,
            color=WHITE
        )

        contra6 = MathTex(
            r"\boxed{\text{Halting Problem is undecidable!}}",
            font_size=40,
            color=WHITE
        )

        group12 = VGroup(
            contra1,
            contra2,
            contra3,
            contra4,
            contra5,
            contra6
        )

        fit_group(group12)

        self.play(Write(contra1), run_time=2)
        self.wait(0.6)

        self.play(Write(contra2), run_time=1.5)
        self.wait(0.6)

        self.play(Write(contra3), run_time=2)
        self.wait(0.6)

        self.play(Write(contra4), run_time=1.5)
        self.wait(0.6)

        self.play(Write(contra5), run_time=2)
        self.wait(0.6)

        self.play(Write(contra6), run_time=2)
        self.wait(4)

        self.play(FadeOut(group12), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 14. FINAL RESULT
        # =========================================================

        change_title("Undecidability")

        final1 = MathTex(
            r"\boxed{\text{Hilbert's Tenth Problem}}",
            font_size=42,
            color=YELLOW
        )

        final2 = MathTex(
            r"\boxed{\text{is undecidable}}",
            font_size=48,
            color=RED
        )

        final3 = MathTex(
            r"\text{No universal algorithm exists}",
            font_size=36,
            color=WHITE
        )

        final4 = MathTex(
            r"\text{for integer solutions of arbitrary polynomials}",
            font_size=32,
            color=WHITE
        )

        group13 = VGroup(
            final1,
            final2,
            final3,
            final4
        )

        fit_group(group13)

        self.play(Write(final1), run_time=2)
        self.wait(0.6)

        self.play(Write(final2), run_time=2)
        self.wait(0.6)

        self.play(Write(final3), run_time=2)
        self.wait(0.6)

        self.play(Write(final4), run_time=2)
        self.wait(5)

        self.play(FadeOut(group13), run_time=1.2)
        self.wait(0.5)

        # =========================================================
        # 15. COMPLETE CHAIN
        # =========================================================

        change_title(" ")

        chain1 = MathTex(
            r"L_n^2-5F_n^2=4(-1)^n",
            font_size=36,
            color=YELLOW
        )

        chain2 = MathTex(
            r"\Downarrow",
            font_size=32
        )

        chain3 = MathTex(
            r"\text{Pell-type equations}",
            font_size=32,
            color=WHITE
        )

        chain4 = MathTex(
            r"\Downarrow",
            font_size=32
        )

        chain5 = MathTex(
            r"v=F_{2u}\text{ is Diophantine}",
            font_size=34,
            color=WHITE
        )

        chain6 = MathTex(
            r"\Downarrow",
            font_size=32
        )

        chain7 = MathTex(
            r"\text{DPRM Theorem}",
            font_size=34,
            color=WHITE
        )

        chain8 = MathTex(
            r"\Downarrow",
            font_size=32
        )

        chain9 = MathTex(
            r"\text{Halting Problem}",
            font_size=34,
            color=WHITE
        )

        chain10 = MathTex(
            r"\Downarrow",
            font_size=32
        )

        chain11 = MathTex(
            r"\boxed{\text{H10 is undecidable}}",
            font_size=40,
            color=RED
        )

        group14 = VGroup(
            chain1,
            chain2,
            chain3,
            chain4,
            chain5,
            chain6,
            chain7,
            chain8,
            chain9,
            chain10,
            chain11
        )

        fit_group(group14, max_width=12.5, max_height=6.2)

        for mob in group14:
            self.play(Write(mob), run_time=0.7)
            self.wait(0.25)

        self.wait(5)

        # =========================================================
        # FINAL FADE
        # =========================================================

        self.play(
            *[FadeOut(mob) for mob in self.mobjects],
            run_time=2
        )

        self.wait(1)

