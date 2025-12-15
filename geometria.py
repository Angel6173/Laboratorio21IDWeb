import math

class Figura:
    def area(self):
        raise NotImplementedError("El método 'area' debe ser implementado.")

    def perimetro(self):
        raise NotImplementedError("El método 'perimetro' debe ser implementado.")
    
    def __str__(self):
        try:
            return f"Figura: {self.__class__.__name__}, Área: {self.area():.2f}, Perímetro: {self.perimetro():.2f}"
        except NotImplementedError:
             return f"Figura: {self.__class__.__name__} (Métodos 'area' o 'perimetro' pendientes de implementar)"
class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

class Triangulo(Figura):
    def __init__(self, base, altura, lado1, lado2):
        self.base = base
        self.altura = altura
        self.lado1 = lado1
        self.lado2 = lado2

    def area(self):
        return (self.base * self.altura) / 2

    def perimetro(self):
        return self.base + self.lado1 + self.lado2

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio


print("--- Ejecución del Ejercicio 6: Figuras Geométricas ---")
rectangulo = Rectangulo(7, 10)
triangulo = Triangulo(base=3, altura=4, lado1=5, lado2=5) 
circulo = Circulo(8)
figuras = [rectangulo, triangulo, circulo]
for f in figuras:
    print(f)
    print("-------------------------------------------------")