# Comparador de algoritmos de búsqueda de caminos

Proyecto en Python que visualiza y compara **Dijkstra, A\* y Greedy Best-First** en mapas de cuadrícula. La interfaz hecha con Pygame muestra el camino encontrado y registra el tiempo de ejecución, los nodos explorados y la longitud de la ruta. También incluye una comparación por consola para probar los algoritmos sin instalar Pygame.

## Cómo ejecutarlo

Se necesita Python 3.10 o posterior. Desde la raíz del proyecto:

```bash
# Comparación por consola (solo biblioteca estándar de Python)
python comparar_algoritmos.py data/caso_base.txt

# Interfaz gráfica
python -m pip install -r requirements.txt
python gui/main_gui.py
```

En la ventana, pulsa **L** y escribe en la terminal el nombre de un archivo de `data/`, por ejemplo `caso_medio.txt`. Después, usa **1** para Dijkstra, **2** para A\* o **3** para Greedy. Los resultados de la interfaz se agregan a `results/experimentos.csv`.

## Mapas incluidos

| Archivo | Escenario |
| --- | --- |
| `data/caso_base.txt` | Cuadrícula abierta. |
| `data/caso_medio.txt` | Obstáculos que obligan a rodearlos. |
| `data/caso_limite.txt` | Destino encerrado, sin ruta posible. |

Cada carácter representa una celda: `S` es el inicio, `E` el destino, `X` un obstáculo y `.` una celda libre. Se permiten movimientos horizontales y verticales, cada uno con costo 1. Para usar otro mapa, crea un archivo de texto con filas del mismo ancho y un único `S` y `E` en `data/`; pásalo a la comparación por consola o cárgalo con **L** en la interfaz.

## Qué se compara

| Algoritmo | Prioridad de búsqueda |
| --- | --- |
| Dijkstra | Costo acumulado `g(n)`. |
| A\* | `g(n) + h(n)`, con distancia Manhattan como heurística. |
| Greedy Best-First | Solo `h(n)`. Puede encontrar una ruta más larga. |

**Pasos** cuenta los movimientos de la ruta (`-1` en el CSV si no existe). **Nodos** cuenta las posiciones exploradas por primera vez. El tiempo depende del equipo y del entorno, por lo que conviene ejecutar las estrategias en la misma sesión para compararlas.
