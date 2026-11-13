# Recuerdos de mi visita al Señor Misti — Diseño en 7 capítulos

Versión simplificada (noviembre 2026). Sustituye al prototipo sandbox de 7 días,
que queda guardado en `archive/sandbox_v1/` (ver su `LEEME.md` para restaurarlo).

## Estructura

- **El diario de Miguel es el menú central.** Tiene tres cintas: *Capítulos*, *Conocimientos* y *Recuerdos*.
- **7 capítulos = 7 minijuegos**, en el orden de la historia. Cada capítulo se desbloquea al terminar el anterior.
- **Nunca se pierde.** Los errores solo bajan estrellas (de 1 a 3) y cada error da una pista.
- **Se puede repetir** cualquier capítulo terminado. Se guarda la mejor puntuación.
- Al terminar un capítulo se ve su página de resultado: estrellas, conocimientos aprendidos y una foto (recuerdo) para el diario.
- Durante la partida, el icono del libro (abajo o arriba a la derecha) abre el diario en modo consulta.

| # | Capítulo | Minijuego | Mecánica | Estrellas | Conocimientos |
|---|---|---|---|---|---|
| 1 | Llegada | Encuentra a papá | Clic en Agustín entre la gente del terminal (vale clic en su cartel) | según los clics fallidos | — |
| 2 | La Ciudad Blanca | Postales al mapa | Arrastrar 4 postales a su chincheta, guiándose por la pista | según las postales mal colocadas | sillar, patrimonio, volcanes de Arequipa |
| 3 | ¿Qué es un volcán? | Arma el volcán | Arrastrar 5 nombres a las partes del corte del volcán | según los errores | qué es un volcán, partes, historia del Misti |
| 4 | Preparación | Prepara la mochila | Arrastrar a la mochila las 5 cosas útiles; las 5 inútiles se rechazan con su explicación | según lo inútil metido | condiciones de altura |
| 5 | Excursión al Misti | Sendero seguro | Clic en 6 basuras sin tocar plantas ni piedras, y luego una decisión de seguridad (separarse del grupo resta 1 estrella) | según los toques a la naturaleza | cuidado del entorno |
| 6 | El Señor Misti | ¿Qué harías si…? | 3 preguntas al Misti (cambian el epílogo) y luego 6 tarjetas de situaciones de riesgo | 6 aciertos = 3, 4–5 = 2, menos = 1 | riesgos volcánicos, monitoreo |
| 7 | Despedida | Parejas de recuerdos | Memoria de 12 cartas (6 parejas) con fotos del viaje | ≤9 intentos = 3, ≤14 = 2 | — |

El epílogo cambia según las preguntas hechas al Misti y si se reúnen 18 o más estrellas.

## Archivos

- `game/data/chapters.rpy`: datos de los capítulos (`CHAPTERS`), recuerdos (`MEMORIES`) y posiciones del mapa.
- `game/data/educational_topics.rpy`: los 10 conocimientos (`KNOWLEDGE`).
- `game/core/progress.rpy`: estrellas, desbloqueo y `complete_chapter()`.
- `game/screens/chapter_book.rpy`: el diario, la página de resultado y la cabecera de los minijuegos.
- `game/minigames/mg1…mg7_*.rpy`: una clase de juego y una pantalla por minijuego (patrón común en `mg_common.rpy`).
- `game/chapters/flow.rpy`: inicio, bucle del diario (`hub`) y `play_chapter`.
- `game/chapters/story.rpy`: los diálogos de cada capítulo (texto provisional) y el epílogo.
- `game/core/testing.rpy`: la prueba automática `mt_test_all` (escribe `tests/runs/chapters.json`).

## Pendiente de contenido

- Revisar los diálogos (están marcados como *texto provisional*) frente al cuento original.
- Las siluetas y los fondos son de referencia: cambiarlos por el arte final con los mismos nombres de archivo.
