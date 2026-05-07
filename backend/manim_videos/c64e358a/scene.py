from manim import *

class MainScene(Scene):
    """演示勾股定理：a² + b² = c²"""
    
    def construct(self):
        # 标题
        title = Text("勾股定理", font_size=48)
        title.to_edge(UP)
        self.play(Write(title))
        
        # 创建直角三角形 (3-4-5勾股数)
        a, b = 3, 4
        
        # 定义三角形顶点
        v0 = ORIGIN
        v1 = a * RIGHT
        v2 = a * RIGHT + b * UP
        
        triangle = Polygon(
            v0, v1, v2,
            color=BLUE,
            fill_color=BLUE,
            fill_opacity=0.3,
            stroke_width=3
        )
        
        # 直角标记
        right_angle = RightAngle(
            Line(v0, v1),
            Line(v0, v2),
            length=0.4,
            color=YELLOW
        )
        
        # 边长标签
        a_label = MathTex("a", color=WHITE).next_to(triangle, DOWN, buff=0.3)
        b_label = MathTex("b", color=WHITE).next_to(triangle, RIGHT, buff=0.3)
        c_label = MathTex("c", color=WHITE).move_to(
            (v1 + v2) / 2 + 0.3 * UL
        )
        
        # 显示三角形
        self.play(Create(triangle))
        self.play(Create(right_angle))
        self.play(Write(a_label), Write(b_label), Write(c_label))
        self.wait(0.5)
        
        # 在三角形旁边显示公式
        formula = MathTex("a^2", "+", "b^2", "=", "c^2")
        formula.scale(1.5)
        formula.to_edge(DOWN, buff=1.5)
        
        # 动画显示公式
        self.play(Write(formula[0]))
        self.play(Write(formula[1]))
        self.play(Write(formula[2]))
        self.play(Write(formula[3]))
        self.play(Write(formula[4]))
        self.wait(0.5)
        
        # 填充具体数值
        numbers = MathTex("3^2", "+", "4^2", "=", "5^2", color=YELLOW)
        numbers.scale(1.2)
        numbers.next_to(formula, DOWN, buff=0.5)
        
        self.play(Write(numbers[0]))
        self.play(Write(numbers[1]))
        self.play(Write(numbers[2]))
        self.play(Write(numbers[3]))
        self.play(Write(numbers[4]))
        
        # 计算结果
        result = MathTex("9", "+", "16", "=", "25", color=GREEN)
        result.scale(1.2)
        result.next_to(numbers, DOWN, buff=0.5)
        
        self.play(Write(result[0]))
        self.play(Write(result[1]))
        self.play(Write(result[2]))
        self.play(Write(result[3]))
        self.play(Write(result[4]))
        
        # 高亮显示公式
        self.play(
            formula.animate.set_color(YELLOW),
            run_time=0.5
        )
        
        self.wait(2)