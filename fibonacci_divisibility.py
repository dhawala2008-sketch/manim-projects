
from manim import *


class FibonacciDivisibility(Scene):

    def construct(self):

        # -----------------------------------------
        # HELPER FUNCTION
        # -----------------------------------------

        current = None

        def show_eq(expression, scale=0.8, wait=2):
            nonlocal current

            new_eq = MathTex(expression)

            # Automatically fit long equations on screen
            new_eq.scale(min(scale, 12 / new_eq.width))
            new_eq.move_to(ORIGIN)

            if current is None:
                self.play(Write(new_eq))
            else:
                self.play(
                    FadeOut(current),
                    Write(new_eq)
                )

            current = new_eq
            self.wait(wait)

        def show_text(content, color=WHITE, size=30):
            nonlocal current

            new_text = Text(
                content,
                font_size=size,
                color=color
            )
            new_text.move_to(ORIGIN)

            if current is None:
                self.play(Write(new_text))
            else:
                self.play(
                    FadeOut(current),
                    Write(new_text)
                )

            current = new_text
            self.wait(2)

        # -----------------------------------------
        # TITLE
        # -----------------------------------------

        title = Text(
            "Divisibility Property of Fibonacci Numbers",
            font_size=34,
            color=BLUE
        ).to_edge(UP)

        self.play(Write(title))
        self.wait(2)

        # -----------------------------------------
        # THEOREM
        # -----------------------------------------

        show_eq(
            r"\boxed{F_m\mid F_n\iff m\mid n}",
            scale=1.1,
            wait=3
        )

        self.play(FadeOut(current))

        subtitle = Text(
            "Part 1: Proving the Fibonacci Addition Identity",
            font_size=27,
            color=YELLOW
        ).next_to(title, DOWN, buff=0.5)

        self.play(Write(subtitle))
        self.wait(2)

        # -----------------------------------------
        # ADDITION IDENTITY
        # -----------------------------------------

        show_eq(
            r"F_{m+n}=F_{m-1}F_n+F_mF_{n+1}",
            scale=0.9,
            wait=3
        )

        show_text(
            "We prove this identity using mathematical induction.",
            color=GREEN
        )

        # Base case
        show_text("Base Case: n = 0", color=YELLOW)

        show_eq(
            r"F_{m+0}=F_{m-1}F_0+F_mF_1"
        )

        show_eq(
            r"F_m=F_{m-1}(0)+F_m(1)"
        )

        show_eq(
            r"F_m=F_m",
            scale=1.1
        )

        show_text("Hence, the base case holds.", color=GREEN)

        # Induction hypothesis
        show_text(
            "Induction Hypothesis: Assume the identity holds for n.",
            color=YELLOW,
            size=26
        )

        show_eq(
            r"F_{m+n}=F_{m-1}F_n+F_mF_{n+1}",
            scale=0.85
        )

        # Induction step
        show_text("To prove it for n + 1:", color=YELLOW)

        show_eq(
            r"F_{m+n+1}=F_{m-1}F_{n+1}+F_mF_{n+2}",
            scale=0.85
        )

        show_text(
            "Using the Fibonacci recurrence:",
            color=GREEN
        )

        show_eq(
            r"F_{m+n+1}=F_{m+n}+F_{m+n-1}"
        )

        # Substitute the induction hypothesis
        show_eq(
            r"=F_{m-1}F_n+F_mF_{n+1}"
            r"+F_{m-1}F_{n-1}+F_mF_n",
            scale=0.7
        )

        # Group terms
        show_eq(
            r"=F_{m-1}(F_n+F_{n-1})"
            r"+F_m(F_{n+1}+F_n)",
            scale=0.8
        )

        # Apply recurrence
        show_eq(
            r"=F_{m-1}F_{n+1}+F_mF_{n+2}",
            scale=0.85
        )

        show_text(
            "Hence, the identity holds for n + 1.",
            color=GREEN
        )

        show_eq(
            r"\boxed{F_{m+n}=F_{m-1}F_n+F_mF_{n+1}}",
            scale=0.85,
            wait=3
        )

        # -----------------------------------------
        # PART 2: DIVISIBILITY
        # -----------------------------------------

        self.play(FadeOut(current), FadeOut(subtitle))

        subtitle2 = Text(
            "Part 2: Proving m | n implies F_m | F_n",
            font_size=27,
            color=YELLOW
        ).next_to(title, DOWN, buff=0.5)

        self.play(Write(subtitle2))
        self.wait(2)

        # Assume m divides n
        show_eq(
            r"m\mid n"
        )

        show_eq(
            r"\Rightarrow n=km,\qquad k\in\mathbb{Z}^{+}"
        )

        show_text(
            "We need to prove that F_m divides F_{km}.",
            color=GREEN
        )

        show_eq(
            r"F_m\mid F_{km}"
        )

        # Induction on k
        show_text(
            "We use mathematical induction on k.",
            color=YELLOW
        )

        # Base case
        show_text("Base Case: k = 1", color=YELLOW)

        show_eq(
            r"F_m\mid F_m"
        )

        show_text(
            "True, since every integer divides itself.",
            color=GREEN
        )

        # Induction hypothesis
        show_text(
            "Induction Hypothesis:",
            color=YELLOW
        )

        show_eq(
            r"F_m\mid F_{km}"
        )

        # Induction step
        show_text(
            "To prove the result for k + 1:",
            color=YELLOW
        )

        show_eq(
            r"F_{(k+1)m}=F_{km+m}"
        )

        # Apply the addition identity
        show_eq(
            r"=F_{m-1}F_{km}+F_mF_{km+1}",
            scale=0.85
        )

        show_text(
            "By the induction hypothesis:",
            color=GREEN
        )

        show_eq(
            r"F_m\mid F_{km}"
        )

        show_text(
            "Therefore, F_m divides the first term.",
            color=GREEN
        )

        show_eq(
            r"F_m\mid F_{m-1}F_{km}"
        )

        show_text(
            "F_m also divides the second term.",
            color=GREEN
        )

        show_eq(
            r"F_m\mid F_mF_{km+1}"
        )

        # Sum of divisible terms
        show_text(
            "The sum of two multiples of F_m is also a multiple of F_m.",
            color=GREEN,
            size=25
        )

        show_eq(
            r"F_m\mid F_{(k+1)m}"
        )

        show_text(
            "Hence, the induction step is proved.",
            color=GREEN
        )

        # -----------------------------------------
        # CONCLUSION
        # -----------------------------------------

        self.play(FadeOut(current), FadeOut(subtitle2))

        show_eq(
            r"m\mid n\Rightarrow F_m\mid F_n",
            scale=1.0,
            wait=3
        )

        final = Text(
            "Hence Proved!",
            font_size=42,
            color=GREEN
        ).next_to(current, DOWN, buff=0.8)

        self.play(Write(final))
        self.wait(4)
