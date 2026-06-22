from manim import *

class twoObject(Scene):
    def construct(self):
        circle = Circle()
        circle.set_fill(ORANGE, opacity=1)
        square = Square()
        square.set_fill(BLUE, opacity=1)

        square.next_to(circle, RIGHT, buff=1)# setting the position
                                             # buff is the distance bettween the two object
        self.play(Create(circle), Create(square))

        
                  
