import turtle

# Configurar pantalla
screen = turtle.Screen()
screen.setup(width=600, height=400)
screen.bgcolor("lightblue")
screen.title("Tarjeta de Cumpleaños")

# Inicializar Turtle
pen = turtle.Turtle()
pen.speed(2)

# Dibujar marco de la tarjeta
pen.penup()
pen.goto(-250, 150)
pen.pendown()
pen.pensize(5)
pen.color("purple")
for _ in range(2):
    pen.forward(500)
    pen.right(90)
    pen.forward(300)
    pen.right(90)

# Dibujar globos
pen.penup()
pen.goto(-200, -100)
pen.color("red")
pen.pendown()
pen.begin_fill()
pen.circle(50)
pen.end_fill()

pen.penup()
pen.goto(0, -100)
pen.color("yellow")
pen.pendown()
pen.begin_fill()
pen.circle(50)
pen.end_fill()

pen.penup()
pen.goto(200, -100)
pen.color("green")
pen.pendown()
pen.begin_fill()
pen.circle(50)
pen.end_fill()

# Dibujar cuerda de los globos
pen.color("black")
pen.pensize(2)
for x in [-200, 0, 200]:
    pen.penup()
    pen.goto(x, -100)
    pen.pendown()
    pen.goto(x, -200)

# Escribir mensaje de cumpleaños
pen.penup()
pen.goto(0, 50)
pen.color("darkblue")
pen.pendown()
pen.write("Feliz Cumpleaños Sara", align="center", font=("Arial", 24, "bold"))

pen.hideturtle()
screen.mainloop()
