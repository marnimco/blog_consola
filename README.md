# Blog en Python y Django

## Descripción

Este proyecto consiste en un blog desarrollado en Python que comenzó como una aplicación por consola y se encuentra en proceso de transformación en una aplicación web con Django.

El blog por consola utiliza Programación Orientada a Objetos (POO) y permite guardar y recuperar publicaciones mediante un archivo JSON.

## Estructura del proyecto

- `main.py`: ejecuta el blog por consola.
- `blog/`: contiene los módulos del blog original.
- `posts.json`: almacena las publicaciones del blog por consola.
- `manage.py`: permite ejecutar comandos de Django.
- `blog_project/`: contiene la configuración principal del proyecto Django.
- `posts/`: aplicación Django destinada a las publicaciones del blog.
- `requirements.txt`: contiene las dependencias necesarias.
- `.gitignore`: identifica los archivos que Git debe ignorar.

## Programación Orientada a Objetos

El blog por consola utiliza tres clases:

- **Autor:** representa a una persona autora y contiene su información.
- **Post:** representa una publicación y contiene un objeto Autor.
- **Blog:** administra la lista de publicaciones y permite listarlas, buscarlas, filtrarlas y agregar nuevas.

## Persistencia JSON

Al iniciar el blog por consola, las publicaciones se cargan desde `posts.json` y se convierten en objetos.

Al seleccionar la opción de guardar, los objetos se convierten en diccionarios y se almacenan nuevamente en el archivo JSON.

## Instalación del proyecto Django

**1. Clonar el repositorio:**

`git clone https://github.com/marnimco/blog_consola.git`

**2. Entrar en la carpeta:**

`cd blog_consola`

**3. Crear un entorno virtual:**

`python -m venv venv`

**4. Activar el entorno virtual en Windows PowerShell:**

`.\venv\Scripts\Activate.ps1`

**5. Instalar las dependencias:**

`pip install -r requirements.txt`

**6. Iniciar el servidor de Django:**

`python manage.py runserver`

**7. Abrir en el navegador:**

http://127.0.0.1:8000/

## Aplicación Django

El proyecto Django se llama `blog_project` y contiene una aplicación llamada `posts`, registrada en `INSTALLED_APPS`.

El idioma está configurado como español de Argentina y la zona horaria corresponde a Buenos Aires.

Esta etapa contiene la configuración inicial de Django. Las funcionalidades web del blog se desarrollarán en las siguientes entregas.

## Ejecución del blog por consola

Para ejecutar la versión anterior del blog, escribir:

`python main.py`

El programa permite listar, buscar, filtrar, crear y validar publicaciones, además de guardar los datos en JSON.

Para conservar nuevas publicaciones, seleccionar la opción 6 antes de salir.