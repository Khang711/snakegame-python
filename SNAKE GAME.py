#snake game
from turtle import Screen, Turtle
import random
import time
#set up
s = Screen()
s.setup(width = 600, height = 600)
s.bgcolor('black')
s.title('Snake game')
s.tracer(0)
s.listen()
#function for penupdown
def goto_location(x,y):
    #lmk here how i could make it so any turtle can do this and if this is optimal
    grid_turtle.penup()
    grid_turtle.goto(x,y)
    grid_turtle.pendown()
#make a grid for the canvas
grid_turtle = Turtle()
grid_turtle.goto(-300,300)
grid_turtle.pencolor('white')
turtlehelper_x = grid_turtle.xcor()
turtlehelper_y = grid_turtle.ycor()
#make grid
for i in range(31):
    #make x_axis lines
    goto_location(turtlehelper_x, 300)
    grid_turtle.setheading(270)
    grid_turtle.forward(600)
    turtlehelper_x += 20
    #make y_axis lines
    goto_location(-300, turtlehelper_y)
    grid_turtle.setheading(0)
    grid_turtle.forward(600)
    turtlehelper_y -= 20
s.update()
#______ CLASS FOR SNAKE _________
class the_snake:
    def __init__(self):
        self.snake = []
    def add_cube(self):
        t = Turtle('square')
        self.snake.append(t)
        t.name = f'turtle_{len(self.snake)-1}'
        t.color('green')
        t.penup()
        t.goto(-10,10)
        return t
    def change_pos(self): #main change pos
        corxgoto = self.snake[-1].xcor()
        corygoto = self.snake[-1].ycor()
        self.snake[-1].goto(corxgoto-20, corygoto-20)
    def update_pos(self): #game start change pos
        xstart = self.snake[0].xcor()
        ystart = self.snake[0].ycor()
        for item in self.snake:
            startpos = (xstart, ystart)
            item.goto(startpos)
            xstart -= 20
    def go_forward(self):
        for i in range(len(self.snake)-1, 0, -1):
            xpos = self.snake[i-1].xcor()
            ypos = self.snake[i-1].ycor()
            self.snake[i].goto(xpos,ypos)
    
        self.snake[0].forward(20)

    def left(self):
        self.snake[0].left(90)
    def right(self):
        self.snake[0].right(90)
s.update()  
SNAKE = the_snake()
SNAKE.add_cube()
SNAKE.add_cube()
SNAKE.add_cube()
SNAKE.update_pos()
#functions 
legal_cords_fruitx = []
legal_cords_fruity = []

for i in range(-300, 301, 10):
    if i % 20 == 10:
        legal_cords_fruitx.append(i)

for i in range(-300, 301, 10):
    if i % 20 == 10:
        legal_cords_fruity.append(i)
def generate_fruit(): #make random cords for fruit and save cordinate
    #legal cords by tenth
    global legal_cords_fruitx
    global legal_cords_fruity
    randomX = random.choice(legal_cords_fruitx)
    randomY = random.choice(legal_cords_fruity)
    fruit = Turtle('square')
    fruit.color('red')
    fruit.penup()
    fruit.goto(randomX, randomY)
    return fruit
fruit = generate_fruit()
head = SNAKE.snake[0]
turtle_length = 3
def detect_collision_fruit():
    global fruit
    global turtle_length
    global head
    if head.distance(fruit) < 15:
        randomX = random.choice(legal_cords_fruitx)
        randomY = random.choice(legal_cords_fruity)
        fruit.goto(randomX, randomY)
        turtle_length += 1
        return True
    else:
        return False
def detect_collision_body():
    global head
    for i in range(1,len(SNAKE.snake)-1):
        if head.distance(SNAKE.snake[i]) < 15:
            print('collision body')
            return True
def detect_wall_collision():
    headx = head.xcor()
    heady = head.ycor()
    if headx >= 300 or headx <= -300 or heady >= 300 or heady <= -300:
        return True
    
def game_over_screen():
    text = Turtle()
    print('gameover')
    text.pencolor('red')
    text.write(f'GAME OVER! \n Score: {turtle_length}', align = 'center', font = ('arial', 50, 'bold'))
#start game with inf loop
game_on = True
s.onkeypress(key = 'a', fun = lambda: head.left(90))
s.onkeypress(key = 'd', fun = lambda: head.right(90))
#generate_fruit()
while game_on:
    #game set up
    s.update()
    time.sleep(0.1)
    SNAKE.go_forward()
    dcf = detect_collision_fruit()
    dcb = detect_collision_body()
    dwc = detect_wall_collision()
    if dcf:
        #head eat fruit
        SNAKE.add_cube()
        SNAKE.change_pos()
    if dcb:
        break
    if dwc:
        break
game_over_screen()
s.exitonclick()