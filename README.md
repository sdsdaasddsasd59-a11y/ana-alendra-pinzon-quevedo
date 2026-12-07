# Problema 1. Compromiso de clientes

**Estudiante** — ANA ALENDRA PINZON QUEVEDO

El programa analiza siete sesiones. Cada fila de la matriz contiene el ID del cliente, la duración de la sesión en segundos y el número de clics.

| Nivel | Regla |
| --- | --- |
| Alto | La duración supera los 180 segundos y el número de clics supera los 8. |
| Bajo | La duración es menor de 60 segundos o hay menos de 3 clics. |
| Medio | Cualquier otro caso. |

Por ejemplo, la sesión del cliente U307 dura 181 segundos y tiene 9 clics, por lo que se clasifica como Alto. La sesión de U304 dura exactamente 180 segundos y tiene 9 clics, por lo que se clasifica como Medio.

Ejecuta el programa con Python 3 desde la carpeta del repositorio.

```bash
python3 compromiso.py
```

El informe muestra el ID del cliente y el nivel de compromiso de cada sesión.
