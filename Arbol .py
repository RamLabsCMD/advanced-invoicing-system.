import turtle

def dibujar_triangulo(tortuga, base, altura, color):
    tortuga.begin_fill()
    tortuga.fillcolor(color)
    for _ in range(3):
        tortuga.forward(base)
        tortuga.left(120)
    tortuga.end_fill()

def dibujar_tronco(tortuga, ancho, alto, color):
    tortuga.begin_fill()
    tortuga.fillcolor(color)
    tortuga.forward(ancho)
    tortuga.left(90)
    tortuga.forward(alto)
    tortuga.left(90)
    tortuga.forward(ancho)
    tortuga.left(90)
    tortuga.forward(alto)
    tortuga.left(90)
    tortuga.end_fill()

def dibujar_arbol(tortuga):
    tortuga.penup()
    tortuga.goto(-50, -150)
    tortuga.pendown()
    
    colores = ["darkgreen", "green", "lightgreen"]
    base_tamano = 100
    altura_tamano = 80

    for i in range(3):
        tortuga.penup()
        tortuga.goto(-base_tamano // 2, -150 + i * altura_tamano)
        tortuga.pendown()
        dibujar_triangulo(tortuga, base_tamano, altura_tamano, colores[i])
        base_tamano -= 20
        altura_tamano -= 20

    tortuga.penup()
    tortuga.goto(-15, -150)
    tortuga.pendown()
    dibujar_tronco(tortuga, 30, 40, "saddlebrown")

def main():
    pantalla = turtle.Screen()
    pantalla.bgcolor("skyblue")

    tortuga = turtle.Turtle()
    tortuga.speed(2)

    dibujar_arbol(tortuga)

    turtle.done()

if __name__ == "__main__":
    main()
