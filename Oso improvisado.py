import turtle

def dibujar_circulo(tortuga, radio, color):
    tortuga.begin_fill()
    tortuga.fillcolor(color)
    tortuga.circle(radio)
    tortuga.end_fill()

def dibujar_oreja(tortuga, x, y):
    tortuga.penup()
    tortuga.goto(x, y)
    tortuga.pendown()
    dibujar_circulo(tortuga, 40, "saddlebrown")
    tortuga.penup()
    tortuga.goto(x + 10, y + 10)
    tortuga.pendown()
    dibujar_circulo(tortuga, 20, "wheat")

def dibujar_osito(tortuga):
    # Cuerpo
    tortuga.penup()
    tortuga.goto(0, -100)
    tortuga.pendown()
    dibujar_circulo(tortuga, 100, "saddlebrown")
    
    # Cabeza
    tortuga.penup()
    tortuga.goto(0, 50)
    tortuga.pendown()
    dibujar_circulo(tortuga, 80, "saddlebrown")
    
    # Ojos
    tortuga.penup()
    tortuga.goto(-30, 120)
    tortuga.pendown()
    dibujar_circulo(tortuga, 15, "white")
    
    tortuga.penup()
    tortuga.goto(-30, 125)
    tortuga.pendown()
    dibujar_circulo(tortuga, 7, "black")
    
    tortuga.penup()
    tortuga.goto(30, 120)
    tortuga.pendown()
    dibujar_circulo(tortuga, 15, "white")
    
    tortuga.penup()
    tortuga.goto(30, 125)
    tortuga.pendown()
    dibujar_circulo(tortuga, 7, "black")
    
    # Nariz
    tortuga.penup()
    tortuga.goto(0, 100)
    tortuga.pendown()
    dibujar_circulo(tortuga, 10, "black")
    
    # Boca
    tortuga.penup()
    tortuga.goto(-10, 90)
    tortuga.pendown()
    tortuga.right(90)
    tortuga.circle(10, 180)
    
    # Orejas
    dibujar_oreja(tortuga, -70, 150)
    dibujar_oreja(tortuga, 30, 150)

def main():
    pantalla = turtle.Screen()
    pantalla.bgcolor("lightblue")

    tortuga = turtle.Turtle()
    tortuga.speed(2)
    
    dibujar_osito(tortuga)
    
    turtle.done()

if __name__ == "__main__":
    main()
