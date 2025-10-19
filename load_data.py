# load_data.py
#%%$
# 1. Importamos la librería pandas
import pandas as pd
import os # 'os' nos ayuda a manejar rutas de archivos

# Definimos la ruta de la carpeta de datos
DATA_PATH = 'data'
MOVIE_FILE = 'movie.csv'

print("--- Carga de Datos para MovieMatch ---")

# Construimos la ruta completa al archivo
movie_file_path = os.path.join(DATA_PATH, MOVIE_FILE)

# 2. Cargar el dataset de películas
try:
    # Usamos la ruta construida
    df_movies = pd.read_csv(movie_file_path) 
    print(f"\nDataFrame de Películas cargado desde: {movie_file_path}")
    print(f"Total de Filas (Películas): {len(df_movies)}")
    
except FileNotFoundError:
    print(f"Error: El archivo '{movie_file_path}' no se encuentra. Asegúrate de que los CSVs están en la carpeta 'data/'.")
    exit()

# 3. Mostrar información básica
print("\n--- Vista Preliminar (df_movies.head()) ---")
# .head() muestra las primeras 5 filas (registros)
print(df_movies.head())

print("\n--- Información de Columnas y Tipos de Datos (df_movies.info()) ---")
# .info() es crucial para ver si hay valores nulos y qué tipo de datos tiene cada columna (int, object=string)
df_movies.info()

print("\n--- Columnas Clave seleccionadas ---")
# Podemos seleccionar y ver solo las columnas que nos interesan
print(df_movies[['movieId', 'title', 'genres']].head())