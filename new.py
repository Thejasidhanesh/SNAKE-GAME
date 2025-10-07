import turtle
import random
import time
import winsound
#screen setup
wn = turtle.Screen()
wn.title("Snake game")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)
#snake
head = turtle.Turtle()
head.shape("square")
head.color("green")
head.penup()
head.goto(0,0)
head.direction ="stop"
#snake body segment
segments = []
#food
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)
#score
score = 0
pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.goto(0,260)
def update_score():
    pen.clear()
    pen.write(f"score:{score}", align="center", font=("Arial", 24, "bold"))
update_score()
#movement functions
def go_up():
    head.direction = "up"
def go_down():
    head.direction = "down"
def go_left():
    head.direction = "left"
def go_right():
    head.direction = "right"
#move snake forward
def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)
wn.listen()
wn.onkey(go_up, "Up")
wn.onkey(go_down, "Down")
wn.onkey(go_left, "Left")
wn.onkey(go_right, "Right")
game_over = False
while not game_over:
    wn.update()
    move()
    for i in range(len(segments)-1,0,-1):
        x = segments[i-1].xcor()
        y = segments[i-1].ycor()
        segments[i].goto(x,y)
    if len(segments) > 0:
        segments[0].goto(head.xcor(),head.ycor())
    if head.distance(food) < 20:
        x = random.randint(-280,280)
        y = random.randint(-280,280)
        food.goto(x,y)
        #add new segment
        new_segment = turtle.Turtle()
        new_segment.shape("square")
        new_segment.color("green")
        new_segment.penup()
        new_segment.shapesize(stretch_wid=1.2, stretch_len=1)
        segments.append(new_segment)
        #update score
        score += 10
        pen.clear()
        pen.write("score: {}".format(score), align="center", font=("Arial", 24, "bold"))
    if head.xcor() > 290 or head.xcor() < - 290 or head.ycor() > 290 or head.ycor() < - 290:
        game_over = True
    for segment in segments:
        if segment.distance(food) < 20:
            game_over = True
    time.sleep(0.1)
#game over
pen.goto(0,0)
pen.write(f"Game Over! final score:{score}",align="center", font=("Arial", 24, "bold"))
try:
    winsound.Beep(600,500)
except:
    pass
wn.update()
time.sleep(3)
wn.bye()


