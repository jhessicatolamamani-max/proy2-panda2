
import pandas as pd

# 1. Leer datos desde el archivo CSV
# df=variable data frame tabla
df = pd.read_csv("estudi.csv")

# 2. Mostrar la tabla completa
print("** Tabla completa***")
print(df)

# 3. Filtrar alumnos con calificación mayor a 8
print("\n📌 Alumnos con calificación mayor a 8:")
print(df[df['Nota'] > 90])
print(df[df['Nota'] < 90])


# 4. Sumar todas las notas
suma_notas = df['Nota'].sum()
print(f"\n📌 Suma total de las notas: {suma_notas}")

# 5. nota maxima y minima
nota_maxima = df['Nota'].max()
nota_minima = df['Nota'].min()
print(f"\n📌 Nota maxima: {nota_maxima}")
print(f"📌 Nota minima: {nota_minima}")