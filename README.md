# Analizador de páginas

[![hexlet-check](https://github.com/juandgomezh/python-project-207/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/juandgomezh/python-project-207/actions)

En este proyecto vas a crear una app web real que analiza páginas, guarda los resultados en una base de datos y se publica en línea.
También aprenderás a usar integración continua (CI), como en los proyectos profesionales.

Proyecto de aprendizaje de Códica: https://app.codica.la/programs/python
Así debería funcionar: https://files.hexlet.app/a/rldh42

## Demo

https://python-project-207-oiz0.onrender.com

La primera carga puede tardar unos segundos (plan gratuito de Render).

## Stack

Python 3.14, Flask, PostgreSQL, psycopg, BeautifulSoup, Tailwind CSS, Docker

## Instalación

0. Requisitos: Python 3.14, uv, Node.js con npm, PostgreSQL y `psql`.

```bash
git clone https://github.com/juandgomezh/python-project-207.git
cd python-project-207
make setup
```

1. Crear un archivo `.env` en la raíz:

```
SECRET_KEY=una-clave-secreta
DATABASE_URL=postgresql://usuario:clave@localhost:5432/analizador
```

2. Crear la bd de datos:

```
createdb -h localhost -U usuario analizador
```

3. Crear las tablas (`make init-db` no lee `.env`, por eso se exporta la variable):

```bash
export DATABASE_URL=postgresql://usuario:clave@localhost:5432/analizador
make init-db
```

## Comandos

```bash
make dev    # desarrollo, http://localhost:5000
make start  # gunicorn, http://localhost:8000
make lint   # revisión de estilo
```

## Pasos de uso
1. Escriba una URL en la página principal y pulse "Verificar".
2. En la página del sitio, pulse "Iniciar verificación".
3. Consulte el código de respuesta, h1, title y description.

---

<details>
<summary>Pruebas automáticas de Códica</summary>

Las pruebas se ejecutan en cada commit. El archivo `.github/workflows/hexlet-check.yml` es el responsable de ejecutarlas: no lo elimine ni lo renombre, y no cambie el nombre del repositorio.

</details>

## Acerca de Códica

[Códica](https://app.codica.la/) es una escuela de programación: programas de aprendizaje propios con práctica, apoyo de mentores y proyectos reales que quedan en su currículum. Este repositorio es uno de esos proyectos.
