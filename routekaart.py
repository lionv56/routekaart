import turtle

def routekaart():
    # Scherm instellen
    scherm = turtle.Screen()
    scherm.title("Routekaart")
    scherm.setup(width=800, height=600)  # Pas de grootte aan indien nodig
    scherm.bgpic("kaart.jpg")  # Vervang dit met de naam van jouw afbeelding

    # Controleer of de afbeelding geladen kan worden
    try:
        scherm.bgpic("kaart.jpg")
    except turtle.TurtleGraphicsError:
        print("Afbeelding niet gevonden. Zorg ervoor dat 'jouw_afbeelding.gif' in dezelfde map staat als dit script.")
        return

    # Turtle instellen
    pen = turtle.Turtle()
    pen.penup()
    pen.speed(1)

    # Vraag de gebruiker om coördinaten
    print("Voer de coördinaten in voor punt A en punt B.")
    x1 = int(input("Voer de x-coördinaat in voor punt A: "))
    y1 = int(input("Voer de y-coördinaat in voor punt A: "))
    x2 = int(input("Voer de x-coördinaat in voor punt B: "))
    y2 = int(input("Voer de y-coördinaat in voor punt B: "))

    # Teken punt A
    pen.goto(x1, y1)
    pen.dot(10, "red")  # Punt A in rood
    pen.write("A", align="right", font=("Arial", 12, "normal"))

    # Teken punt B
    pen.goto(x2, y2)
    pen.dot(10, "blue")  # Punt B in blauw
    pen.write("B", align="right", font=("Arial", 12, "normal"))

    # Teken de lijn van A naar B
    pen.goto(x1, y1)
    pen.pendown()
    pen.pencolor("green")
    pen.pensize(3)
    pen.goto(x2, y2)
    pen.penup()

    # Houd het scherm open
    print("Druk op een toets om het programma te sluiten.")
    scherm.mainloop()

# Start het programma
routekaart()