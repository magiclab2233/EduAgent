from manim import *

class MainScene(Scene):
    """演示向量加法的平行四边形法则"""
    
    def construct(self):
        # 标题
        title = Text("向量加法的平行四边形法则", font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        
        # 创建坐标平面
        plane = NumberPlane(
            x_range=[-1, 6, 1],
            y_range=[-1, 5, 1],
            x_length=7,
            y_length=6,
        )
        plane.shift(DOWN * 0.5)
        self.add(plane)
        self.play(Create(plane))
        
        # 定义原点
        origin = plane.c2p(0, 0)
        
        # 向量 a (终点在 3, 1)
        vec_a = Arrow(
            origin,
            plane.c2p(3, 1),
            color=RED,
            buff=0
        )
        label_a = MathTex(r"\vec{a}", color=RED, font_size=36)
        label_a.next_to(vec_a, UP, buff=0.1)
        
        # 向量 b (终点在 1, 3)
        vec_b = Arrow(
            origin,
            plane.c2p(1, 3),
            color=BLUE,
            buff=0
        )
        label_b = MathTex(r"\vec{b}", color=BLUE, font_size=36)
        label_b.next_to(vec_b, LEFT, buff=0.1)
        
        # 绘制原始向量
        self.play(Create(vec_a), Write(label_a))
        self.play(Create(vec_b), Write(label_b))
        self.wait(0.5)
        
        # 提示文本
        hint = Text("平行四边形法则", font_size=28)
        hint.to_edge(DOWN)
        hint.shift(UP * 0.5)
        self.play(Write(hint))
        self.play FadeOut(hint)
        
        # 复制向量 a 到 b 的终点 (平移)
        end_of_b = plane.c2p(1, 3)
        vec_a_translated = Arrow(
            end_of_b,
            plane.c2p(4, 4),
            color=RED,
            buff=0
        )
        vec_a_translated.set_opacity(0.5)
        label_a2 = MathTex(r"\vec{a}", color=RED, font_size=30)
        label_a2.next_to(vec_a_translated, RIGHT, buff=0.1)
        
        # 复制向量 b 到 a 的终点 (平移)
        end_of_a = plane.c2p(3, 1)
        vec_b_translated = Arrow(
            end_of_a,
            plane.c2p(4, 4),
            color=BLUE,
            buff=0
        )
        vec_b_translated.set_opacity(0.5)
        label_b2 = MathTex(r"\vec{b}", color=BLUE, font_size=30)
        label_b2.next_to(vec_b_translated, UP, buff=0.1)
        
        # 虚线显示平行四边形边
        dashed_a = DashedLine(
            end_of_b,
            plane.c2p(4, 4),
            color=RED,
            dash_length=0.1
        )
        dashed_b = DashedLine(
            end_of_a,
            plane.c2p(4, 4),
            color=BLUE,
            dash_length=0.1
        )
        
        self.play(
            Transform(vec_a.copy(), vec_a_translated),
            Write(label_a2)
        )
        self.play(
            Transform(vec_b.copy(), vec_b_translated),
            Write(label_b2)
        )
        
        # 绘制虚线
        self.play(Create(dashed_a), Create(dashed_b))
        self.wait(0.5)
        
        # 结果向量 (从原点到 4, 4)
        vec_sum = Arrow(
            origin,
            plane.c2p(4, 4),
            color=GREEN,
            buff=0
        )
        label_sum = MathTex(
            r"\vec{a} + \vec{b}",
            color=GREEN,
            font_size=36
        )
        label_sum.next_to(vec_sum, RIGHT, buff=0.1)
        
        # 绘制结果向量
        self.play(Create(vec_sum), Write(label_sum))
        self.wait(0.5)
        
        # 公式
        formula = MathTex(
            r"\vec{a} + \vec{b} = (3,1) + (1,3) = (4,4)",
            font_size=32
        )
        formula.to_edge(DOWN)
        formula.shift(UP * 0.5)
        self.play(Write(formula))
        
        self.wait(2)