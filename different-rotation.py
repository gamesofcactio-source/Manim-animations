from manim import *

class diffrentRotation(Scene):
    def construct(self):
        leftSquare = Square()
        rightSquare = Square()
        
        leftSquare.set_fill(RED, opacity=1)
        rightSquare.set_fill(BLUE, opacity=1)

        leftSquare.shift(LEFT*2)
        rightSquare.shift(RIGHT*2)

        self.play(leftSquare.animate.rotate(PI), Rotate(rightSquare, angle=PI), run_time=2 )
        self.wait(1)# waits for 1 sec

