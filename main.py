from turtle import Turtle,Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time
screen = Screen()
screen.setup(500,500)
screen.title("Snake game")
screen.bgcolor("black")
screen.tracer(0)
snake =Snake()
food = Food()
score =Scoreboard()
screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")


game = True
while game:
    screen.update()
    time.sleep(0.1)
    snake.move()
    #Detect collision with food
    if snake.tutt[0].distance(food) < 15:
        food.new_loc()
        snake.new_snake()
        score.SCORE +=1
        score.new_score()
    #Detect collision with wall
    if snake.tutt[0].xcor() > 230 or snake.tutt[0].xcor() < -230 or snake.tutt[0].ycor() > 230 or snake.tutt[0].ycor() <-230:
        snake.game_over()
        game = False
    #Detect collision with tail
    for i in snake.tutt[1:]:

      if snake.tutt[0].distance(i) < 15:
          snake.game_over()
          game = False



screen.exitonclick()