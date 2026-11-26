
from manim import *
import numpy as np
import urllib.request
import os


class Phyllotaxis(Scene):

    def construct(self):

        # ==========================================
        # IMAGE SETUP
        # ==========================================

        def download_image(url, filename):
            if not os.path.exists(filename):
                print(f"Downloading {filename}...")
                try:
                    urllib.request.urlretrieve(url, filename)
                except Exception as e:
                    print(f"Could not download {filename}: {e}")
                    return None
            return filename

        sam_url = (
            "https://mmegias.webs2.uvigo.es/02-english/"
            "1-vegetal/v-imagenes-grandes/imagenes/"
            "meristemo-primario-caulinar-todo.jpg"
        )

        sunflower_url = (
            "https://upload.wikimedia.org/wikipedia/commons/"
            "thumb/5/54/Fibonacci_spiral.jpg/"
            "2560px-Fibonacci_spiral.jpg"
        )

        sam_file = download_image(sam_url, "sam.jpg")
        sunflower_file = download_image(
            sunflower_url, "sunflower.jpg"
        )

        # ==========================================
        # HELPER FUNCTIONS
        # ==========================================

        def show_equation(expression, scale=0.85, wait=2):
            nonlocal current

            new_eq = MathTex(expression)
            new_eq.scale(min(scale, 11.5 / new_eq.width))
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

        def show_text(message, color=WHITE, size=28):
            nonlocal current

            new_text = Text(
                message,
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

        def make_phyllotaxis(alpha, count=100, radius=2.5):
            """
            Vogel-type phyllotaxis model:
            theta_n = 2*pi*n*alpha
            r_n = c*sqrt(n)
            """

            dots = VGroup()

            for n in range(count):

                r = radius * np.sqrt(n / count)
                theta = 2 * PI * n * alpha

                x = r * np.cos(theta)
                y = r * np.sin(theta)

                dot = Dot(
                    point=np.array([x, y, 0]),
                    radius=0.045,
                    color=GREEN
                )

                dots.add(dot)

            return dots

        def polar_grid(radius=2.5):
            grid = VGroup()

            grid.add(
                Circle(
                    radius=radius,
                    color=GREY,
                    stroke_opacity=0.6
                )
            )

            for r in [0.5, 1, 1.5, 2]:
                grid.add(
                    Circle(
                        radius=r,
                        color=GREY,
                        stroke_opacity=0.25
                    )
                )

            return grid

        current = None

        # ==========================================
        # OPENING TITLE
        # ==========================================

        title = Text(
            "PHYLLOTAXIS",
            font_size=52,
            color=GREEN
        )

        subtitle = Text(
            "The Mathematics of Plant Growth",
            font_size=27
        ).next_to(title, DOWN)

        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait(2)

        self.play(
            FadeOut(title),
            FadeOut(subtitle)
        )

        # ==========================================
        # PART 1: BIOLOGICAL SETUP
        # ==========================================

        heading = Text(
            "1. Biological Setup",
            font_size=36,
            color=GREEN
        ).to_edge(UP)

        self.play(Write(heading))

        # Display SAM image
        if sam_file:

            sam = ImageMobject(sam_file)
            sam.set_height(3.8)
            sam.to_edge(LEFT, buff=0.6)
            sam.shift(DOWN * 0.35)

            sam_label = Text(
                "Shoot Apical Meristem (SAM)",
                font_size=20,
                color=YELLOW
            ).next_to(sam, DOWN)

            self.play(FadeIn(sam))
            self.play(Write(sam_label))

        # Biological explanation
        explanation = VGroup(
            Text(
                "The SAM produces leaf primordia",
                font_size=23
            ),
            Text(
                "sequentially around the growing tip.",
                font_size=23
            ),
            Text(
                "Each new primordium emerges at",
                font_size=23
            ),
            Text(
                "a particular divergence angle.",
                font_size=23
            )
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.25)

        explanation.move_to(RIGHT * 2.7 + UP * 0.3)

        self.play(Write(explanation))
        self.wait(3)

        # Divergence angle
        angle = MathTex(
            r"\theta=2\pi\alpha"
        ).scale(1.3).next_to(explanation, DOWN, buff=0.5)

        self.play(Write(angle))
        self.wait(3)

        self.play(
            FadeOut(heading),
            FadeOut(explanation),
            FadeOut(angle)
        )

        if sam_file:
            self.play(
                FadeOut(sam),
                FadeOut(sam_label)
            )

        # ==========================================
        # PART 2: MATHEMATICAL MODEL
        # ==========================================

        heading = Text(
            "2. Mathematical Model",
            font_size=36,
            color=BLUE
        ).to_edge(UP)

        self.play(Write(heading))

        show_equation(
            r"\theta=2\pi\alpha",
            scale=1.2
        )

        show_text(
            "Here, alpha represents the fractional turn.",
            color=YELLOW
        )

        show_equation(
            r"\alpha\in(0,1)"
        )

        show_text(
            "The position of the nth primordium is:",
            color=GREEN
        )

        show_equation(
            r"\theta_n=2\pi n\alpha"
        )

        show_equation(
            r"r_n=c\sqrt{n}"
        )

        show_text(
            "Together, these equations generate a phyllotactic pattern.",
            color=GREEN,
            size=24
        )

        self.play(
            FadeOut(current),
            FadeOut(heading)
        )

        # ==========================================
        # PART 3: RATIONAL VALUES OF ALPHA
        # ==========================================

        heading = Text(
            "3. What Happens for Rational Turns?",
            font_size=33,
            color=YELLOW
        ).to_edge(UP)

        self.play(Write(heading))

        patterns = [
            (1/3, r"\alpha=\frac{1}{3}", "3 radial spokes"),
            (2/5, r"\alpha=\frac{2}{5}", "5 radial spokes"),
            (3/8, r"\alpha=\frac{3}{8}", "8 radial spokes")
        ]

        for alpha, equation, description in patterns:

            grid = polar_grid()

            dots = make_phyllotaxis(
                alpha,
                count=100
            )

            pattern = VGroup(grid, dots)
            pattern.move_to(DOWN * 0.3)

            label = MathTex(equation).scale(1.1)
            label.to_edge(LEFT).shift(UP * 1.3)

            description_text = Text(
                description,
                font_size=25,
                color=GREEN
            ).to_edge(DOWN)

            self.play(
                FadeIn(grid),
                Write(label)
            )

            self.play(
                LaggedStart(
                    *[FadeIn(dot) for dot in dots],
                    lag_ratio=0.015
                ),
                run_time=3
            )

            self.play(Write(description_text))
            self.wait(2)

            self.play(
                FadeOut(pattern),
                FadeOut(label),
                FadeOut(description_text)
            )

        self.play(FadeOut(heading))

        # ==========================================
        # PART 4: GOLDEN ANGLE
        # ==========================================

        heading = Text(
            "4. The Golden Angle",
            font_size=38,
            color=YELLOW
        ).to_edge(UP)

        self.play(Write(heading))

        show_text(
            "What if alpha is irrational?",
            color=GREEN
        )

        show_equation(
            r"\alpha=\frac{1}{\phi^2}"
        )

        show_equation(
            r"\phi=\frac{1+\sqrt{5}}{2}"
        )

        show_equation(
            r"\alpha\approx0.381966"
        )

        show_equation(
            r"\theta=360^\circ\alpha"
        )

        show_equation(
            r"\theta\approx137.508^\circ",
            scale=1.2,
            wait=3
        )

        show_text(
            "This is the GOLDEN ANGLE.",
            color=YELLOW,
            size=35
        )

        self.play(
            FadeOut(current),
            FadeOut(heading)
        )

        # ==========================================
        # PART 5: GOLDEN ANGLE PATTERN
        # ==========================================

        heading = Text(
            "5. Golden-Angle Phyllotaxis",
            font_size=34,
            color=GREEN
        ).to_edge(UP)

        self.play(Write(heading))

        golden_alpha = 1 / ((1 + np.sqrt(5)) / 2)**2

        grid = polar_grid(radius=2.6)

        golden_dots = make_phyllotaxis(
            golden_alpha,
            count=180,
            radius=2.6
        )

        self.play(Create(grid))

        self.play(
            LaggedStart(
                *[FadeIn(dot) for dot in golden_dots],
                lag_ratio=0.008
            ),
            run_time=5
        )

        caption = Text(
            "No fixed radial spokes: a dense, spiral arrangement",
            font_size=23,
            color=YELLOW
        ).to_edge(DOWN)

        self.play(Write(caption))
        self.wait(4)

        self.play(
            FadeOut(grid),
            FadeOut(golden_dots),
            FadeOut(caption),
            FadeOut(heading)
        )

        # ==========================================
        # PART 6: GOLDEN RATIO AND FIBONACCI
        # ==========================================

        heading = Text(
            "6. Connection with Fibonacci Numbers",
            font_size=33,
            color=BLUE
        ).to_edge(UP)

        self.play(Write(heading))

        show_equation(
            r"\phi=\frac{1+\sqrt{5}}{2}\approx1.618"
        )

        show_equation(
            r"\phi^2=\phi+1"
        )

        show_equation(
            r"\frac{1}{\phi}=\phi-1"
        )

        show_text(
            "The Fibonacci sequence:",
            color=GREEN
        )

        show_equation(
            r"1,\ 1,\ 2,\ 3,\ 5,\ 8,\ 13,\ 21,\ldots"
        )

        show_equation(
            r"\lim_{n\to\infty}\frac{F_{n+1}}{F_n}=\phi"
        )

        show_text(
            "The Fibonacci ratios approach the golden ratio.",
            color=YELLOW
        )

        self.play(
            FadeOut(current),
            FadeOut(heading)
        )

        # ==========================================
        # PART 7: SUNFLOWER IMAGE
        # ==========================================

        heading = Text(
            "Mathematics in Nature",
            font_size=40,
            color=GREEN
        ).to_edge(UP)

        self.play(Write(heading))

        if sunflower_file:

            flower = ImageMobject(sunflower_file)
            flower.set_height(4.7)
            flower.move_to(LEFT * 2.5 + DOWN * 0.2)

            self.play(FadeIn(flower))

            flower_caption = Text(
                "Sunflower seed arrangement",
                font_size=23,
                color=YELLOW
            ).next_to(flower, DOWN)

            self.play(Write(flower_caption))

        # Final mathematical message
        final_text = VGroup(
            Text(
                "The Golden Angle",
                font_size=29,
                color=YELLOW
            ),
            MathTex(
                r"\theta\approx137.508^\circ"
            ),
            Text(
                "produces a remarkably efficient",
                font_size=23
            ),
            Text(
                "spiral arrangement of primordia.",
                font_size=23
            )
        ).arrange(DOWN, buff=0.35)

        final_text.move_to(RIGHT * 3.1 + DOWN * 0.2)

        self.play(Write(final_text))
        self.wait(5)

        # ==========================================
        # END
        # ==========================================

        self.play(
            FadeOut(*self.mobjects)
        )

        ending = Text(
            "Phyllotaxis: Where Biology Meets Mathematics",
            font_size=34,
            color=GREEN
        )

        self.play(Write(ending))
        self.wait(4)

