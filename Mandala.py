import turtle
import math

# Configurar la pantalla y la tortuga
screen = turtle.Screen()
screen.bgcolor("white")
mandala = turtle.Turtle()
mandala.speed(0)  # Velocidad máxima
mandala.hideturtle()

# Función para dibujar un círculo con un color específico
def draw_circle(radius, color):
    mandala.penup()
    mandala.goto(0, -radius)
    mandala.pendown()
    mandala.color(color)
    mandala.begin_fill()
    mandala.circle(radius)
    mandala.end_fill()

# Función para dibujar el mandala
def draw_mandala(radius, num_circles):
    angle = 360 / num_circles
    colors = ["red", "orange", "yellow", "green", "blue", "purple"]
    
    for i in range(num_circles):
        mandala.setheading(i * angle)
        draw_circle(radius, colors[i % len(colors)])
        radius -= 10  # Reducir el radio para el siguiente círculo

# Dibujar el mandala
draw_mandala(200, 12)

# Mantener la ventana abierta hasta que el usuario la cierre
turtle.done()
