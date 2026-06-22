from manim import *

class Transition(Scene):
    def construct(self): # Manim automatically runs this method to build the video
        circle = Circle()
        square = Square()
        circle.set_fill(PINK, opacity=0.5)          
        square.set_fill(RED, opacity=0.5)
        square.rotate(PI)# 360 degree
        self.play(Create(circle))  
        self.play(Transform(circle, square))
