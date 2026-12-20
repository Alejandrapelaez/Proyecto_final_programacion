import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
class ErrorDataset(Exception):
    pass
def imputar(df):
    for columna in df.columns:
        if df[columna].isna().sum() > 0:
            if columna in ["stackSize", "value", "weight"]:
                df[columna] = df[columna].fillna(df[columna].mean())
            else:
                moda = df[columna].value_counts().index[0]
                df[columna] = df[columna].fillna(moda)
    return df
def media(datos):
    suma = 0
    for valor in datos:
        suma = suma + valor
    return suma / len(datos)
def mediana(datos):
    datos = np.sort(datos)
    n = len(datos)
    if n % 2 == 0:
        return (datos[n // 2 - 1] + datos[n // 2]) / 2
    else:
        return datos[n // 2]
def desviacion(datos):
    m = media(datos)
    suma = 0
    for valor in datos:
        suma = suma + (valor - m) ** 2
    return np.sqrt(suma / len(datos))
try:
    df = pd.read_csv("data/items.csv")
    if df.shape[0] < 100 or df.shape[1] < 8:
        raise ErrorDataset("El dataset no cumple los requisitos")
    print("Primeras filas:")
    print(df.head())
    print("Ultimas filas:")
    print(df.tail())
    print("Dimensiones:")
    print(df.shape)
    print("Columnas:")
    print(df.columns)
    print("Tipos de datos:")
    print(df.dtypes)
    print("Valores faltantes:")
    print(df.isna().sum())
    df = imputar(df)
    print("Valores faltantes despues de la imputacion:")
    print(df.isna().sum())
    columnas = ["stackSize", "value", "weight"]
    for columna in columnas:
        print(columna)
        print("Media:", media(df[columna]))
        print("Mediana:", mediana(df[columna]))
        print("Desviacion tipica:", desviacion(df[columna]))
    print("Correlaciones:")
    print(df[columnas].corr())
    print("Los objetos con mayor peso tienden a tener mayor valor.")
    print("La cantidad acumulable tiene una correlacion negativa debil con el valor.")
    print("La cantidad acumulable tiene una correlacion negativa debil con el peso.")
    print("Objetos legendarios:")
    print(df[df["rarity"] == "legendary"][["name", "value", "weight"]])
    print("Objetos con valor superior a la media:")
    print(df[df["value"] > media(df["value"])][["name", "value"]])
    df["valorTotal"] = df["value"] * df["stackSize"]
    print(df[["name", "value", "stackSize", "valorTotal"]].head())
    print("Numero de objetos por rareza:")
    for rareza in ["common", "uncommon", "rare", "epic", "legendary"]:
        objetos = df[df["rarity"] == rareza]
        print(rareza, len(objetos))
    plt.hist(df["value"])
    plt.title("Distribucion del valor de los objetos")
    plt.xlabel("Valor")
    plt.ylabel("Frecuencia")
    plt.show()
    plt.hist(df["weight"])
    plt.title("Distribucion del peso de los objetos")
    plt.xlabel("Peso")
    plt.ylabel("Frecuencia")
    plt.show()
    plt.boxplot(df["value"])
    plt.title("Diagrama de caja del valor")
    plt.ylabel("Valor")
    plt.show()
    plt.boxplot(df["weight"])
    plt.title("Diagrama de caja del peso")
    plt.ylabel("Peso")
    plt.show()
except FileNotFoundError:
    print("No se encuentra el archivo CSV")
except ErrorDataset as error:
    print(error)
except Exception as error:
    print(error)