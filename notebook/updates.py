
# notebook/updates.py

from connect import db
from pymongo import UpdateOne

libros = db.libros

# 1. update_one: aumentar el stock de un libro en 1
res = libros.update_one(
    {'titulo': 'Don Quijote'},
    {'$inc': {'stock': 1}}
)

print("update_one:")
print("Documentos encontrados:", res.matched_count)
print("Documentos modificados:", res.modified_count)


# 2. update_many: agregar el campo disponible a todos los libros
res2 = libros.update_many(
    {},
    {'$set': {'disponible': True}}
)

print("\nupdate_many:")
print("Documentos encontrados:", res2.matched_count)
print("Documentos modificados:", res2.modified_count)


# 3. replace_one: reemplazar completamente un documento
nuevo = {
    'titulo': 'Don Quijote - edición nueva',
    'autor': 'Cervantes',
    'anio': 1605
}

res3 = libros.replace_one(
    {'titulo': 'Don Quijote'},
    nuevo
)

print("\nreplace_one:")
print("Documentos encontrados:", res3.matched_count)
print("Documentos modificados:", res3.modified_count)


# 4. bulk_write: realizar varias actualizaciones
operations = [
    UpdateOne(
        {'titulo': '1984'},
        {'$set': {'stock': 5}}
    )
]

res4 = libros.bulk_write(operations)

print("\nbulk_write:")
print("Documentos modificados:", res4.modified_count)
