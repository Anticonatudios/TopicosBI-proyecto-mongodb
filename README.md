# Proyecto MongoDB con Python y MongoDB Atlas

## 1. Descripción del proyecto

Este proyecto consiste en implementar una base de datos utilizando MongoDB y Python, mediante la biblioteca PyMongo. Se desarrollan operaciones de inserción, consulta, actualización y eliminación de documentos, además de consultas avanzadas, agregaciones y visualización de datos.

También se utiliza GitHub para el control de versiones y Jenkins para la automatización de pruebas.

## 2. Tecnologías utilizadas

- Python 3.10
- MongoDB
- MongoDB Atlas
- PyMongo
- Pandas
- Matplotlib
- Jupyter Notebook
- Visual Studio Code
- Git y GitHub
- Jenkins

## 3. Estructura del proyecto

```text
TopicosBI-proyecto-mongodb/
│
├── data/
│   └── sample_data.json
│
├── notebook/
│   ├── connect.py
│   ├── inserts.py
│   ├── reads.py
│   ├── updates.py
│   ├── deletes.py
│   ├── advanced_queries.py
│   ├── arrays_queries.py
│   ├── sorting_queries.py
│   ├── indexes_and_perf.py
│   ├── aggregation_examples.py
│   └── tutorial_mongodb.ipynb
│
├── tests/
│   └── test_dependencies.py
│
├── .env.example
├── .gitignore
├── Jenkinsfile
├── requirements.txt
└── README.md
```

## 4. Instalación y configuración

### Clonar el repositorio

```bash
git clone https://github.com/Anticonatudios/TopicosBI-proyecto-mongodb.git
cd TopicosBI-proyecto-mongodb
```

### Crear el entorno virtual

```bash
python -m venv myenv
```

### Activar el entorno virtual

En Git Bash:

```bash
source myenv/Scripts/activate
```

### Instalar las dependencias

```bash
pip install -r requirements.txt
```

### Configurar las variables de entorno

Crear un archivo `.env` tomando como referencia `.env.example`:

```env
MONGODB_URI=mongodb://localhost:27017
MONGODB_URI_ATLAS=
MONGODB_NAME=biblioteca27
```

## 5. Ejecución del proyecto

Para comprobar la conexión:

```bash
python notebook/connect.py
```

Para insertar los libros de ejemplo:

```bash
python notebook/inserts.py
```

Para ejecutar las consultas:

```bash
python notebook/reads.py
python notebook/advanced_queries.py
python notebook/arrays_queries.py
python notebook/sorting_queries.py
```

Para realizar actualizaciones y eliminaciones:

```bash
python notebook/updates.py
python notebook/deletes.py
```

**Nota:** `deletes.py` contiene instrucciones que pueden eliminar documentos e incluso vaciar la colección. Revisar el archivo antes de ejecutarlo.

Para ejecutar las agregaciones:

```bash
python notebook/aggregation_examples.py
```

El tutorial interactivo se encuentra en `notebook/tutorial_mongodb.ipynb` y puede abrirse desde Visual Studio Code con la extensión Jupyter.

## 6. Pruebas automatizadas

El proyecto utiliza Pytest para verificar que las principales dependencias estén instaladas.

```bash
python -m pytest -v
```

## 7. Integración continua con Jenkins

Se utiliza Jenkins para automatizar las siguientes etapas:

1. **Checkout:** obtiene el código desde GitHub.
2. **Install:** crea un entorno virtual e instala las dependencias.
3. **Run tests:** instala Pytest y ejecuta las pruebas automatizadas.

## 8. Autor

Proyecto académico desarrollado para el curso de Tópicos de Business Intelligence.

Universidad Nacional de Cajamarca.
Autor: Anticona Fabian Jhon Marcos