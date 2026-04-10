# Plantilla Madre de Proyectos Python

Base profesional y moderna para crear aplicaciones nuevas sin depender de un solo archivo gigante.

## Objetivo

Esta plantilla sirve como punto de partida para:

- Apps de escritorio con Flet
- Automatizaciones con Selenium
- Procesos de Excel
- Backends ligeros o servicios internos

## Principios

- Separar UI, negocio e infraestructura
- Centralizar configuracion
- Modelar datos con clases claras
- Mantener servicios pequenos y reutilizables
- Preparar el proyecto para crecer sin romper todo

## Estructura

```text
PLANTILLA_MADRE_PROYECTOS/
├─ data/
├─ docs/
├─ logs/
├─ scripts/
├─ src/
│  └─ app_template/
│     ├─ config/
│     ├─ domain/
│     ├─ infrastructure/
│     ├─ services/
│     ├─ shared/
│     ├─ ui/
│     ├─ bootstrap.py
│     └─ main.py
├─ tests/
├─ .env.example
└─ pyproject.toml
```

## Como usarla

1. Copia esta carpeta.
2. Renombra `app_template` por el nombre real del proyecto.
3. Actualiza `APP_NAME` y las rutas en `.env`.
4. Agrega tus casos de uso dentro de `services/`.
5. Coloca Selenium, Excel, correo o archivos dentro de `infrastructure/`.
6. Deja la UI solamente en `ui/`.

## Regla clave

La UI llama servicios.
Los servicios usan modelos y repositorios.
La infraestructura toca Selenium, Excel, JSON, correo, archivos o APIs.

## Guia rapida por carpeta

- `config/`: settings, constantes y lectura de entorno
- `domain/`: modelos del negocio
- `services/`: logica principal y casos de uso
- `infrastructure/`: integraciones tecnicas
- `ui/`: pantallas Flet o futuras vistas web
- `shared/`: contratos y utilidades comunes
- `tests/`: pruebas unitarias

## Proximo paso recomendado

Cuando quieras crear tu siguiente proyecto, no copies un script viejo. Copia esta plantilla y llena cada capa con responsabilidad clara.
