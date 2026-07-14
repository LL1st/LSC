from Datos import letras, nombres, tipos, codigo, ejemplos
import pandas as pd


datos = []

#zip == agrupar elementos en na posicion de cada lista
#enumerate == enumerar elementos de una lista ID
for i, (letras, nombres, tipos, codigo, ejemplos) in enumerate(zip(letras, nombres,
    tipos, codigo, ejemplos),
start=1
):
    datos.append({
        "ID": i,
        "Letra": letras,
        "Nombre": nombres,
        "Mayusculas": letras.upper(),
        "Minusculas": letras.lower(),
        "posicion": i,
        "Tipo": tipos,
        "Codigo": codigo,
        "Ejemplo": ejemplos
    })

abecedario = pd.DataFrame(datos)
print(abecedario)



# Guardar el dataset en formato CSV
abecedario.to_csv("Dataset_LSC", index=False, encoding="utf-8-sig")
