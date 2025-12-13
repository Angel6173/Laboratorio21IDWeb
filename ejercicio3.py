import math

class Figura:
    def area(self):
        pass

    def perimetro(self):
        pass


class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)


class Triangulo(Figura):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))

    def perimetro(self):
        return self.a + self.b + self.c


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio


figuras = []

figuras.append(Rectangulo(
    float(input("Base del rectángulo: ")),
    float(input("Altura del rectángulo: "))
))

figuras.append(Triangulo(
    float(input("Lado 1 del triángulo: ")),
    float(input("Lado 2 del triángulo: ")),
    float(input("Lado 3 del triángulo: "))
))

figuras.append(Circulo(
    float(input("Radio del círculo: "))
))

for f in figuras:
    print(type(f).__name__)
    print("Área:", f.area())
    print("Perímetro:", f.perimetro())
    print("-----")
