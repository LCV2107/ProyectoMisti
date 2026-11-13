# Recuerdos de mi visita al Señor Misti — Diseño de juego (Etapa 1)

Adaptación interactiva del cuento de Hernando Tavera (Instituto Geofísico del Perú).
Novela visual educativa con exploración semiabierta. Motor: Ren'Py 8.5.3.

## Principio

**Historia principal lineal + exploración semiabierta + decisiones condicionales + ramas cortas que vuelven a confluir.**

| Nivel | Qué es | Dónde vive |
|---|---|---|
| A — Historia principal | 11 eventos obligatorios lanzados por el calendario | `category="main"`, `DAY_PLAN` |
| B — Rutas de personajes | Amistad con Valentina, Jair y Agustín (sin romance) | `category="character"` |
| C — Exploración educativa | Lugares, conocimientos, objetos, cuidado ambiental | `exploration`, `educational`, `optional` |

## Distinción de origen (obligatoria en todo el contenido)

Cada evento y lugar declara `origin`:

- `original`: acontecimiento del cuento (según la instrucción del proyecto).
- `verificar`: previsto por la instrucción; **confirmar con el texto del cuento**. No se tuvo acceso al texto durante esta etapa.
- `ampliacion`: ampliación narrativa de la adaptación.
- `mecanica`: creado para el videojuego (p. ej., el mercado y las compras).

Todo el diálogo es **original y provisional**: respeta la trama, no transcribe el cuento y se marca en pantalla con la etiqueta «TEXTO PROVISIONAL».

## Calendario (configurable en `core/calendar.rpy`)

Fechas de referencia: 10–16 de agosto de 2027. Es una decisión de adaptación; el cuento no fija un calendario.

| Día | Fecha | Mañana | Tarde | Noche |
|---|---|---|---|---|
| 1 | Mar 10 | Llegada | **libre** | Primera cena |
| 2 | Mié 11 | Valentina y Jair | **libre** | **libre** |
| 3 | Jue 12 | **libre** | ¿Qué es un volcán? | **libre** |
| 4 | Vie 13 | **libre** | Planificación | Mochila |
| 5 | Sáb 14 | Excursión (6:00 a. m.) | Descenso | Sueño con el Señor Misti |
| 6 | Dom 15 | Al despertar | **libre** | **libre** |
| 7 | Lun 16 | **libre** | Despedida (bus 2:00 p. m.) | — |

**9 periodos libres** y **25 actividades opcionales**: el jugador no puede hacerlo todo, así que elegir es parte del juego.

## Recursos

| Recurso | Implementación | Notas |
|---|---|---|
| Tiempo | Periodos discretos (mañana, tarde, noche) | Moverse no cuesta; las actividades relevantes cuestan 1; observar y consultar el diario o la mochila cuestan 0 |
| Inventario | 7 objetos, 4 imprescindibles | Sin peso, dinero ni deterioro. Agustín completa lo que falte |
| Conocimientos | 10 temas por id | Contenido científico provisional, con campo `review` |
| Relaciones | Valentina, Jair, Agustín (0–10) | Desbloquean escenas y variaciones; nunca bloquean la historia |
| Responsabilidad ambiental | Lista `eco_actions` | Sin barra visible; tiene consecuencias narrativas (sueño, epílogo) |

No hay hambre, sed, resistencia, dinero ni reputación.

## Seguridad y mensaje educativo

- Miguel nunca asciende solo. Si intenta adelantarse, Agustín lo detiene y le explica por qué; el juego no lo recompensa.
- Un descuido en la preparación solo cambia el diálogo (un leve mareo que se pasa descansando); nunca genera una situación de riesgo.
- El sueño no se convierte en una erupción real. El Señor Misti no es un enemigo: su mensaje central es siempre el mismo.
- Aniversario de Arequipa (15 de agosto): solo un ambiente festivo genérico, sin inventar un programa real.
