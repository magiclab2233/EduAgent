from manim import *

class MainScene(Scene):
    """演示勾股定理：a² + b² = c²"""
    
    def construct(self):
        # 标题
        title = Text("勾股定理", font_size=48)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)
        
        # 创建直角三角形 (3-4-5勾股定理)
        a, b = 3, 4
        triangle = Polygon(
            ORIGIN,
            a * RIGHT,
            a * RIGHT + b * UP,
            color=WHITE,
            stroke_width=3,
            fill_opacity=0.1,
            fill_color=BLUE
        )
        triangle.move_to(ORIGIN + LEFT * 0.5)
        
        # 标识直角
        right_angle = RightAngle(
            Line(ORIGIN, 0.5 * RIGHT),
            Line(ORIGIN, 0.5 * UP),
            length=0.4,
            color=YELLOW
        )
        right_angle.next_to(triangle.get_vertices()[1], DL, buff=0)
        
        # 边长标签
        a_label = MathTex("a", color=RED).next_to(triangle, DOWN, buff=0.2)
        b_label = MathTex("b", color=GREEN).next_to(triangle, RIGHT, buff=0.2)
        c_label = MathTex("c", color=YELLOW).move_to(
            (triangle.get_vertices()[0] + triangle.get_vertices()[2]) / 2
        ).shift(0.4 * UL)
        
        # 显示三角形
        self.play(Create(triangle), Create(right_angle))
        self.play(Write(a_label), Write(b_label), Write(c_label))
        self.wait(0.5)
        
        # 在各边上创建正方形
        # 边a上的正方形 (红色)
        square_a = Square(side_length=a, color=RED, fill_opacity=0.3)
        square_a.next_to(triangle, DOWN, buff=0)
        square_a.align_to(triangle.get_vertex(1), RIGHT)
        
        # 边b上的正方形 (绿色)
        square_b = Square(side_length=b, color=GREEN, fill_opacity=0.3)
        square_b.next_to(triangle, RIGHT, buff=0)
        square_b.align_to(triangle.get_vertex(2), DOWN)
        
        # 边c上的正方形 (黄色)
        c = np.sqrt(a**2 + b**2)
        square_c = Square(side_length=c, color=YELLOW, fill_opacity=0.3)
        square_c.next_to(square_a, RIGHT, buff=0)
        square_c.align_to(square_b, DOWN)
        
        # 显示正方形标签
        a2_label = MathTex("a²", color=RED, font_size=36).move_to(square_a.get_center())
        b2_label = MathTex("b²", color=GREEN, font_size=36).move_to(square_b.get_center())
        c2_label = MathTex("c²", color=YELLOW, font_size=36).move_to(square_c.get_center())
        
        # 依次显示正方形
        self.play(Create(square_a), Write(a2_label))
        self.wait(0.3)
        self.play(Create(square_b), Write(b2_label))
        self.wait(0.3)
        self.play(Create(square_c), Write(c2_label))
        self.wait(0.5)
        
        # 显示公式
        formula = MathTex("a^2", "+", "b^2", "=", "c^2", font_size=48)
        formula.to_edge(DOWN, buff=1.2)
        
        # 公式颜色
        formula[0].set_color(RED)
        formula[2].set_color(GREEN)
        formula[4].set_color(YELLOW)
        
        # 逐个写入公式
        self.play(Write(formula[0]))
        self.play(Write(formula[1]))
        self.play(Write(formula[2]))
        self.play(Write(formula[3]))
        self.play(Write(formula[4]))
        self.wait(0.5)
        
        # 具体数值
        values = MathTex("3^2", "+", "4^2", "=", "5^2", font_size=48)
        values.next_to(formula, DOWN, buff=0.5)
        
        values[0].set_color(RED)
        values[2].set_color(GREEN)
        values[4].set_color(YELLOW)
        
        self.play(Write(values))
        self.wait(0.5)
        
        # 计算结果
        result = MathTex("9", "+", "16", "=", "25", font_size=48)
        result.next_to(values, DOWN, buff=0.5)
        
        result[0].set_color(RED)
        result[2].set_color(GREEN)
        result[4].set_color(YELLOW)
        
        self.play(Write(result))
        self.wait(0.5)
        
        # 高亮整个公式
        self.play(
            formula.animate.set_color(WHITE),
            values.animate.set_color(WHITE),
            result.animate.set_color(WHITE),
            run_time=0.5
        )
        
        # 框选最终公式
        box = SurroundingRectangle(result, color=WHITE, stroke_width=2)
        self.play(Create(box))
        
        # 等待最终展示
        self.wait(2)