from manim import *

class MainScene(Scene):
    """演示勾股定理：a² + b² = c²"""
    
    def construct(self):
        # 标题
        title = Text("勾股定理", font_size=48)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)
        
        # 定义直角三角形参数
        a, b = 3, 4  # 两直角边长度
        c = 5        # 斜边长度
        
        # 创建直角三角形
        points = [
            ORIGIN,
            a * RIGHT,
            a * RIGHT + b * UP
        ]
        triangle = Polygon(*points, color=WHITE, stroke_width=3, fill_opacity=0)
        triangle.shift(DOWN * 0.5 + LEFT * 0.5)
        
        # 右角标记
        right_angle = RightAngle(
            Line(ORIGIN, RIGHT),
            Line(ORIGIN, UP),
            length=0.4,
            color=YELLOW
        )
        right_angle.move_to(triangle.get_vertices()[1], aligned_edge=DL)
        
        # 边标签
        a_label = MathTex("a").next_to(triangle, DOWN, buff=0.2)
        b_label = MathTex("b").next_to(triangle, RIGHT, buff=0.2)
        c_label = MathTex("c").move_to(
            (triangle.get_vertices()[0] + triangle.get_vertices()[2]) / 2
        ).shift(0.3 * UL + 0.3 * LEFT)
        
        # 显示三角形
        self.play(Create(triangle))
        self.play(Write(a_label), Write(b_label), Write(c_label))
        self.wait(0.5)
        
        # 在三条边上创建正方形
        # a² 正方形（下方）
        square_a = Square(side_length=a, color=BLUE, fill_opacity=0.3)
        square_a.next_to(triangle, DOWN, buff=0, aligned_edge=UL)
        
        # b² 正方形（右侧）
        square_b = Square(side_length=b, color=GREEN, fill_opacity=0.3)
        square_b.next_to(triangle, RIGHT, buff=0, aligned_edge=UL)
        
        # c² 正方形（斜边外侧）
        square_c = Square(side_length=c, color=RED, fill_opacity=0.3)
        # 旋转对齐到斜边方向
        angle = np.arctan2(b, a)
        square_c.rotate(-angle - PI/4)
        square_c.move_to(triangle.get_vertices()[2])
        square_c.shift(0.5 * UR)
        square_c.shift(RIGHT * 0.5 + UP * 0.5)
        
        # 面积标签
        area_a = MathTex("a^2").move_to(square_a.get_center()).scale(0.7)
        area_b = MathTex("b^2").move_to(square_b.get_center()).scale(0.7)
        area_c = MathTex("c^2").move_to(square_c.get_center()).scale(0.7)
        
        # 动画显示正方形
        self.play(Create(square_a), Write(area_a))
        self.wait(0.3)
        self.play(Create(square_b), Write(area_b))
        self.wait(0.3)
        self.play(Create(square_c), Write(area_c))
        self.wait(0.5)
        
        # 显示公式
        formula = MathTex("a^2", "+", "b^2", "=", "c^2", font_size=48)
        formula.to_edge(DOWN, buff=0.8)
        
        # 逐个显示公式
        self.play(Write(formula[0]))  # a²
        self.wait(0.2)
        self.play(Write(formula[1]))  # +
        self.wait(0.2)
        self.play(Write(formula[2]))  # b²
        self.wait(0.2)
        self.play(Write(formula[3]))  # =
        self.wait(0.2)
        self.play(Write(formula[4]))  # c²
        self.wait(0.3)
        
        # 填充数值演示
        num_formula = MathTex("3^2", "+", "4^2", "=", "5^2", font_size=36)
        num_formula.next_to(formula, DOWN, buff=0.3)
        
        num_result = MathTex("9", "+", "16", "=", "25", font_size=36)
        num_result.next_to(num_formula, DOWN, buff=0.2)
        
        self.play(Write(num_formula))
        self.wait(0.3)
        self.play(Write(num_result))
        self.wait(0.5)
        
        # 高亮强调
        self.play(
            formula.animate.set_color(YELLOW),
            run_time=0.5
        )
        self.wait(2)