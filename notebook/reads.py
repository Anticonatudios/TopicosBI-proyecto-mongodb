
# notebook/reads.py

from connect import db
from bson.objectid import ObjectId

libros = db.libros

# 1. Encontrar todos los libros
print("\n--- TODOS LOS LIBROS ---")
for doc in libros.find():
    print(doc)

# 2. Filtrar por autor
print("\n--- LIBROS DE GABRIEL GARCÍA MÁRQUEZ ---")
for doc in libros.find({'autor': 'Gabriel García Márquez'}):
    print(doc['titulo'], doc['anio'])

# 3. Operadores de comparación
# Buscar libros publicados desde el año 1950
print("\n--- LIBROS DESDE 1950 ---")
for doc in libros.find({'anio': {'$gte': 1950}}):
    print(doc['titulo'], doc['anio'])

# 4. Buscar por ObjectId
print("\n--- BUSCAR POR OBJECTID ---")

# Obtener el ID de un libro existente
libro = libros.find_one()

if libro:
    example_id = libro['_id']

    resultado = libros.find_one({'_id': example_id})

    if resultado:
        print("Libro encontrado:", resultado['titulo'])
