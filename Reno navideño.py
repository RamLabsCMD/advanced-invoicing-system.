import turtle

def dibujar_circulo(tortuga, radio, color):
    tortuga.begin_fill()
    tortuga.fillcolor(color)
    tortuga.circle(radio)
    tortuga.end_fill()

def dibujar_rectangulo(tortuga, ancho, alto, color):
    tortuga.begin_fill()
    tortuga.fillcolor(color)
    for _ in range(2):
        tortuga.forward(ancho)
        tortuga.left(90)
        tortuga.forward(alto)
        tortuga.left(90)
    tortuga.end_fill()

def dibujar_cuerno(tortuga, x, y, direccion):
    tortuga.penup()
    tortuga.goto(x, y)
    tortuga.pendown()
    tortuga.setheading(direccion)
    tortuga.color("saddlebrown")
    tortuga.pensize(5)
    tortuga.forward(50)
    tortuga.backward(25)
    tortuga.left(45)
    tortuga.forward(25)
    tortuga.backward(25)
    tortuga.right(90)
    tortuga.forward(25)

def dibujar_reno(tortuga):
    # Cuerpo
    tortuga.penup()
    tortuga.goto(0, -50)
    tortuga.pendown()
    tortuga.color("saddlebrown")
    dibujar_circulo(tortuga, 100, "saddlebrown")
    
    # Cabeza
    tortuga.penup()
    tortuga.goto(0, 50)
    tortuga.pendown()
    dibujar_circulo(tortuga, 75, "saddlebrown")
    
    # Ojos
    tortuga.penup()
    tortuga.goto(-30, 100)
    tortuga.pendown()
    dibujar_circulo(tortuga, 15, "white")
    
    tortuga.penup()
    tortuga.goto(-30, 105)
    tortuga.pendown()
    dibujar_circulo(tortuga, 7, "black")
    
    tortuga.penup()
    tortuga.goto(30, 100)
    tortuga.pendown()
    dibujar_circulo(tortuga, 15, "white")
    
    tortuga.penup()
    tortuga.goto(30, 105)
    tortuga.pendown()
    dibujar_circulo(tortuga, 7, "black")

    # Nariz
    tortuga.penup()
    tortuga.goto(0, 70)
    tortuga.pendown()
    dibujar_circulo(tortuga, 15, "red")
    
    # Cuernos
    dibujar_cuerno(tortuga, -70, 120, 70)
    dibujar_cuerno(tortuga, 20, 120, 110)

    # Tronco
    tortuga.penup()
    tortuga.goto(-15, -150)
    tortuga.pendown()
    dibujar_rectangulo(tortuga, 30, 40, "saddlebrown")

def main():
    pantalla = turtle.Screen()
    pantalla.bgcolor("lightblue")

    tortuga = turtle.Turtle()
    tortuga.speed(2)

    dibujar_reno(tortuga)

    turtle.done()

if __name__ == "__main__":
    main()
