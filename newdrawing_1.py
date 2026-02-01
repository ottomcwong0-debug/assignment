import turtle
import time

def draw_panda():
    # 设置窗口
    screen = turtle.Screen()
    screen.title("可爱熊猫")
    screen.bgcolor("light blue")
    
    # 创建画笔
    pen = turtle.Turtle()
    pen.speed(5)
    pen.hideturtle()
    
    # 画熊猫的头部
    def draw_head():
        pen.penup()
        pen.goto(0, 100)
        pen.setheading(0)
        pen.pendown()
        pen.fillcolor("white")
        pen.begin_fill()
        pen.circle(80)
        pen.end_fill()
    
    # 画耳朵
    def draw_ears():
        # 左耳
        pen.penup()
        pen.goto(-50, 180)
        pen.setheading(0)
        pen.pendown()
        pen.fillcolor("black")
        pen.begin_fill()
        pen.circle(25)
        pen.end_fill()
        
        # 右耳
        pen.penup()
        pen.goto(50, 180)
        pen.pendown()
        pen.begin_fill()
        pen.circle(25)
        pen.end_fill()
    
    # 画眼睛
    def draw_eyes():
        # 左眼外圈
        pen.penup()
        pen.goto(-35, 130)
        pen.pendown()
        pen.fillcolor("black")
        pen.begin_fill()
        pen.circle(15)
        pen.end_fill()
        
        # 左眼内圈（白色）
        pen.penup()
        pen.goto(-30, 140)
        pen.pendown()
        pen.fillcolor("white")
        pen.begin_fill()
        pen.circle(5)
        pen.end_fill()
        
        # 右眼外圈
        pen.penup()
        pen.goto(35, 130)
        pen.pendown()
        pen.fillcolor("black")
        pen.begin_fill()
        pen.circle(15)
        pen.end_fill()
        
        # 右眼内圈（白色）
        pen.penup()
        pen.goto(40, 140)
        pen.pendown()
        pen.fillcolor("white")
        pen.begin_fill()
        pen.circle(5)
        pen.end_fill()
    
    # 画鼻子
    def draw_nose():
        pen.penup()
        pen.goto(0, 110)
        pen.pendown()
        pen.fillcolor("black")
        pen.begin_fill()
        pen.circle(10)
        pen.end_fill()
        
        # 鼻子下面的线条
        pen.penup()
        pen.goto(0, 100)
        pen.setheading(270)
        pen.pendown()
        pen.pensize(2)
        pen.forward(15)
    
    # 画嘴巴（微笑）
    def draw_mouth():
        pen.penup()
        pen.goto(-20, 80)
        pen.setheading(-45)
        pen.pendown()
        pen.pensize(3)
        pen.circle(30, 90)
        
        # 嘴部弧线
        pen.penup()
        pen.goto(-15, 70)
        pen.setheading(-30)
        pen.pendown()
        pen.circle(25, 60)
    
    # 画身体
    def draw_body():
        # 上半身
        pen.penup()
        pen.goto(0, 20)
        pen.setheading(0)
        pen.pendown()
        pen.fillcolor("white")
        pen.begin_fill()
        pen.circle(60)
        pen.end_fill()
        
        # 黑色斑块（胸前）
        pen.penup()
        pen.goto(-40, -20)
        pen.setheading(0)
        pen.pendown()
        pen.fillcolor("black")
        pen.begin_fill()
        pen.circle(40)
        pen.end_fill()
    
    # 画手臂
    def draw_arms():
        # 左臂
        pen.penup()
        pen.goto(-80, 40)
        pen.setheading(200)
        pen.pendown()
        pen.fillcolor("black")
        pen.begin_fill()
        pen.circle(30, 180)
        pen.left(90)
        pen.forward(60)
        pen.end_fill()
        
        # 右臂
        pen.penup()
        pen.goto(80, 40)
        pen.setheading(340)
        pen.pendown()
        pen.begin_fill()
        pen.circle(30, 180)
        pen.left(90)
        pen.forward(60)
        pen.end_fill()
    
    # 画腿
    def draw_legs():
        # 左腿
        pen.penup()
        pen.goto(-30, -80)
        pen.setheading(270)
        pen.pendown()
        pen.fillcolor("black")
        pen.begin_fill()
        pen.forward(40)
        pen.right(90)
        pen.forward(25)
        pen.right(90)
        pen.forward(40)
        pen.end_fill()
        
        # 右腿
        pen.penup()
        pen.goto(30, -80)
        pen.setheading(270)
        pen.pendown()
        pen.begin_fill()
        pen.forward(40)
        pen.left(90)
        pen.forward(25)
        pen.left(90)
        pen.forward(40)
        pen.end_fill()
    
    # 添加竹子（熊猫的食物）
    def draw_bamboo():
        pen.penup()
        pen.goto(120, -50)
        pen.setheading(90)
        pen.pendown()
        pen.pensize(3)
        
        # 竹子杆
        pen.fillcolor("light green")
        for i in range(3):
            pen.begin_fill()
            pen.forward(80)
            pen.right(90)
            pen.forward(10)
            pen.right(90)
            pen.forward(80)
            pen.right(90)
            pen.forward(10)
            pen.end_fill()
            pen.right(90)
            pen.forward(90)
        
        # 竹叶
        pen.pensize(2)
        pen.fillcolor("green")
        for i in range(3):
            pen.penup()
            pen.goto(125 + i*10, 80 - i*20)
            pen.setheading(45)
            pen.pendown()
            pen.begin_fill()
            pen.forward(30)
            pen.left(120)
            pen.forward(20)
            pen.left(120)
            pen.forward(20)
            pen.end_fill()
    
      
    # 执行绘制函数
    print("正在绘制熊猫...")
    draw_head()
    draw_ears()
    draw_eyes()
    draw_nose()
    draw_mouth()
    draw_body()
    draw_arms()
    draw_legs()
    draw_bamboo()
    
    print("绘制完成！")
    screen.mainloop()

def main():
    print("=" * 50)
    print("欢迎使用 Turtle 绘图程序")
    print("=" * 50)
    print("\n准备绘制可爱的熊猫...")
    time.sleep(1)
    
    draw_panda()

if __name__ == "__main__":
    main()