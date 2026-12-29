
# notebook/deletes.py

from connect import db

libros = db.libros

# 1. delete_one: eliminar un libro específico
res = libros.delete_one({'titulo': 'Algún título'})

print("delete_one:")
print("Documentos eliminados:", res.deleted_count)


# 2. delete_many: eliminar libros donde el stock sea igual o menor a 0
res2 = libros.delete_many({'stock': {'$lte': 0}})

print("\ndelete_many:")
print("Documentos eliminados:", res2.deleted_count)


# 3. Vaciar toda la colección
res3 = libros.delete_many({})

print("\nVaciar colección:")
print("Total eliminados:", res3.deleted_count)
