import turtle
board = turtle.Screen()
mainObj = turtle.Turtle()

# Screen setup
turtle.title("Rectangle (▭)")
board.bgcolor("orange")
board.setup(600, 600)

# Setting position for pen
mainObj.hideturtle()
mainObj.penup()
mainObj.goto(-100,50)
mainObj.pendown()

# Drawing Rectangle
mainObj.color("cyan")
mainObj.fillcolor("cyan")
mainObj.begin_fill()
for i in range(2):
    mainObj.forward(200)
    mainObj.right(90)
    mainObj.forward(100)
    mainObj.right(90)
mainObj.end_fill()

turtle.done()