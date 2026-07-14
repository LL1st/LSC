import pandas as pd
from Datos import letras, nombres


def crear_abecedario():
    datos = []
    id = 1
    for i in range(len(letras)):

        datos.append({

            "ID": i+1,
            "Letra": letras[i],
            "Nombre": nombres[i],
            "Mayuscula": letras[i],
            "Minuscula": letras[i].lower(),
            "Posicion": i+1

    })

    abecedario = pd.DataFrame(datos)
    print(abecedario)
    return abecedario

print (crear_abecedario())
