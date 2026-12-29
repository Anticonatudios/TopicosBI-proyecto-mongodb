
# notebook/sorting_queries.py

from connect import db

libros = db.libros

# 1. Ordenar por año de publicación de forma descendente
# Mostrar solamente 5 libros, saltando los 2 primeros

print("\n--- ORDENAMIENTO Y LIMITES ---")

for doc in libros.find().sort('anio', -1).skip(2).limit(5):
    print(doc['titulo'], doc['anio'])


# 2. Contar libros publicados desde el año 1900

print("\n--- CONTAR DOCUMENTOS ---")

count = libros.count_documents({
    'anio': {'$gte': 1900}
})

print('Cantidad de libros:', count)
