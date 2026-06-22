from manim import * # this includes all the conent for the lib

class CreateCircle(Scene):
    def construct(self): # Manim automatically runs this method to build the video
        circle = Circle()  
        circle.set_fill(PINK, opacity=0.5)          
        self.play(Create(circle))  
        

