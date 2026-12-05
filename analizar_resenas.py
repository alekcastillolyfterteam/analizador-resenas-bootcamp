"""Analizador de reseñas de un bootcamp.

Lee un CSV con las reseñas que tú mismo copiaste de una plataforma
independiente (columnas: fecha, estrellas, idioma, texto) y resume:
- cuántas reseñas hay por mes,
- la nota promedio,
- qué porcentaje trae detalles concretos,
- días con muchas reseñas juntas (para mirarlas con más cuidado),
- cuántas hay en cada idioma.

Uso:  python analizar_resenas.py resenas.csv
Sin dependencias: solo la biblioteca estándar de Python 3.
"""
import csv
import sys
from collections import Counter

# Palabras que suelen aparecer cuando alguien cuenta una experiencia real.
DETALLES = ("proyecto", "código", "codigo", "revisión", "revision", "mentor",
            "horas", "semana", "python", "javascript", "react", "sql", "git",
            "project", "code", "review", "hours", "week")
MIN_PALABRAS = 40      # una reseña con menos palabras rara vez trae detalle
DIA_CARGADO = 5        # 5 o más reseñas el mismo día: revisar con calma


def es_detallada(texto):
    t = texto.lower()
    return len(t.split()) >= MIN_PALABRAS or sum(p in t for p in DETALLES) >= 2


def analizar(ruta):
    with open(ruta, newline="", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    if not filas:
        print("El archivo no tiene reseñas.")
        return
    por_mes = Counter(r["fecha"][:7] for r in filas)
    por_dia = Counter(r["fecha"][:10] for r in filas)
    por_idioma = Counter(r["idioma"].strip().lower() for r in filas)
    notas = [float(r["estrellas"]) for r in filas]
    detalladas = sum(es_detallada(r["texto"]) for r in filas)

    print(f"Reseñas: {len(filas)}  ·  Nota promedio: {sum(notas) / len(notas):.1f}")
    print(f"Con detalles concretos: {detalladas} ({100 * detalladas / len(filas):.0f} %)")
    print("Por idioma:", ", ".join(f"{k}: {v}" for k, v in por_idioma.items()))
    print("\nReseñas por mes:")
    for mes in sorted(por_mes):
        print(f"  {mes}  {'#' * por_mes[mes]} {por_mes[mes]}")
    cargados = [d for d, n in por_dia.items() if n >= DIA_CARGADO]
    if cargados:
        print("\nDías con muchas reseñas juntas (léelas con más cuidado):", ", ".join(sorted(cargados)))
    else:
        print("\nNo hay días con muchas reseñas juntas.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Uso: python analizar_resenas.py resenas.csv")
    analizar(sys.argv[1])
