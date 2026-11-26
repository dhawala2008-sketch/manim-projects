
from manim import *

class CassiniIdentity(Scene):

    def show_equation(self, expression, scale=0.75, wait=2):
        """Display an equation, replacing the previous one."""
        if hasattr(self, "current_eq"):
            self.play(FadeOut(self.current_eq))

        equation = MathTex(expression)
        equation.scale(min(scale, 11.5 / equation.width))
        equation.move_to(ORIGIN)

        self.play(Write(equation))
        self.wait(wait)

        self.current_eq = equation

    def construct(self):

        # -----------------------------------
        # TITLE
        # -----------------------------------

        title = Text(
            "Proof of Cassini's Identity",
            font_size=38
        ).to_edge(UP)

        self.play(Write(title))
        self.wait(1)

        # -----------------------------------
        # PART 1: BINET'S FORMULA
        # -----------------------------------

        subtitle = Text(
            "Method 1: Using Binet's Formula",
            font_size=27,
            color=BLUE
        ).next_to(title, DOWN, buff=0.5)

        self.play(Write(subtitle))
        self.wait(1)

        self.show_equation(
            r"F_{n+1}F_{n-1}-F_n^2"
        )

        self.show_equation(
            r"F_n=\frac{\phi^n-\psi^n}{\sqrt{5}}",
            scale=0.85
        )

        self.show_equation(
            r"\phi=\frac{1+\sqrt{5}}{2},"
            r"\qquad"
            r"\psi=\frac{1-\sqrt{5}}{2}"
        )

        self.show_equation(
            r"F_{n+1}F_{n-1}-F_n^2"
            r"="
            r"\frac{1}{5}"
            r"\left["
            r"(\phi^{n+1}-\psi^{n+1})"
            r"(\phi^{n-1}-\psi^{n-1})"
            r"-(\phi^n-\psi^n)^2"
            r"\right]",
            scale=0.55
        )

        # Expand the products
        self.show_equation(
            r"=\frac{1}{5}\left["
            r"\phi^{2n}+\psi^{2n}"
            r"-(\phi\psi)^{n-1}(\phi^2+\psi^2)"
            r"-\phi^{2n}-\psi^{2n}"
            r"+2(\phi\psi)^n"
            r"\right]",
            scale=0.55
        )

        # Simplification
        self.show_equation(
            r"=\frac{(\phi\psi)^{n-1}}{5}"
            r"\left[2\phi\psi-\phi^2-\psi^2\right]"
        )

        self.show_equation(
            r"=-\frac{(\phi\psi)^{n-1}}{5}"
            r"(\phi-\psi)^2"
        )

        # Use phi*psi = -1 and phi-psi = sqrt(5)
        self.show_equation(
            r"=-\frac{(-1)^{n-1}}{5}(\sqrt{5})^2"
        )

        self.show_equation(
            r"=(-1)^n",
            scale=1.2,
            wait=3
        )

        # First result
        result1 = MathTex(
            r"\boxed{F_{n+1}F_{n-1}-F_n^2=(-1)^n}"
        ).scale(0.85)

        result1.move_to(ORIGIN)

        self.play(
            FadeOut(self.current_eq),
            FadeOut(subtitle),
            Transform(title, Text(
                "Cassini's Identity",
                font_size=38
            ).to_edge(UP)),
            Write(result1)
        )

        self.wait(2)

        # -----------------------------------
        # PART 2: MATRIX METHOD
        # -----------------------------------

        self.play(FadeOut(result1))

        subtitle2 = Text(
            "Method 2: Using Matrices",
            font_size=27,
            color=BLUE
        ).next_to(title, DOWN, buff=0.5)

        self.play(Write(subtitle2))

        # Fibonacci Q-matrix
        self.show_equation(
            r"Q=\begin{pmatrix}1&1\\1&0\end{pmatrix}",
            scale=1
        )

        self.show_equation(
            r"\det(Q)=(1)(0)-(1)(1)=-1"
        )

        # Power of the Q-matrix
        self.show_equation(
            r"Q^n="
            r"\begin{pmatrix}"
            r"F_{n+1}&F_n\\"
            r"F_n&F_{n-1}"
            r"\end{pmatrix}",
            scale=1
        )

        # Determinant of both sides
        self.show_equation(
            r"\det(Q^n)="
            r"\det\begin{pmatrix}"
            r"F_{n+1}&F_n\\"
            r"F_n&F_{n-1}"
            r"\end{pmatrix}"
        )

        self.show_equation(
            r"\det(Q^n)"
            r"=F_{n+1}F_{n-1}-F_n^2"
        )

        # Determinant power property
        self.show_equation(
            r"\det(Q^n)=(\det Q)^n"
        )

        self.show_equation(
            r"\det(Q^n)=(-1)^n"
        )

        # Final conclusion
        self.show_equation(
            r"\boxed{F_{n+1}F_{n-1}-F_n^2=(-1)^n}",
            scale=1.0,
            wait=4
        )

        # -----------------------------------
        # END
        # -----------------------------------

        final_text = Text(
            "Hence Proved!",
            font_size=38,
            color=GREEN
        ).next_to(self.current_eq, DOWN, buff=0.7)

        self.play(Write(final_text))
        self.wait(3)
