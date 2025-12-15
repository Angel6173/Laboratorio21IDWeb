def copiar_archivo_texto(origen, destino):
    print(f"\nIniciando copia de texto: '{origen}' a '{destino}'")
    try:
        with open(origen, "r") as f_origen:
            contenido = f_origen.read() 
            
        with open(destino, "w") as f_destino:
            f_destino.write(contenido) 
            
        print("Copia de texto exitosa.")  
    except FileNotFoundError:
        print(f"Error: El archivo de origen '{origen}' no fue encontrado.")
    except Exception as e:
        print(f"Ocurrió un error inesperado durante la copia de texto: {e}")

def copiar_archivo_binario(origen, destino):
    print(f"\nIniciando copia binaria: '{origen}' a '{destino}'")
    try:
        with open(origen, "rb") as f_origen:
            data = f_origen.read() 
        with open(destino, "wb") as f_destino:
            f_destino.write(data)
        print("Copia binaria exitosa.")

    except FileNotFoundError:
        print(f"Error: El archivo de origen '{origen}' no fue encontrado.")
    except Exception as e:
        print(f"Ocurrio un error inesperado durante la copia binaria: {e}")

print("preparando archivos")
try:
    with open("origen_texto.txt", "w") as f:
        f.write("Esta es la linea 1 \n")
        f.write("Esta es la linea 2.")
    print("Archivo 'origen_texto.txt' creado.")
except Exception as e:
    print(f"Error al crear archivo de origen: {e}")

copiar_archivo_texto("origen_texto.txt", "destino_texto.txt")

try:
    with open("destino_texto.txt", "r") as f:
        print("\nContenido de 'destino_texto.txt':")
        print(f.read())
except:
    print("No se pudo leer el archivo de destino de texto.")

copiar_archivo_binario("origen_texto.txt", "destino_binario.bin")