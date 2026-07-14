import pandas as pd
from Datos import letras, nombres 


def crear_multiplicidad():
    datos = []
    id = 1

    for i in letras:
        for j in range(50):
            datos.append({
                "ID": id,
                "Letra": i,
                "Nombre": nombres[letras.index(i)],
                "Mayusculas": i.upper(),
                "Minusculas": i.lower(),
                "Posicion": letras.index(i) + 1
            })
            id += 1
    multiplicidad = pd.DataFrame(datos)
    print(multiplicidad)
    return multiplicidad

print(crear_multiplicidad())





