# Informe de pruebas — 7 capítulos (13 nov 2026)

Ren'Py 8.5.3, probado con RenForge en el equipo IGPLCV.

## Automática
- `mt_test_all` recorre los 7 capítulos: 21/21 estrellas, 10/10 conocimientos, 7/7 recuerdos, `problems: []` (`tests/runs/chapters.json`).
- Lint de Ren'Py: sin avisos del juego (`tests/runs/lint.txt`; el único aviso es del archivo temporal de RenForge).

## Manual (clics reales sobre el juego)
| Cap. | Prueba | Resultado |
|---|---|---|
| 1 | Clic fallido da pista; clic en el cartel gana | OK |
| 2 | Lógica de soltar (chincheta incorrecta / fuera / correcta) | OK (simulada: la herramienta no puede arrastrar) |
| 3 | Lógica de soltar y etiquetas colocadas | OK (simulada) |
| 4 | Basura rechazada con explicación; útiles a la mochila | OK (simulada) |
| 5 | Tocar piedra = error y pista; 6 basuras = fin; menú de seguridad | OK (clics reales) |
| 6 | Preguntas del sueño; tarjetas con acierto/error; 5/6 = 2 estrellas | OK (clics reales) |
| 7 | Parejas con clics reales; 6 intentos = 3 estrellas, 11 = 2 | OK |
| Diario | Cintas, conocimientos (lista + detalle), recuerdos, repetir, resultado, epílogo | OK |

## Corregido durante la prueba
- Cap. 3: «Cámara magmática» se salía de la etiqueta; la casilla del cono quedaba encima de la chimenea.
- Cap. 4: se veía el rótulo «↑ azotea» del fondo y la etiqueta «Agua» no se leía; ahora las cosas están en una bandeja de papel.
- Cap. 6: el texto de las opciones era blanco sobre papel; fondo nocturno del Misti en lugar de pantalla negra.
- Diario: los conocimientos se salían de las páginas (ahora lista + detalle); las fotos de los recuerdos y del resultado no encajaban en la polaroid.
- Contadores (basura e intentos) bajados para no tapar la marca «Texto provisional».

## Falta probar a mano
- **Arrastrar con el ratón** en los capítulos 2, 3 y 4 (la lógica está probada, pero el gesto real no).
