from manim import *

class circleToSquare(Scene):
    def construct(self):
        square = Square()
        circle = Circle()

        self.play(Create(square))
        self.play(square.animate.rotate(PI/2))
        self.play(Transform(square, circle))
        self.play(square.animate.set_fill(RED, opacity=1))
