# Curso Big Data – Proyecto TechStore (Entorno Completo)

Este repositorio contiene un entorno completo para el curso de Big Data basado en el caso **TechStore**. Incluye servicios y herramientas de Big Data para que los alumnos puedan practicar sin instalaciones complejas.

## Servicios incluidos
- **MongoDB 6** (almacenamiento NoSQL)
- **Apache Kafka 3.7** (streaming de datos)
- **JupyterLab** (entorno de notebooks)
- **Apache Spark 3.5** (procesamiento distribuido)
- **FastAPI** (API REST de ejemplo)
- **Streamlit** (dashboard simple)

## Cómo usar

1. Clona este repositorio:
   ```bash
   git clone https://github.com/luisG981/cursoBigData.git
   cd cursoBigData/environment
   ```

2. Levanta los servicios:
   ```bash
   docker compose up -d
   ```

3. Accede a las herramientas en tu navegador:
   - JupyterLab: http://localhost:8888
   - FastAPI docs: http://localhost:8000/docs
   - Dashboard: http://localhost:8501
   - Spark UI: http://localhost:8080

4. Para apagar todo:
   ```bash
   docker compose down
   ```

## Estructura del proyecto

- `backend/`: API de FastAPI con conexión a MongoDB y productor Kafka.
- `frontend/`: Dashboard simple con Streamlit.
- `databases/`: Scripts de inicialización de MongoDB y ejemplo para Kafka.
- `datasets/`: Archivos JSON y CSV de prueba.
- `notebooks/`: Notebooks de práctica por semana.
- `environment/`: Archivo `docker-compose.yml` para levantar los servicios.

