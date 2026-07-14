from Abecedario import crear_abecedario
from Generar_multiplicidad import crear_multiplicidad

abecedario = crear_abecedario()
multiplicidad = crear_multiplicidad()

print("valores vacios por columna en Abecedario")
print(abecedario.isnull().sum())
print("valores vacios por columna en Generar_multiplicidad")
print(multiplicidad.isnull().sum())
print("Numero de registros multiplicados: ",len(multiplicidad))
print("Numero de clases en Abecedario: ", abecedario["Letra"].nunique())
print("Veces de letras repetidas (50): ", multiplicidad["Letra"].value_counts())
print("duplicados: ", multiplicidad["ID"].duplicated().sum())