# MiEspacioLector

**MiEspacioLector** es una API REST desarrollada con **FastAPI** que permite a los usuarios llevar un registro personal de sus lecturas.  
Cada usuario puede **crear, consultar, actualizar y eliminar** sus propios libros, con un sistema de **autenticación y autorización** que garantiza que solo los usuarios registrados acceden a su información.

---

## Características principales

- CRUD completo de libros:
  - Ver libros
  - Añadir nuevas lecturas
  - Actualizar información de libros
  - Eliminar libros
- Gestión de usuarios
- Autenticación y validación de usuarios
- Acceso restringido:  
  - Solo usuarios autenticados pueden acceder a la API
  - Cada usuario solo puede acceder y modificar **sus propios libros**
- Uso de **schemas (Pydantic)** para:
  - Crear libros
  - Actualizar libros
  - Leer libros
  - Crear y leer usuarios
- Estructura modular con routers
- Configuración de base de datos y modelos centralizada

---

## Tecnologías utilizadas

- **Python 3.10+**
- **FastAPI**
- **Pydantic**
- **SQLAlchemy**
- **Base de datos relacional**
- **JWT**
- **Uvicorn**
