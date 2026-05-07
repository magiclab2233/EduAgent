from manim import *

class MainScene(Scene):
    """演示勾股定理 a² + b² = c²"""
    
    def construct(self):
        # 标题
        title = Text("勾股定理", font_size=56)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(0.5)
        
        # 定义三角形边长
        a, b, c = 3, 4, 5
        
        # 创建直角三角形
        tri_points = [
            ORIGIN,
            a * RIGHT,
            a * RIGHT + b * UP
        ]
        triangle = Polygon(*tri_points, color=BLUE, fill_opacity=0.3)
        
        # 直角标记
        right_angle = RightAngle(
            Line(ORIGIN, a * RIGHT),
            Line(ORIGIN, b * UP),
            length=0.4,
            color=YELLOW
        )
        right_angle.next_to(triangle.get_vertices()[1], DL, buff=0)
        
        # 显示三角形
        self.play(Create(triangle), Create(right_angle))
        self.wait(0.5)
        
        # 边长标签
        a_label = MathTex("a", color=RED).next_to(triangle, DOWN, buff=0.2)
        b_label = MathTex("b", color=GREEN).next_to(triangle, RIGHT, buff=0.2)
        c_label = MathTex("c", color=YELLOW).move_to(
            (triangle.get_vertices()[0] + triangle.get_vertices()[2]) / 2
        ).shift(0.4 * UL)
        
        self.play(Write(a_label), Write(b_label), Write(c_label))
        self.wait(0.5)
        
        # 创建三个正方形
        # a² 正方形 (在a边上)
        square_a = Square(side_length=a, color=RED, fill_opacity=0.2)
        square_a.next_to(triangle.get_vertices()[0], DOWN, buff=0)
        square_a.align_to(triangle.get_vertices()[0], LEFT)
        
        # b² 正方形 (在b边上)
        square_b = Square(side_length=b, color=GREEN, fill_opacity=0.2)
        square_b.next_to(triangle.get_vertices()[1], RIGHT, buff=0)
        square_b.align_to(triangle.get_vertices()[1], UP)
        
        # c² 正方形 (在c边上)
        square_c = Square(side_length=c, color=YELLOW, fill_opacity=0.2)
        square_c.move_to(triangle.get_vertices()[2])
        square_c.shift((c/2 + 0.3) * UR)
        
        # 标签 for squares
        sq_a_label = MathTex("a^2", color=RED, font_size=36).move_to(square_a.get_center())
        sq_b_label = MathTex("b^2", color=GREEN, font_size=36).move_to(square_b.get_center())
        sq_c_label = MathTex("c^2", color=YELLOW, font_size=36).move_to(square_c.get_center())
        
        # 依次显示三个正方形
        self.play(Create(square_a))
        self.play(Write(sq_a_label))
        self.wait(0.3)
        
        self.play(Create(square_b))
        self.play(Write(sq_b_label))
        self.wait(0.3)
        
        self.play(Create(square_c))
        self.play(Write(sq_c_label))
        self.wait(0.5)
        
        # 公式
        formula = MathTex("a^2 + b^2 = c^2", font_size=52)
        formula.to_edge(DOWN, buff=0.8)
        
        # 颜色对应
        formula[0].set_color(RED)   # a²
        formula[2].set_color(GREEN)  # b²
        formula[4].set_color(YELLOW) # c²
        
        # 显示公式
        self.play(Write(formula))
        self.wait(0.5)
        
        # 数值代入演示
        values = MathTex("3^2 + 4^2 = 5^2", font_size=44)
        values.next_to(formula, DOWN, buff=0.4)
        
        self.play(Write(values))
        self.wait(0.5)
        
        calc = MathTex("9 + 16 = 25", font_size=44)
        calc.next_to(values, DOWN, buff=0.3)
        
        self.play(Write(calc))
        self.wait(1)
        
        # 高亮强调
        self.play(Circumscribe(formula, color=YELLOW, run_time=1))
        self.wait(2)