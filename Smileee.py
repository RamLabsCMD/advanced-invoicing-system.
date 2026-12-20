import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("white")

# Create turtle object
pen = turtle.Turtle()
pen.speed(3)
pen.pensize(5)

# Draw the face
pen.penup()
pen.goto(0, -100)
pen.pendown()
pen.color("yellow")
pen.begin_fill()
pen.circle(100)
pen.end_fill()

# Draw the left eye
pen.penup()
pen.goto(-35, 35)
pen.pendown()
pen.color("black")
pen.begin_fill()
pen.circle(10)
pen.end_fill()

# Draw the right eye
pen.penup()
pen.goto(35, 35)
pen.pendown()
pen.begin_fill()
pen.circle(10)
pen.end_fill()

# Draw the smile
pen.penup()
pen.goto(-40, 0)
pen.pendown()
pen.setheading(-60)
pen.circle(50, 120)  # Draw a semi-circle for the smile

# Finish up
pen.hideturtle()
turtle.done()
