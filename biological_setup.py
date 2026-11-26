
from manim import *
import numpy as np

# ------------------------------------------
# CONFIGURATION
# ------------------------------------------

config.background_color = "#101820"


class PhyllotaxisExplained(Scene):

    def transition(self, new_scene, duration=1):
        """Completely remove previous content before showing new content."""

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

    # ------------------------------------------
    # MAIN ANIMATION
    # ------------------------------------------

    def construct(self):

        # ======================================
        # 1. INTRODUCTION
        # ======================================

        intro = Text(
            "Do you notice the patterns?",
            font_size=48,
            weight=BOLD
        )

        self.play(Write(intro), run_time=2)
        self.wait(2)

        question = VGroup(
            Text(
                "Do you notice the patterns of",
                font_size=34
            ),
            Text(
                "leaf primordia, sunflower seeds,",
                font_size=34
            ),
            Text(
                "pineapples and corn cobs?",
                font_size=34
            )
        ).arrange(DOWN, buff=0.3)

        self.transition(question)
        self.wait(2)

        # ======================================
        # 2. BIOLOGICAL SETUP
        # ======================================

        title = self.heading("Biological Setup")

        labels = [
            "Leaf Primordia",
            "Sunflower",
            "Pineapple",
            "Corn Cobs"
        ]

        image_boxes = VGroup()

        positions = [
            LEFT * 3.3 + UP * 0.8,
            RIGHT * 3.3 + UP * 0.8,
            LEFT * 3.3 + DOWN * 2,
            RIGHT * 3.3 + DOWN * 2
        ]

        for label, pos in zip(labels, positions):

            frame = Rectangle(
                width=4.3,
                height=2.25,
                color=GREY_B,
                stroke_width=2
            )

            caption = Text(
                label,
                font_size=25,
                color=WHITE
            )

            caption.next_to(frame, DOWN, buff=0.2)

            item = VGroup(frame, caption)
            item.move_to(pos)

            image_boxes.add(item)

        biological_scene = VGroup(
            title,
            image_boxes
        )

        self.transition(biological_scene)
        self.wait(3)

        # ======================================
        # 3. HOW ARE PRIMORDIA FORMED?
        # ======================================

        title = self.heading("How Are Primordia Formed?")

        points = VGroup(
            Text(
                "Auxin distribution",
                font_size=32
            ),
            Text(
                "PIN proteins",
                font_size=32
            ),
            Text(
                "Largest available space",
                font_size=32
            ),
            Text(
                "Inhibition by existing primordia",
                font_size=32
            )
        ).arrange(
            DOWN,
            aligned_edge=LEFT,
            buff=0.55
        )

        for point in points:
            dot = Dot(color=YELLOW, radius=0.07)
            dot.next_to(point, LEFT, buff=0.3)
            point.add_to_back(dot)

        points.move_to(ORIGIN + DOWN * 0.3)

        mechanism_scene = VGroup(
            title,
            points
        )

        self.transition(mechanism_scene)

        for point in points:
            self.play(
                FadeIn(point),
                run_time=0.8
            )

        self.wait(2)

        # ======================================
        # 4. DISC PACKING RULE
        # ======================================

        title = self.heading("Disc Packing Rule")

        subtitle = Text(
            "A geometrical way of explaining",
            font_size=32
        )

        subtitle2 = Text(
            "primordia formation",
            font_size=32
        )

        explanation = VGroup(
            subtitle,
            subtitle2
        ).arrange(DOWN, buff=0.25)

        explanation.move_to(ORIGIN)

        disc_scene = VGroup(
            title,
            explanation
        )

        self.transition(disc_scene)
        self.wait(2)

        # ======================================
        # 5. PARASTICHIES
        # ======================================

        title = self.heading("Parastichies")

        definition = Text(
            "A pair of integers (m, n)",
            font_size=34
        )

        upward = MathTex(
            r"m = \text{upward\ sloping\ lines}",
            font_size=31
        )

        downward = MathTex(
            r"n = \text{downward\ sloping\ lines}",
            font_size=31
        )

        definitions = VGroup(
            definition,
            upward,
            downward
        ).arrange(
            DOWN,
            aligned_edge=LEFT,
            buff=0.55
        )

        definitions.move_to(ORIGIN)

        para_scene = VGroup(
            title,
            definitions
        )

        self.transition(para_scene)
        self.wait(2)

        # ======================================
        # 6. PARASTICHY EXAMPLES
        # ======================================

        title = self.heading("Parastichy Patterns")

        pineapple = MathTex(
            r"\text{Pineapple: } (5,8)\rightarrow(5,8)\rightarrow\cdots",
            font_size=32
        )

        primordia = MathTex(
            r"(1,2)\rightarrow(3,2)\rightarrow(3,5)"
            r"\rightarrow(8,5)\rightarrow(8,13)\rightarrow\cdots",
            font_size=30
        )

        corn = MathTex(
            r"\text{Corn cob: } (5,6)\rightarrow(5,6)\rightarrow\cdots",
            font_size=32
        )

        examples = VGroup(
            pineapple,
            primordia,
            corn
        ).arrange(
            DOWN,
            buff=0.8
        )

        examples.move_to(ORIGIN)

        example_scene = VGroup(
            title,
            examples
        )

        self.transition(example_scene)
        self.wait(3)

        # ======================================
        # 7. FIBONACCI NUMBERS
        # ======================================

        title = self.heading("Fibonacci Numbers")

        highlight = Text(
            "Highlight Primordia",
            font_size=35
        )

        arrow = Arrow(
            LEFT,
            RIGHT,
            color=YELLOW,
            buff=0.2
        )

        fibonacci = MathTex(
            r"1,\ 2,\ 3,\ 5,\ 8,\ 13,\ldots",
            font_size=48,
            color=YELLOW
        )

        fib_group = VGroup(
            highlight,
            arrow,
            fibonacci
        ).arrange(
            DOWN,
            buff=0.6
        )

        fib_group.move_to(ORIGIN)

        fib_scene = VGroup(
            title,
            fib_group
        )

        self.transition(fib_scene)
        self.wait(2)

        # ======================================
        # 8. GOLDEN ANGLE
        # ======================================

        title = self.heading("The Golden Angle")

        angle_text = MathTex(
            r"\theta = 137.5^\circ",
            font_size=55,
            color=YELLOW
        )

        relation = MathTex(
            r"\theta = 2\pi\alpha",
            font_size=42
        )

        alpha = MathTex(
            r"\alpha = 2-\phi",
            font_size=42,
            color=GREEN
        )

        angle_group = VGroup(
            angle_text,
            relation,
            alpha
        ).arrange(
            DOWN,
            buff=0.65
        )

        angle_scene = VGroup(
            title,
            angle_group
        )

        self.transition(angle_scene)
        self.wait(3)

        # ======================================
        # 9. GOLDEN RECTANGLE
        # ======================================

        title = self.heading("The Golden Rectangle")

        # Golden ratio
        phi = (1 + np.sqrt(5)) / 2

        # Rectangle dimensions
        height = 2.5
        width = phi * height

        rectangle = Rectangle(
            width=width,
            height=height,
            color=BLUE,
            stroke_width=3
        )

        rectangle.move_to(LEFT * 2.2)

        # Divide into two rectangles
        division = Line(
            rectangle.get_center() + RIGHT * (width / 2 - height / phi),
            rectangle.get_center() + RIGHT * (width / 2 - height / phi)
                + UP * height,
            color=YELLOW,
            stroke_width=3
        )

        # Mathematical relationships
        eq1 = MathTex(
            r"\phi-1=\frac{1}{\phi}",
            font_size=38
        )

        eq2 = MathTex(
            r"\phi^2-\phi=1",
            font_size=38
        )

        equations = VGroup(
            eq1,
            eq2
        ).arrange(
            DOWN,
            buff=0.8
        )

        equations.move_to(RIGHT * 3.5)

        golden_scene = VGroup(
            title,
            rectangle,
            division,
            equations
        )

        self.transition(golden_scene)
        self.wait(3)

        # ======================================
        # 10. END
        # ======================================

        final_text = Text(
            "The Mathematics of Nature",
            font_size=48,
            weight=BOLD,
            color=YELLOW
        )

        self.transition(final_text)
        self.wait(3)
