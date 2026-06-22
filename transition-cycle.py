from manim import *

class transitionCycle(Scene):
    def construct(self):
        c = Circle()
        t1 = Square()
        t2 = Triangle()
        t3 = Rectangle()

        for t in [t1,t2,t3]:
            self.wait(0.5)
            self.play(Transform(c, t))
            self.wait(0.5)
