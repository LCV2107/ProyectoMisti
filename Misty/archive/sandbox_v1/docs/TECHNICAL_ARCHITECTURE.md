# Arquitectura técnica (Etapa 1)

Ren'Py 8.5.3 · 1920×1080 · Inspección y pruebas con RenForge 0.7.3.

## Estructura

```
game/
  core/                 sistemas (no saben nada de la historia concreta)
    state.rpy           variables `default` + máquina de estados narrativa
    calendar.rpy        7 días × 3 periodos, DAY_PLAN, avance del reloj
    events.rpy          registro, disponibilidad, consecuencias
    navigation.rpy      lugares: desbloqueo, horario, personajes presentes
    inventory.rpy  relationships.rpy  journal.rpy
    loop.rpy            bucle de juego (lo único que mueve el tiempo)
    testing.rpy         invariantes, validación, autojugador, exportación de documentos
  data/                 contenido declarativo (catálogos inmutables)
    event_catalog.rpy   MATRIZ DE EVENTOS (fuente única de verdad)
    locations.rpy  items.rpy  educational_topics.rpy  characters.rpy  journal_texts.rpy
    scenes.rpy          composición visual: marcadores del mapa, zonas clicables,
                        posición de personajes y transeúntes (solo presentación)
  story/                narración (labels ev_<event_id>)
    prologue.rpy  day_01..04.rpy  misti_excursion.rpy  misti_dream.rpy  day_06.rpy  ending.rpy
    places/*.rpy        actividades opcionales por lugar
  screens/              interfaz provisional (sin lógica)
    ui_common.rpy       estilos, fondos con tinte por periodo, siluetas Placeholder
    calendar_hud.rpy    HUD de fecha/periodo + resumen de jornada
    city_map.rpy        mapa ilustrado clicable (images/map.png)
    activity_screen.rpy panorámica desplazable con hotspots (images/bg_<lugar>.png)
    inventory_screen.rpy  journal_screen.rpy
  screens.rpy  gui.rpy  minimal_ui.rpy  options.rpy   (base de Ren'Py + estilo)
  images/               imágenes de REFERENCIA (provisionales): map.png, bg_<lugar>.png (3840x1080)
docs/  tests/runs/  (informes JSON de los recorridos automáticos)
tools/gen_art.py       genera las imágenes de referencia (SVG -> PNG con Chromium/Playwright)
```

## Contratos entre sistemas

1. **Estado guardable = `default`.** Los catálogos se crean en `init python` y no se modifican nunca, así que no entran en el guardado. No se usa `persistent` para la partida.
2. **Las pantallas no modifican el estado.** Devuelven una intención (`Return(("goto", id))`, `("event", id)`, `("map",)`, `("rest",)`) y `label exploration_turn` la procesa una sola vez. Por eso un clic no puede consumir dos periodos y el rollback y el guardado ven siempre un estado coherente.
3. **El tiempo solo avanza en `consume_period()`**, llamado desde `finish_event()`, `pass_time` o los huecos cerrados. `run_event` comprueba que ningún label narrativo toque el reloj.
4. **Eventos — tres responsabilidades:**
   - Disponibilidad: `event_status(eid)` → `available | locked(motivo) | done | hidden`, sin efectos secundarios.
   - Ejecución: `call run_event(eid)` → `begin_event` → label `ev_<eid>` → `finish_event`.
   - Consecuencias: los efectos declarados en el catálogo se aplican **una vez** al terminar. Las decisiones internas se registran con `record_decision()`.
5. **Calendario frente a estado narrativo.** `DAY_PLAN` dice *cuándo* ocurre un evento principal; `story_state` dice *si puede* ocurrir (`states`), y `enter_state` aplica transiciones validadas por `STATE_TRANSITIONS`. Una transición inválida lanza `GameLogicError`.
6. **Sin callejones sin salida.** Los eventos principales se fuerzan en su hueco, y «Dejar pasar el tiempo» siempre está disponible.

## Exploración visual (mapa + panorámicas)

- **Mapa:** `city_map` dibuja `images/map.png`, con un marcador por lugar en `MAP_POS`. Cada marcador muestra el número de actividades disponibles; los lugares bloqueados aparecen atenuados y su ficha explica el motivo. Clic → `("goto", id)`.
- **Panorámica:** `location_view(lid, sel)` es un `viewport` de 3840 px. Se recorre arrastrando, con la rueda, acercando el cursor a los bordes o con las flechas.
  - Contiene zonas clicables (`SCENES[lid]["objects"]`), personajes principales (`people_pos`) y transeúntes (`ambient`).
  - Clic → `("select", id)`: el bucle guarda `current_hotspot` y vuelve a mostrar la pantalla con el panel de esa zona.
  - Desde el panel, `("event", eid)`.
- **Qué actividad aparece en qué zona** se declara en el catálogo con `hotspot=` (un objeto o un personaje; un evento puede estar en varios). `validate_catalog()` comprueba que la zona exista.
- **Personajes visibles:** los que tocan por horario (`people` en `locations.rpy`) más los que tienen alguna actividad visible ahí, para que nunca quede una actividad sin nadie a quien hacer clic.
- **Siluetas:** `Placeholder("boy"/"girl")` de Ren'Py, coloreadas con `ColorizeMatrix` según `CHAR_SPRITES`, y una `AlphaBoostMatrix` que las hace opacas. En los diálogos, el `callback` de cada `Character` muestra a quien habla y atenúa a los demás (`SPEAKER_POS`).
- **Luz del periodo:** `period_matrix()` tiñe la ilustración (mañana neutra, tarde cálida, noche azul).
- **Sustituir por arte definitivo:**
  - Reemplaza los PNG manteniendo el nombre y el tamaño, y ajusta las coordenadas en `scenes.rpy`.
  - Para personajes reales, cambia `char_sprite()` y `ambient_sprite()` por imágenes.
  - La lógica no cambia.

## Estética de papel e iconos (10 de noviembre de 2026)

En las pantallas de juego no hay paneles oscuros: todo se representa con imágenes.

| Elemento | Representación | Archivo |
|---|---|---|
| Fecha y periodo | Hoja de calendario + icono de sol, atardecer o luna; tres mini-iconos con el progreso del día | `screens/calendar_hud.rpy` |
| Lugares en el mapa | Chinchetas (naranja = actividades, azul = abierto, gris = cerrado) + ficha de papel con retratos | `screens/city_map.rpy` |
| Nombre del lugar | Letrero de madera | `screens/activity_screen.rpy` |
| Objeto o personaje seleccionado | Tarjeta de papel con retrato de busto (o icono) y etiquetas de actividad: icono de tipo + relojes de coste | `hotspot_card` |
| Mochila | Se abre sobre la escena (sin cambiar de pantalla); objetos como iconos; nota del objeto; imprescindibles cosidos en el cuero | `screens/inventory_screen.rpy` |
| Diario | Libro que se abre con animación; cintas = secciones; páginas con letra manuscrita (Caveat), retratos, miniaturas y polaroids | `screens/journal_screen.rpy` |
| Resumen del día | Doble página del diario | `day_summary` |
| Diálogo y elecciones | Pergamino, nombre en cinta, elecciones como etiquetas de papel | `minimal_ui.rpy` |
| Avisos | Etiqueta de papel con el icono de lo obtenido | `discovery_toast` |
| Acciones | Iconos: reloj de arena (pasar el tiempo), mapa (volver), flechas, cerrar | `images/icons/` |

Recursos de referencia generados con `tools/gen_ui.py` (`images/ui/`, `images/icons/`); se sustituyen por arte definitivo manteniendo el nombre. El menú principal y los menús del sistema (guardar, opciones…) conservan el estilo oscuro minimalista aprobado.

## Cómo ampliar contenido

**Nueva actividad.** Añádela al catálogo y escribe su label:

```python
# data/event_catalog.rpy
register_event("e_yanahuara", "Visitar el mirador de Yanahuara", "ev_e_yanahuara",
    "yanahuara", 2, 7, ("morning", "afternoon"), category="educational",
    prerequisites=[("knows", "uso_sillar")], effects=[("memory", "yanahuara")])
```
```renpy
# además: añadir hotspot="mirador" al register_event y la zona en data/scenes.rpy
# story/places/yanahuara.rpy
label ev_e_yanahuara:
    $ provisional()
    "..."
    return
```

**Nuevo lugar.** Usa `register_location(...)` en `data/locations.rpy` y desbloquéalo con el efecto `("unlock", id)` o con condiciones en `unlock=`.

**Nuevo conocimiento, objeto, recuerdo o nota.** Añade una entrada al diccionario correspondiente en `data/`. Un objeto nuevo necesita además su icono `images/icons/item_<id>.png`.

**Ilustraciones.** Coloca `images/bg_<location_id>.png` y `place_background()` lo usará automáticamente.

**Interfaz definitiva.** Sustituye `screens/*.rpy` manteniendo los mismos valores de `Return(...)`; `core/` y `data/` no cambian.

Después de cualquier cambio, ejecuta `validate_catalog()` (consola o RenForge), los recorridos `mt_test_*` y regenera la matriz con `export_event_catalog_md()`.

## Verificación con RenForge

RenForge se usó como instrumento de verificación, no como sustituto del diseño:

- `renforge_scan_project` / `inspect_project`: inventario estático de labels, variables y saltos.
- `renforge_eval`: `validate_catalog()`, comprobaciones de estado y lint en proceso.
- `renforge_jump mt_test_*`: recorridos automáticos completos.
- `renforge_run_scenario`: guardado, carga, rollback y acceso indebido.

**Limitaciones encontradas:**
- RenForge está en desarrollo activo.
- El clic en «Comenzar» del menú principal se reporta como fallo (`JumpOutException`), aunque es el comportamiento normal de `Start()`. Hay que usar `renforge_new_game`.
- `renforge_new_game` y `renforge_jump` exigen el mismo modo de editor que la sesión abierta.
- El lint de línea de comandos no está disponible; se ejecuta `renpy.lint.lint()` dentro del proceso. En un proceso recién arrancado no produce ruido; después de recargar en caliente, informa de `define` duplicados falsos.
- El Live Editor inyecta archivos `zzrenforge_*` en `game/` durante la sesión; `renforge_stop` los limpia.
