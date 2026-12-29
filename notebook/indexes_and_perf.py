
# notebook/indexes_and_perf.py

from connect import db

libros = db.libros

# 1. Crear un índice simple
print("\n--- INDICE SIMPLE ---")
libros.create_index('titulo')
print("Índice por título creado.")


# 2. Crear un índice compuesto
print("\n--- INDICE COMPUESTO ---")
libros.create_index([
    ('autor', 1),
    ('anio', -1)
])
print("Índice por autor y año creado.")


# 3. Crear un índice multikey para un array
print("\n--- INDICE MULTIKEY ---")
libros.create_index('categorias')
print("Índice por categorías creado.")


# 4. Crear un índice único
print("\n--- INDICE UNICO ---")
libros.create_index('isbn', unique=True, sparse=True)
print("Índice único por ISBN creado.")


# 5. Eliminar un índice
print("\n--- ELIMINAR INDICE ---")
libros.drop_index('titulo_1')
print("Índice por título eliminado.")


# 6. Obtener información de los índices
print("\n--- INFORMACION DE INDICES ---")
print(libros.index_information())
