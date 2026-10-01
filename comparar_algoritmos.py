"""Compara los algoritmos de búsqueda sobre un mapa desde la consola."""

import argparse
import time

from src.algoritmo_a_estrella import buscar_camino, cargar_datos


ESTRATEGIAS = ("dijkstra", "a_estrella", "greedy")


def main():
    parser = argparse.ArgumentParser(
        description="Compara Dijkstra, A* y Greedy en un mapa de data/."
    )
    parser.add_argument(
        "mapa",
        nargs="?",
        default="data/caso_base.txt",
        help="ruta del mapa relativa a la raíz del proyecto (por defecto: data/caso_base.txt)",
    )
    args = parser.parse_args()

    mapa, inicio, fin = cargar_datos(args.mapa)
    if not mapa or inicio is None or fin is None:
        parser.exit(1, "No se pudo cargar un mapa válido con S y E.\n")

    print(f"{'Algoritmo':<12} {'Pasos':>7} {'Nodos':>7} {'Tiempo (ms)':>12}")
    print("-" * 41)
    for estrategia in ESTRATEGIAS:
        comienzo = time.perf_counter()
        _, nodos, pasos = buscar_camino(mapa, inicio, fin, estrategia)
        tiempo_ms = (time.perf_counter() - comienzo) * 1000
        pasos_texto = str(pasos) if pasos >= 0 else "sin ruta"
        print(f"{estrategia:<12} {pasos_texto:>7} {nodos:>7} {tiempo_ms:>12.3f}")


if __name__ == "__main__":
    main()
