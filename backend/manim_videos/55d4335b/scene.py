from manim import *

class MainScene(Scene):
    """演示圆的面积公式 πr²"""
    
    def construct(self):
        # 标题
        title = Text("圆的面积公式", font_size=48)
        title.to_edge(UP)
        self.play(Write(title))
        
        # 绘制圆形
        circle = Circle(radius=2, color=BLUE)
        circle.shift(LEFT * 3)
        
        # 显示半径
        radius_line = Line(LEFT * 3, LEFT, color=YELLOW)
        radius_label = MathTex("r", font_size=36).next_to(radius_line, DOWN)
        
        self.play(Create(circle), Write(radius_label))
        self.play(Create(radius_line))
        self.wait(1)
        
        # 面积公式
        formula = MathTex(r"A = \pi r^2", font_size=56)
        formula.to_edge(UP)
        formula.shift(RIGHT * 2)
        
        # 解释公式
        explanation = VGroup(
            MathTex(r"A = \pi r^2", font_size=36),
            Text("π ≈ 3.14159...", font_size=24)
        ).arrange(DOWN, buff=0.5)
        explanation.shift(RIGHT * 2)
        
        self.play(Write(formula))
        self.wait(1)
        
        # 用面积图演示
        axes = Axes(
            x_range=[0, 7, 1],
            y_range=[0, 50, 10],
            x_length=4,
            y_length=4,
            axis_config={"include_tip": True}
        ).shift(UP * 0.5 + LEFT * 0.5)
        
        # y = πx² 的函数图像
        graph = axes.plot(lambda x: 3.14159 * x**2, x_range=[0, 2], color=BLUE)
        
        self.play(Create(axes), Create(graph))
        
        # 添加标注
        area_text = MathTex(r"A = \pi r^2", font_size=28)
        area_text.next_to(graph, UP)
        
        self.play(Write(area_text))
        self.wait(2)