
# notebook/arrays_queries.py

from connect import db

libros = db.libros

# 1. $all: buscar libros que contengan todas las categorías indicadas
print("\n--- OPERADOR ALL ---")

for doc in libros.find({
    'categorias': {'$all': ['novela', 'realismo mágico']}
}):
    print(doc['titulo'], doc['categorias'])


# 2. $size: buscar libros que tengan exactamente 2 categorías
print("\n--- OPERADOR SIZE ---")

for doc in libros.find({
    'categorias': {'$size': 2}
}):
    print(doc['titulo'], doc['categorias'])


# 3. $elemMatch: buscar reseñas que cumplan varias condiciones
print("\n--- OPERADOR ELEMMATCH ---")

# Insertamos un documento de ejemplo con reseñas
libros.insert_one({
    'titulo': 'Libro de prueba',
    'autor': 'Autor de prueba',
    'anio': 2020,
    'reseñas': [
        {'usuario': 'juan', 'puntos': 5},
        {'usuario': 'pedro', 'puntos': 3}
    ]
})

for doc in libros.find({
    'reseñas': {
        '$elemMatch': {
            'usuario': 'juan',
            'puntos': {'$gte': 4}
        }
    }
}):
    print(doc['titulo'], doc['reseñas'])


# 4. Documentos embebidos: buscar por nombre de editorial
print("\n--- DOCUMENTOS EMBEBIDOS ---")

for doc in libros.find({
    'editorial.nombre': 'Santillana'
}):
    print(doc['titulo'], doc['editorial'])


# 5. $regex: buscar títulos que comiencen con "La"
print("\n--- EXPRESIONES REGULARES ---")

for doc in libros.find({
    'titulo': {'$regex': '^La', '$options': 'i'}
}):
    print(doc['titulo'])
