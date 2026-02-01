import turtle
import random
import math

def draw_fish():
    # 设置窗口
    screen = turtle.Screen()
    screen.title("海底热带鱼")
    screen.bgcolor("#1a3c5a")  # 深海蓝色
    screen.setup(width=900, height=700)
    
    # 创建画笔
    pen = turtle.Turtle()
    pen.speed(0)  # 最快速度
    pen.hideturtle()
    
    # 鱼的颜色选项
    fish_colors = [
        ("#FF6B6B", "#FF8E8E"),  # 红色系
        ("#4ECDC4", "#88D3CE"),  # 青色系
        ("#FFD166", "#FFE0A3"),  # 黄色系
        ("#06D6A0", "#4AE8B8"),  # 绿色系
        ("#118AB2", "#5BB2D1"),  # 蓝色系
        ("#9D4EDD", "#B97BEA"),  # 紫色系
        ("#FF9E6D", "#FFB696")   # 橙色系
    ]
    
    # 绘制水泡
    def draw_bubble(x, y, size):
        bubble = turtle.Turtle()
        bubble.hideturtle()
        bubble.penup()
        bubble.goto(x, y)
        bubble.pendown()
        
        # 气泡外圈
        bubble.color("white")
        bubble.fillcolor("white")
        bubble.begin_fill()
        bubble.circle(size)
        bubble.end_fill()
        
        # 气泡高光
        bubble.penup()
        bubble.goto(x + size/3, y + size/3)
        bubble.pendown()
        bubble.color("#E0F7FA")
        bubble.fillcolor("#E0F7FA")
        bubble.begin_fill()
        bubble.circle(size/4)
        bubble.end_fill()
        
        return bubble
    
    # 绘制海草
    def draw_seaweed(x, y, height):
        weed = turtle.Turtle()
        weed.hideturtle()
        weed.penup()
        weed.goto(x, y)
        weed.setheading(90)
        weed.pendown()
        
        weed.color("#2E7D32")
        weed.pensize(3)
        
        # 绘制海草主干
        weed.forward(height * 0.3)
        
        # 绘制海草叶子
        for _ in range(4):
            # 左侧叶子
            weed.left(45)
            weed.forward(height * 0.2)
            weed.backward(height * 0.2)
            weed.right(45)
            
            # 右侧叶子
            weed.right(45)
            weed.forward(height * 0.2)
            weed.backward(height * 0.2)
            weed.left(45)
            
            # 继续向上
            weed.forward(height * 0.15)
    
    # 绘制一条鱼
    def draw_single_fish(x, y, size, direction, color_pair):
        fish = turtle.Turtle()
        fish.hideturtle()
        fish.speed(0)
        
        # 设置位置和方向
        fish.penup()
        fish.goto(x, y)
        fish.setheading(direction)
        fish.pendown()
        
        main_color, accent_color = color_pair
        
        # 绘制鱼身
        fish.color(main_color)
        fish.fillcolor(main_color)
        fish.begin_fill()
        
        # 鱼身（椭圆形）
        fish.circle(size * 10, 70)
        fish.left(110)
        fish.circle(size * 15, 70)
        fish.left(110)
        fish.circle(size * 10, 70)
        
        fish.end_fill()
        
        # 绘制鱼尾
        fish.penup()
        fish.goto(x, y)
        fish.setheading(direction + 180)
        fish.pendown()
        
        fish.color(accent_color)
        fish.fillcolor(accent_color)
        fish.begin_fill()
        
        # 鱼尾
        fish.right(30)
        fish.forward(size * 15)
        fish.left(120)
        fish.forward(size * 15)
        fish.left(120)
        fish.forward(size * 15)
        
        fish.end_fill()
        
        # 绘制鱼鳍（背鳍）
        fish.penup()
        fish.goto(x + size * 5 * math.cos(math.radians(direction)), 
                  y + size * 5 * math.sin(math.radians(direction)))
        fish.setheading(direction + 90)
        fish.pendown()
        
        fish.color(accent_color)
        fish.fillcolor(accent_color)
        fish.begin_fill()
        
        fish.forward(size * 8)
        fish.right(120)
        fish.forward(size * 12)
        fish.right(120)
        fish.forward(size * 12)
        
        fish.end_fill()
        
        # 绘制鱼鳍（腹鳍）
        fish.penup()
        fish.goto(x + size * 5 * math.cos(math.radians(direction)), 
                  y + size * 5 * math.sin(math.radians(direction)))
        fish.setheading(direction - 90)
        fish.pendown()
        
        fish.begin_fill()
        
        fish.forward(size * 6)
        fish.left(120)
        fish.forward(size * 10)
        fish.left(120)
        fish.forward(size * 10)
        
        fish.end_fill()
        
        # 绘制鱼眼
        fish.penup()
        fish.goto(x + size * 12 * math.cos(math.radians(direction)), 
                  y + size * 12 * math.sin(math.radians(direction)))
        fish.setheading(direction)
        fish.pendown()
        
        # 眼白
        fish.color("white")
        fish.fillcolor("white")
        fish.begin_fill()
        fish.circle(size * 2)
        fish.end_fill()
        
        # 眼珠
        fish.color("black")
        fish.fillcolor("black")
        fish.begin_fill()
        fish.circle(size)
        fish.end_fill()
        
        # 眼睛高光
        fish.penup()
        fish.goto(x + size * 13.5 * math.cos(math.radians(direction)), 
                  y + size * 13.5 * math.sin(math.radians(direction)))
        fish.pendown()
        
        fish.color("white")
        fish.fillcolor("white")
        fish.begin_fill()
        fish.circle(size * 0.5)
        fish.end_fill()
        
        # 绘制鱼嘴
        fish.penup()
        fish.goto(x + size * 18 * math.cos(math.radians(direction)), 
                  y + size * 18 * math.sin(math.radians(direction)))
        fish.setheading(direction + 90)
        fish.pendown()
        
        fish.color("#FF5252")
        fish.fillcolor("#FF5252")
        fish.begin_fill()
        
        fish.circle(size * 1.5, 180)
        fish.left(90)
        fish.forward(size * 3)
        
        fish.end_fill()
        
        # 绘制鱼鳞
        fish.penup()
        fish.color(main_color)
        for i in range(5):
            scale_x = x + (size * (8 - i * 2)) * math.cos(math.radians(direction))
            scale_y = y + (size * (8 - i * 2)) * math.sin(math.radians(direction))
            
            fish.goto(scale_x, scale_y)
            
            # 左侧鳞片
            fish.setheading(direction - 90)
            fish.pendown()
            fish.circle(size * 1.5, 180)
            fish.penup()
            
            # 右侧鳞片
            fish.goto(scale_x, scale_y)
            fish.setheading(direction + 90)
            fish.pendown()
            fish.circle(size * 1.5, 180)
            fish.penup()
        
        return fish
    
    # 绘制不同种类的鱼
    def draw_fish_variety():
        fishes = []
        
        # 第一条鱼（大鱼，中间）
        fish1 = draw_single_fish(0, 0, 2.5, 0, fish_colors[0])
        fishes.append(fish1)
        
        # 第二条鱼（向右游的小鱼）
        fish2 = draw_single_fish(-150, 100, 1.5, 30, fish_colors[2])
        fishes.append(fish2)
        
        # 第三条鱼（向左游的中等鱼）
        fish3 = draw_single_fish(200, -80, 2.0, 150, fish_colors[4])
        fishes.append(fish3)
        
        # 第四条鱼（向上游的小鱼）
        fish4 = draw_single_fish(-100, -150, 1.2, 90, fish_colors[1])
        fishes.append(fish4)
        
        # 第五条鱼（向下游的鱼）
        fish5 = draw_single_fish(150, 120, 1.8, 270, fish_colors[3])
        fishes.append(fish5)
        
        # 第六条鱼（对角线游的紫色鱼）
        fish6 = draw_single_fish(-200, 180, 1.4, 315, fish_colors[5])
        fishes.append(fish6)
        
        # 第七条鱼（橙色鱼）
        fish7 = draw_single_fish(180, -180, 1.6, 225, fish_colors[6])
        fishes.append(fish7)
        
        return fishes
    
    # 绘制海底场景
    def draw_seabed():
        # 绘制海草
        for x in range(-400, 401, 80):
            height = random.randint(80, 150)
            draw_seaweed(x, -300, height)
        
        # 绘制海底沙地
        sand = turtle.Turtle()
        sand.hideturtle()
        sand.penup()
        sand.goto(-450, -320)
        sand.pendown()
        
        sand.color("#E0B589")
        sand.fillcolor("#E0B589")
        sand.begin_fill()
        
        for _ in range(2):
            sand.forward(900)
            sand.right(90)
            sand.forward(100)
            sand.right(90)
        
        sand.end_fill()
        
        # 绘制海底石头
        for _ in range(10):
            stone = turtle.Turtle()
            stone.hideturtle()
            stone.penup()
            
            stone_x = random.randint(-400, 400)
            stone_y = random.randint(-350, -300)
            stone_size = random.randint(20, 50)
            
            stone.goto(stone_x, stone_y)
            stone.pendown()
            
            stone.color("#8D6E63")
            stone.fillcolor("#8D6E63")
            stone.begin_fill()
            
            for _ in range(6):
                stone.forward(stone_size)
                stone.right(60)
            
            stone.end_fill()
        
        # 绘制海星
        for _ in range(5):
            star = turtle.Turtle()
            star.hideturtle()
            star.penup()
            
            star_x = random.randint(-400, 400)
            star_y = random.randint(-340, -310)
            
            star.goto(star_x, star_y)
            star.setheading(random.randint(0, 360))
            star.pendown()
            
            star.color("#FF6B6B")
            star.fillcolor("#FF6B6B")
            star.begin_fill()
            
            for _ in range(5):
                star.forward(20)
                star.right(144)
            
            star.end_fill()
    
    # 绘制水泡
    def draw_bubbles():
        bubbles = []
        
        # 创建多个水泡
        for _ in range(15):
            x = random.randint(-400, 400)
            y = random.randint(-200, 200)
            size = random.randint(5, 15)
            bubble = draw_bubble(x, y, size)
            bubbles.append(bubble)
        
        return bubbles
    
    # 添加文字说明
    def add_text():
        text = turtle.Turtle()
        text.hideturtle()
        text.penup()
        text.color("white")
        
        # 标题
        text.goto(0, 300)
        text.write("海底热带鱼乐园", align="center", 
                  font=("华文楷体", 28, "bold"))
        
        # 说明
        text.goto(0, 260)
        text.write("七种不同颜色的热带鱼在海底畅游", align="center",
                  font=("楷体", 16, "normal"))
        
        # 颜色说明
        text.goto(0, -360)
        text.write("红 | 黄 | 青 | 绿 | 蓝 | 紫 | 橙", align="center",
                  font=("楷体", 14, "bold"))
        
        # 退出提示
        text.goto(0, -390)
        text.write("点击窗口关闭程序", align="center",
                  font=("楷体", 12, "italic"))
    
    # 创建动画效果（鱼游动）
    def animate_fish(fishes, bubbles):
        screen.tracer(0)  # 关闭自动更新
        
        # 鱼的位置和移动数据
        fish_data = []
        for fish in fishes:
            fish_data.append({
                'turtle': fish,
                'x': fish.xcor(),
                'y': fish.ycor(),
                'direction': random.randint(0, 360),
                'speed': random.uniform(0.5, 1.5),
                'wiggle': random.uniform(0.01, 0.05),
                'wiggle_offset': random.uniform(0, math.pi * 2)
            })
        
        # 气泡位置和移动数据
        bubble_data = []
        for bubble in bubbles:
            bubble_data.append({
                'turtle': bubble,
                'x': bubble.xcor(),
                'y': bubble.ycor(),
                'speed': random.uniform(0.3, 0.8)
            })
        
        def update_animation():
            for data in fish_data:
                fish = data['turtle']
                
                # 更新摆动
                data['wiggle_offset'] += data['wiggle']
                
                # 计算新的方向（带摆动）
                wiggle_angle = math.sin(data['wiggle_offset']) * 10
                current_direction = data['direction'] + wiggle_angle
                
                # 计算新位置
                dx = math.cos(math.radians(current_direction)) * data['speed']
                dy = math.sin(math.radians(current_direction)) * data['speed']
                
                data['x'] += dx
                data['y'] += dy
                
                # 边界检查
                if data['x'] > 400 or data['x'] < -400:
                    data['direction'] = 180 - data['direction']
                if data['y'] > 300 or data['y'] < -300:
                    data['direction'] = -data['direction']
                
                # 更新鱼的位置和方向
                fish.penup()
                fish.goto(data['x'], data['y'])
                fish.setheading(current_direction)
            
            for data in bubble_data:
                bubble = data['turtle']
                
                # 气泡向上移动
                data['y'] += data['speed']
                
                # 如果气泡超出顶部，重置到底部
                if data['y'] > 320:
                    data['y'] = -320
                    data['x'] = random.randint(-400, 400)
                
                bubble.penup()
                bubble.goto(data['x'], data['y'])
            
            screen.update()
            screen.ontimer(update_animation, 50)  # 20fps
        
        # 开始动画
        update_animation()
    
    print("正在绘制海底世界...")
    print("绘制海床和装饰...")
    
    # 绘制场景
    draw_seabed()
    bubbles = draw_bubbles()
    fishes = draw_fish_variety()
    add_text()
    
    print("海底世界绘制完成！")
    print("启动动画效果...")
    
    # 启动动画
    animate_fish(fishes, bubbles)
    
    # 等待点击关闭
    screen.exitonclick()

def main():
    print("=" * 60)
    print("          海底热带鱼绘图程序")
    print("=" * 60)
    print("\n程序特点:")
    print("1. 七种不同颜色的热带鱼")
    print("2. 鱼鳞、鱼鳍、鱼眼等细节完整")
    print("3. 海底沙地、海草、石头装饰")
    print("4. 上升的气泡动画")
    print("5. 鱼的游动动画效果")
    print("\n正在创建海底世界...")
    
    draw_fish()

if __name__ == "__main__":
    main()