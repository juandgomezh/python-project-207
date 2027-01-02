# Analizador de páginas

[![hexlet-check](https://github.com/juandgomezh/python-project-207/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/juandgomezh/python-project-207/actions)

Aplicación web para analizar páginas. La cual permite registrar sitios, verificarlos si responden y consultar el historial de verificaciones, con su respectivo código de respuesta, h1, title y description de cada una.

Está hecha con Flask y PostgreSQL, y desplegada en Render con Docker.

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

```bash
cp .env.example .env
```

Ejemplo de valores:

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
