import turtle

def dibujar_petal(tortuga, radio, color):
    tortuga.begin_fill()
    tortuga.fillcolor(color)
    tortuga.circle(radio, 60)
    tortuga.left(120)
    tortuga.circle(radio, 60)
    tortuga.left(120)
    tortuga.end_fill()

def dibujar_flor(tortuga):
    tortuga.penup()
    tortuga.goto(0, -50)
    tortuga.pendown()
    
    colores = ["red", "darkred", "green"]
    radio_petal = 100

    # Dibuja los pétalos
    for _ in range(6):
        dibujar_petal(tortuga, radio_petal, colores[0])
        tortuga.left(60)

    # Dibuja el centro de la flor
    tortuga.penup()
    tortuga.goto(0, 0)
    tortuga.pendown()
    tortuga.color("gold")
    tortuga.begin_fill()
    tortuga.circle(30)
    tortuga.end_fill()

def main():
    pantalla = turtle.Screen()
    pantalla.bgcolor("white")

    tortuga = turtle.Turtle()
    tortuga.speed(3)

    dibujar_flor(tortuga)

    turtle.done()

if __name__ == "__main__":
    main()
