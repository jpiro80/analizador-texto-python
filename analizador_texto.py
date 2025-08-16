import re
from collections import Counter
import argparse
import sys


def analizar_archivo(ruta):
    """Analiza un archivo de texto, cuenta las palabras y retorna un Counter."""
    try:
        with open(ruta, 'r', encoding='utf-8') as archivo:
            texto = archivo.read()

        palabras = re.findall(r'\w+', texto.lower())
        return Counter(palabras)
    except FileNotFoundError:
        print(f"Error: El archivo '{ruta}' no fue encontrado.")
        sys.exit(1)
    except Exception as e:
        print(f"Ocurrió un error al leer el archivo: {e}")
        sys.exit(1)


def contar_lineas(ruta):
    """Retorna el número de líneas en un archivo."""
    try:
        with open(ruta, 'r', encoding='utf-8') as archivo:
            return len(archivo.readlines())
    except FileNotFoundError:
        print(f"Error: El archivo '{ruta}' no fue encontrado.")
        sys.exit(1)
    except Exception as e:
        print(f"Ocurrió un error al leer el archivo: {e}")
        sys.exit(1)


def palabra_mas_larga(ruta):
    """Retorna la palabra más larga en un archivo."""
    try:
        with open(ruta, 'r', encoding='utf-8') as archivo:
            palabras = re.findall(r'\w+', archivo.read().lower())
            return max(palabras, key=len)
    except FileNotFoundError:
        print(f"Error: El archivo '{ruta}' no fue encontrado.")
        sys.exit(1)
    except Exception as e:
        print(f"Ocurrió un error al leer el archivo: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Analizador de texto.")
    parser.add_argument("archivo", help="Ruta del archivo de texto a analizar.")
    parser.add_argument("--limite",
                        type=int,
                        default=5,
                        help="Número de palabras más comunes a mostrar.")
    parser.add_argument("--lineas",
                        action="store_true",
                        help="Contar el número de líneas.")
    parser.add_argument("--mas-larga",
                        action="store_true",
                        help="Encontrar la palabra más larga.")

    args = parser.parse_args()

    if args.lineas:
        print(f"Número de líneas: {contar_lineas(args.archivo)}")

    elif args.mas_larga:
        print(f"Palabra más larga: {palabra_mas_larga(args.archivo)}")

    else:
        resultado = analizar_archivo(args.archivo)
        print("Palabras más comunes:", resultado.most_common(args.limite))


if __name__ == "__main__":
    main()