import turtle
board = turtle.Screen()
mainObj = turtle.Turtle()

# Screen setup
board.bgcolor("Lime")
board.setup(600,600)
turtle.title("Equilateral Triangle (▲)")

# Setting position for pen
mainObj.hideturtle()
mainObj.penup()
mainObj.goto(-60,-40)
mainObj.pendown()

# Drawing Equilateral Triangle
mainObj.color("slateblue")
mainObj.fillcolor("indigo")
mainObj.begin_fill()
for i in range(3):
    mainObj.forward(150)
    mainObj.left(120)
mainObj.end_fill()

turtle.done()