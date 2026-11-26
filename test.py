
from manim import *

class FirstAnimation(Scene):
    def construct(self):
        circle = Circle(color=BLUE)
        square = Square(color=YELLOW)

        self.play(Create(circle))
        self.play(Transform(circle, square))
        self.wait(2)

