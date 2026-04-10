# Arquitectura

## Flujo recomendado

1. La UI recibe una accion del usuario.
2. La UI llama a un servicio.
3. El servicio valida y coordina el caso de uso.
4. La infraestructura ejecuta tareas tecnicas.
5. El servicio devuelve un resultado limpio.
6. La UI solo muestra el resultado.

## Que no hacer

- UI mezclada con Selenium
- UI mezclada con Excel
- Credenciales en el codigo
- Clases gigantes con todo adentro
- Diccionarios enormes sin validar

## Que si hacer

- Un servicio por proceso importante
- Un modelo por entidad importante
- Un repositorio por tipo de persistencia
- Una carpeta por responsabilidad tecnica
