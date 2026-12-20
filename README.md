# Proyecto_final_programacion

INTEGRANTES DEL GRUPO:
Alejandra Peláez Fernández
Carla Font Arqués

DATASET SELECCIONADO:
https://www.kaggle.com/datasets/ektarr/arc-raiders-database?select=items.csv

Hemos elegido un dataset sobre los objetos del videojuego ARC Raiders que contiene 500 filas y 35 columnas.

Descripción del proyecto:

En este proyecto analizamos el valor, el peso, la rareza y la cantidad acumulable de los objetos. Tratamos los valores faltantes, calculamos la media, la mediana y la desviación típica, analizamos las correlaciones y realizamos diferentes gráficos.
Para ello utilizamos las librerías NumPy, Pandas y Matplotlib.

Tratamiento de los datos:

Hemos sustituido los valores faltantes de las columnas de texto por el valor más frecuente. Las tres columnas numéricas analizadas no tenían valores faltantes.
También hemos creado una columna llamada valorTotal multiplicando el valor de cada objeto por su cantidad acumulable.

Conclusiones:

La mayoría de los objetos tienen un peso y un valor bajos. Hemos observado que los objetos más pesados tienden a tener un valor mayor y que existen algunos objetos con valores y pesos muy superiores al resto.

Ejecución del programa:

Para instalar las librerías necesarias:
py -m pip install numpy pandas matplotlib

Para ejecutar el programa:
py main.py