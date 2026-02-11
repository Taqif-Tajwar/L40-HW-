import turtle
board = turtle.Screen()
mainObj = turtle.Turtle()

# Screen setup
turtle.title("Hexagon (⬣)")
board.bgcolor("Magenta")
board.setup(600,600)

# Setting position for pen
mainObj.hideturtle()
mainObj.penup()
mainObj.goto(-50,50)
mainObj.pendown()

# Drawing Hexagon
mainObj.color("teal")
mainObj.fillcolor("teal")
mainObj.begin_fill()
for i in range(6):
    mainObj.forward(100)
    mainObj.right(60)
mainObj.end_fill()

turtle.done()