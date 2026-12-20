import turtle

def draw_heart():
    # Configurar la ventana
    window = turtle.Screen()
    window.bgcolor("dark grey")
    
    # Crear el objeto turtle
    pen = turtle.Turtle()
    pen.speed(2)  # Velocidad del dibujo
    
    # Dibujar el corazón
    pen.color("dark green")
    pen.begin_fill()
    pen.left(140)
    pen.forward(180)
    
    # Dibujar la curva izquierda del corazón
    pen.circle(-90, 200)
    
    # Dibujar la curva derecha del corazón
    pen.left(120)
    pen.circle(-90, 200)
    
    pen.forward(180)
    pen.end_fill()
    
    # Escribir el texto
    pen.penup()
    pen.goto(0, -200)  # Mover a la posición para el texto
    pen.pendown()
    pen.color("black")
    pen.write("Metal", align="center", font=("Arial", 32, "bold"))

    
    # Ocultar el turtle y finalizar
    pen.hideturtle()
    turtle.done()

# Llamar a la función para dibujar el corazón y el texto
draw_heart()
