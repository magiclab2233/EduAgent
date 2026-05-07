
from manim import *

class MainScene(Scene):
    """Demonstrate the Pythagorean theorem: a² + b² = c²."""
    
    def construct(self):
        # Title
        title = Text("勾股定理", font_size=48)
        title.to_edge(UP)
        self.play(Write(title))
        
        # Create right triangle
        a, b = 3, 4  # sides
        triangle = Polygon(
            ORIGIN,
            a * RIGHT,
            a * RIGHT + b * UP,
            color=WHITE,
            stroke_width=2
        )
        triangle.move_to(ORIGIN)
        
        # Right angle marker
        right_angle = RightAngle(
            Line(ORIGIN, RIGHT),
            Line(ORIGIN, UP),
            length=0.3,
            color=YELLOW
        )
        right_angle.move_to(triangle.get_vertices()[1], aligned_edge=DL)
        
        # Labels
        a_label = MathTex("a").next_to(triangle, DOWN)
        b_label = MathTex("b").next_to(triangle, RIGHT)
        c_label = MathTex("c").move_to(
            (triangle.get_vertices()[0] + triangle.get_vertices()[2]) / 2
        ).shift(0.3 * UL)
        
        # Show triangle
        self.play(Create(triangle), Create(right_angle))
        self.play(Write(a_label), Write(b_label), Write(c_label))
        self.wait(0.5)
        
        # Formula
        formula = MathTex("a^2", "+", "b^2", "=", "c^2")
        formula.scale(1.5)
        formula.to_edge(DOWN, buff=1)
        
        # Animate formula parts
        self.play(Write(formula[0]))  # a²
        self.play(Write(formula[1]))  # +
        self.play(Write(formula[2]))  # b²
        self.play(Write(formula[3]))  # =
        self.play(Write(formula[4]))  # c²
        
        # Highlight
        self.play(
            formula.animate.set_color(YELLOW),
            run_time=0.5
        )
        self.wait(2)
