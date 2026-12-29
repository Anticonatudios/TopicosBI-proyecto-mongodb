
# notebook/advanced_queries.py

from connect import db

libros = db.libros

# 1. $and: buscar libros de Cervantes publicados hasta 1615
print("\n--- OPERADOR AND ---")

for doc in libros.find({
    'autor': 'Cervantes',
    'anio': {'$lte': 1615}
}):
    print(doc['titulo'], doc['anio'])


# 2. $or: buscar libros de Cervantes o publicados desde 1900
print("\n--- OPERADOR OR ---")

for doc in libros.find({
    '$or': [
        {'autor': 'Cervantes'},
        {'anio': {'$gte': 1900}}
    ]
}):
    print(doc['titulo'], doc['anio'])


# 3. $not: buscar libros que no sean del año 2000 o posteriores
print("\n--- OPERADOR NOT ---")

for doc in libros.find({
    'anio': {'$not': {'$gte': 2000}}
}):
    print(doc['titulo'], doc['anio'])


# 4. $nor: excluir libros publicados antes de 1500
# y documentos donde stock sea igual a 0
print("\n--- OPERADOR NOR ---")

for doc in libros.find({
    '$nor': [
        {'anio': {'$lt': 1500}},
        {'stock': 0}
    ]
}):
    print(doc['titulo'], doc['anio'])
