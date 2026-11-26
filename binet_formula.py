
from manim import *

class BinetFormula(Scene):

    def show_stage(self, title, equations, wait_time=2):
        """Display one stage of the mathematical derivation."""

        self.clear()

        heading = Text(
            title,
            font_size=34,
            color=BLUE
        ).to_edge(UP, buff=0.45)

        formulas = VGroup(
            *[
                MathTex(eq, font_size=43)
                for eq in equations
            ]
        )

        # Highlight important mathematical symbols
        for formula in formulas:
            formula.set_color_by_tex(r"\phi", YELLOW)
            formula.set_color_by_tex(r"\psi", GREEN)

        formulas.arrange(DOWN, buff=0.55)
        formulas.move_to(ORIGIN)

        if formulas.width > 12:
            formulas.scale_to_fit_width(12)

        if formulas.height > 5.4:
            formulas.scale_to_fit_height(5.4)

        self.play(Write(heading))
        self.play(
            LaggedStart(
                *[Write(eq) for eq in formulas],
                lag_ratio=0.5
            ),
            run_time=3
        )

        self.wait(wait_time)

    def construct(self):

        # ------------------------------------------------
        # INTRODUCTION
        # ------------------------------------------------

        title = Text(
            "Binet's Formula",
            font_size=56,
            color=YELLOW
        )

        subtitle = Text(
            "Derivation of the nth Fibonacci number",
            font_size=30
        )

        intro = VGroup(title, subtitle).arrange(
            DOWN, buff=0.5
        )

        self.play(Write(title))
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(2)
        self.play(FadeOut(intro))

        # ------------------------------------------------
        # STEP 1: FIBONACCI RECURRENCE
        # ------------------------------------------------

        self.show_stage(
            "1. Fibonacci Recurrence Relation",
            [
                r"F_n=F_{n-1}+F_{n-2}",
                r"F_0=0,\qquad F_1=1",
                r"0,\ 1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ldots"
            ]
        )

        # ------------------------------------------------
        # STEP 2: ASSUME EXPONENTIAL SOLUTION
        # ------------------------------------------------

        self.show_stage(
            "2. Assume an Exponential Solution",
            [
                r"F_n=r^n",
                r"r^n=r^{n-1}+r^{n-2}",
                r"r^2=r+1"
            ]
        )

        # ------------------------------------------------
        # STEP 3: CHARACTERISTIC EQUATION
        # ------------------------------------------------

        self.show_stage(
            "3. Solve the Characteristic Equation",
            [
                r"r^2-r-1=0",
                r"r=\frac{-(-1)\pm\sqrt{(-1)^2-4(1)(-1)}}{2}",
                r"r=\frac{1\pm\sqrt{5}}{2}"
            ]
        )

        # ------------------------------------------------
        # STEP 4: GOLDEN RATIO AND SECOND ROOT
        # ------------------------------------------------

        self.show_stage(
            "4. The Two Roots",
            [
                r"\phi=\frac{1+\sqrt{5}}{2}",
                r"\psi=\frac{1-\sqrt{5}}{2}",
                r"\phi\approx1.618,\qquad\psi\approx-0.618"
            ]
        )

        # ------------------------------------------------
        # STEP 5: GENERAL SOLUTION
        # ------------------------------------------------

        self.show_stage(
            "5. General Solution",
            [
                r"F_n=\alpha\phi^n+\beta\psi^n",
                r"\text{where }\alpha,\beta\text{ are constants}"
            ]
        )

        # ------------------------------------------------
        # STEP 6: APPLY INITIAL CONDITIONS
        # ------------------------------------------------

        self.show_stage(
            "6. Apply the Initial Conditions",
            [
                r"F_0=0\Rightarrow\alpha+\beta=0",
                r"F_1=1\Rightarrow\alpha\phi+\beta\psi=1",
                r"\beta=-\alpha"
            ]
        )

        # ------------------------------------------------
        # STEP 7: SOLVE FOR ALPHA AND BETA
        # ------------------------------------------------

        self.show_stage(
            "7. Calculate the Constants",
            [
                r"\alpha(\phi-\psi)=1",
                r"\phi-\psi=\sqrt{5}",
                r"\alpha=\frac{1}{\sqrt{5}},\qquad"
                r"\beta=-\frac{1}{\sqrt{5}}"
            ]
        )

        # ------------------------------------------------
        # STEP 8: BINET'S FORMULA
        # ------------------------------------------------

        self.clear()

        heading = Text(
            "Binet's Formula",
            font_size=42,
            color=BLUE
        ).to_edge(UP)

        derivation = MathTex(
            r"F_n=\frac{1}{\sqrt{5}}\phi^n"
            r"-\frac{1}{\sqrt{5}}\psi^n",
            font_size=44
        )

        final_formula = MathTex(
            r"\boxed{F_n=\frac{\phi^n-\psi^n}{\sqrt{5}}}",
            font_size=55
        )

        final_formula.set_color_by_tex(r"\phi", YELLOW)
        final_formula.set_color_by_tex(r"\psi", GREEN)

        derivation.move_to(UP * 0.5)
        final_formula.move_to(DOWN * 1.2)

        self.play(Write(heading))
        self.play(Write(derivation))
        self.wait(1)
        self.play(
            TransformFromCopy(derivation, final_formula)
        )
        self.play(Indicate(final_formula, color=YELLOW))
        self.wait(3)

        # ------------------------------------------------
        # STEP 9: WHY GOLDEN RATIO GOVERNS GROWTH
        # ------------------------------------------------

        self.show_stage(
            "8. Why the Golden Ratio Governs Growth",
            [
                r"\psi=\frac{1-\sqrt{5}}{2}",
                r"|\psi|<1\Rightarrow\lim_{n\to\infty}\psi^n=0",
                r"F_n=\frac{\phi^n-\psi^n}{\sqrt{5}}",
                r"F_n\sim\frac{\phi^n}{\sqrt{5}}"
            ],
            wait_time=3
        )

        # ------------------------------------------------
        # STEP 10: RATIO OF CONSECUTIVE TERMS
        # ------------------------------------------------

        self.show_stage(
            "9. Ratio of Consecutive Fibonacci Numbers",
            [
                r"\frac{F_{n+1}}{F_n}"
                r"=\frac{\phi^{n+1}-\psi^{n+1}}"
                r"{\phi^n-\psi^n}",
                r"=\phi\frac{1-(\psi/\phi)^{n+1}}"
                r"{1-(\psi/\phi)^n}",
                r"\lim_{n\to\infty}\frac{F_{n+1}}{F_n}"
                r"=\phi"
            ],
            wait_time=3
        )

        # ------------------------------------------------
        # CONCLUSION
        # ------------------------------------------------

        self.clear()

        conclusion = Text(
            "The Golden Ratio Governs Fibonacci Growth",
            font_size=36,
            color=YELLOW
        )

        formula = MathTex(
            r"\boxed{\lim_{n\to\infty}"
            r"\frac{F_{n+1}}{F_n}=\phi}"
        )

        VGroup(conclusion, formula).arrange(
            DOWN, buff=0.8
        )

        self.play(Write(conclusion))
        self.play(Write(formula))
        self.play(Indicate(formula, color=YELLOW))
        self.wait(4)
