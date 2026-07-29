from collections import defaultdict
import random

#Paso 1
corpus = """
    python es un lenguaje de programación
    javascript es un lenguaje de programación muy usado en la web
    python es fácil de aprender para principiantes
    github es una plataforma para alojar código y colaborar en equipo
    un buen programador escribe codigo limpio y fácil de mantener html y css se usan para construir la interfaz de una página web
"""
    
#Paso 2
def tokenizar(texto):
    palabras = texto.lower().split()
    return palabras

tokens = tokenizar(corpus)
print(tokens[:10])

#Paso 3
def construir_bigramas(tokens):
    bigramas = defaultdict(list)
    for i in range(len(tokens)-1):
        palabra_actual = tokens[i]
        palabra_siguiente = tokens[i+1]
        bigramas[palabra_actual].append(palabra_siguiente)
    return bigramas

modelo = construir_bigramas(tokens)
print(modelo["es"])

#Paso 4
def generar_texto(modelo, palabra_inicial, num_palabras=15):
    palabra_actual = palabra_inicial
    resultado = [palabra_actual]

    for _ in range(num_palabras-1):
        posibles_siguientes = modelo.get(palabra_actual)
        if not posibles_siguientes:
            break
        palabra_actual = random.choice(posibles_siguientes)
        resultado.append(palabra_actual)

    return "".join(resultado)

print(generar_texto(modelo, "python"))
print(generar_texto(modelo, "python"))
print(generar_texto(modelo, "es"))