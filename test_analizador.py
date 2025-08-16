import analizador_texto
import os

def test_contar_lineas():
    # Crear un archivo de prueba con 3 líneas
    with open("test_file.txt", "w", encoding='utf-8') as f:
        f.write("Línea 1\nLínea 2\nLínea 3")
    assert analizador_texto.contar_lineas("test_file.txt") == 3
    os.remove("test_file.txt")

def test_palabra_mas_larga():
    # Crear un archivo de prueba
    with open("test_file.txt", "w", encoding='utf-8') as f:
        f.write("Python testing")
    assert analizador_texto.palabra_mas_larga("test_file.txt") == "testing"
    os.remove("test_file.txt")