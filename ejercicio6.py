from geometria import Rectangulo, Triangulo, Circulo


def main():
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

    print("\n--- RESULTADOS ---")
    for f in figuras:
        print(type(f).__name__)
        print("Área:", f.area())
        print("Perímetro:", f.perimetro())
        print("-----")


if __name__ == "__main__":
    main()
