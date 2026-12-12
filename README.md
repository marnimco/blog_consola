# Blog en Python y Django

## Descripción

Este proyecto consiste en un blog desarrollado en Python que comenzó como una aplicación por consola y se encuentra en proceso de transformación en una aplicación web con Django.

El blog por consola utiliza Programación Orientada a Objetos (POO) y permite guardar y recuperar publicaciones mediante un archivo JSON.

## Requisitos

Para instalar y ejecutar el proyecto Django se necesita:

- **Python 3.12 o superior.**
- **Django 6.1.3**, que requiere Python 3.12 o superior.
- Git, para clonar el repositorio.

Se recomienda utilizar un entorno virtual para instalar las dependencias del proyecto.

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

### 1. Clonar el repositorio

`git clone https://github.com/marnimco/blog_consola.git`

### 2. Entrar en la carpeta del proyecto

`cd blog_consola`

### 3. Crear un entorno virtual

**En Windows:**

`python -m venv venv`

**En macOS o Linux:**

`python3 -m venv venv`

### 4. Activar el entorno virtual

**En Windows PowerShell:**

`.\venv\Scripts\Activate.ps1`

**En macOS o Linux:**

`source venv/bin/activate`

Una vez activado, el entorno virtual permite instalar las dependencias sin afectar otras instalaciones de Python.

### 5. Instalar las dependencias

Con el entorno virtual activado, ejecutar:

`python -m pip install -r requirements.txt`

Este comando instala las dependencias especificadas en `requirements.txt`, incluido Django.

## Base de datos y administración

El proyecto utiliza SQLite para almacenar las publicaciones.

Después de instalar las dependencias, ejecutar:

```powershell
python manage.py migrate
```

Este comando crea las tablas necesarias en la base de datos.

Para crear una cuenta administradora:

```powershell
python manage.py createsuperuser
```

Seguir las instrucciones de la terminal para establecer el nombre de usuario, correo electrónico y contraseña.

Luego, iniciar el servidor:

```powershell
python manage.py runserver
```

Acceder al panel administrativo en:

http://127.0.0.1:8000/admin/

Desde este panel se pueden crear, editar y eliminar publicaciones, asignándolas a una sección y un estado.

### Secciones del portfolio

- Sobre mí: presentación personal de la escritora.
- Libros: obras literarias y sus descripciones.
- Poemas: archivo de poesía.

Las publicaciones pueden tener tres estados: borrador, publicado o archivado.

Solamente las publicaciones con estado "Publicado" se muestran en el sitio web.

La base de datos local db.sqlite3 no se incluye en GitHub. Cada persona puede crear su propia base ejecutando las migraciones.

### 6. Iniciar el servidor de Django

`python manage.py runserver`

### 7. Abrir el proyecto en el navegador

Ingresar a:

http://127.0.0.1:8000/

Si la instalación fue correcta, se mostrará la página inicial de Django.

Para detener el servidor, presionar `Ctrl + C` en la terminal.

## Aplicación Django

El proyecto Django se llama `blog_project` y contiene una aplicación llamada `posts`, registrada en `INSTALLED_APPS`.

El idioma está configurado como español de Argentina (`es-ar`) y la zona horaria corresponde a Buenos Aires (`America/Argentina/Buenos_Aires`).

Esta etapa contiene la configuración inicial de Django. Las funcionalidades web del blog se desarrollarán en las siguientes entregas.

## Ejecución del blog por consola

Para ejecutar la versión anterior del blog, escribir:

`python main.py`

El programa permite listar, buscar, filtrar, crear y validar publicaciones, además de guardar los datos en JSON.

Para conservar nuevas publicaciones, seleccionar la opción 6 antes de salir.

## Estado del proyecto

El repositorio conserva el blog original desarrollado por consola y una primera versión web creada con Django.

La aplicación web incluye:

Una página de inicio que presenta el proyecto literario.

Una página «Acerca de» con información sobre la autora.

Un menú de navegación entre ambas páginas.

Templates HTML que utilizan herencia mediante base.html.

Vistas basadas en funciones que utilizan render().

URLs organizadas dentro de la aplicación posts.

Una hoja de estilos CSS personalizada.

El proyecto consiste en un blog literario desarrollado con Django, concebido como portfolio personal de escritora. Su objetivo es permitir la publicación y gestión de obras, poemas, artículos y novedades.

Las funcionalidades de gestión de publicaciones, autenticación de usuarios y almacenamiento en base de datos se incorporarán en futuras etapas.


## Instalación y ejecución del proyecto

Este proyecto fue desarrollado con Python y Django.

### 1. Clonar el repositorio

```bash
git clone https://github.com/marnimco/blog_consola.git
cd blog_consola
```

### 2. Crear y activar un entorno virtual

En Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar las dependencias

```powershell
python -m pip install -r requirements.txt
```

### 4. Crear la base de datos

El archivo `db.sqlite3` no se incluye en el repositorio porque está excluido mediante `.gitignore`.

Para generar la base de datos y aplicar las migraciones existentes:

```powershell
python manage.py migrate
```

Las migraciones del proyecto se encuentran en las carpetas `migrations` de las aplicaciones correspondientes.

### 5. Crear un superusuario

Para acceder al panel de administración de Django:

```powershell
python manage.py createsuperuser
```

Seguir las instrucciones de la terminal para configurar el usuario y la contraseña.

### 6. Iniciar el servidor

```powershell
python manage.py runserver
```

Abrir en el navegador:

http://127.0.0.1:8000/

Panel de administración:

http://127.0.0.1:8000/admin/

### 7. Cargar publicaciones

La base de datos generada inicialmente estará vacía.

Desde el panel de administración se pueden crear publicaciones con los siguientes campos:

- Título y contenido.
- Autor.
- Sección: Sobre mí, Libros o Poemas.
- Estado: Borrador, Publicado o Archivado.
- Imagen opcional.

Para que una publicación aparezca en el sitio, debe tener el estado **Publicado** y estar asignada a la sección correspondiente.

Las imágenes cargadas se almacenan localmente en la carpeta `media/` y deben incorporarse nuevamente en una instalación nueva si no se dispone de una copia de esos archivos.
