# Reporte de pruebas — Etapa 1

Fecha: 9 de noviembre de 2026 · Ren'Py 8.5.3.26051504 · Windows 11 · RenForge 0.7.3.
Solo se marca como superado lo que se ejecutó de verdad.

## Pruebas ejecutadas

| Prueba | Herramienta | Resultado |
|---|---|---|
| Lint de Ren'Py (proceso recién arrancado) | `renpy.lint.lint()` vía `renforge_eval` | **Sin errores ni avisos.** 280 bloques de diálogo, 3 502 palabras, 8 menús, 31 pantallas |
| Validación estática del catálogo | `validate_catalog()` | **0 problemas** (labels, referencias, calendario, cadena de estados, exclusiones, alcanzabilidad) |
| Recorrido sin actividades opcionales | `mt_test_lazy` | **Completo.** 11/11 eventos principales, 0 opcionales |
| Recorrido determinista, semilla 1 | `mt_test_explore` | **Completo.** 9 opcionales · epílogo: ambos amigos |
| Recorrido determinista, semilla 2 | `mt_test_explore2` | **Completo.** 9 opcionales · epílogo: Valentina |
| Recorrido determinista, semilla 3 | `mt_test_explore3` | **Completo.** 10 opcionales · epílogo: Valentina |
| Recorrido priorizando personajes | `mt_test_greedy` | **Completo.** 11 opcionales · relaciones 5/5/3 · epílogo: ambos + despedida |
| Invariantes en cada turno (en los 5 recorridos) | `check_invariants()` | **Ningún fallo** |
| Guardar y cargar | `renforge_run_scenario` | **Superado.** Restaura día, periodo, reloj, eventos, relaciones y diario |
| Rollback | `renforge_run_scenario` | **Superado.** Estado coherente; al rehacer, relación = 1 (sin duplicar), historial con 2 entradas |
| Repetir un evento no repetible | `event_status` / `begin_event` | **Superado.** `done`; `begin_event` devuelve `False` |
| Acceso indebido a un lugar | `enter_location` forzado | **Superado** para lugares bloqueados (Santa Catalina) y ocultos (Misti) |
| Primera partida manual | Usuario + RenForge | Mapa, lugar, charla, cena y resumen del día funcionan |
| Pestañas del diario | `renforge_run_scenario` + captura | **Corregido y superado.** Las pestañas no cambiaban con `SetScreenVariable` en clics de RenForge; ahora cada pestaña vuelve a abrir el diario con su parámetro |

Los informes JSON de cada recorrido están en `tests/runs/`.

## Validaciones de la instrucción (§15)

| # | Validación | Estado | Evidencia |
|---|---|---|---|
| 1 | Inicia sin errores | ✅ | Lanzamientos + lint |
| 2 | Partida nueva | ✅ | `renforge_new_game` + recorridos |
| 3 | El calendario avanza | ✅ | `time_token = 20` al final (día 7, tarde) en los 5 recorridos |
| 4 | Un clic no consume dos periodos | ✅ | Invariante `time_token == posición` en cada turno + arquitectura `Return` |
| 5 | Obligatorios en su momento | ✅ | Invariante «ningún principal pendiente en el pasado» |
| 6 | Bloqueados sin acceso | ✅ | `enter_location` lanza error; prueba forzada |
| 7 | No repetibles no explotables | ✅ | Invariante (1 aparición en el historial) + prueba de `begin_event` |
| 8 | Inventario conserva el estado | ✅ | Prueba de guardado y carga |
| 9 | El diario solo muestra lo conseguido | ✅ | Listas vacías al inicio; el recorrido sin opcionales termina con 5/10 conocimientos |
| 10 | Consecuencias observables | ✅ | 4 combinaciones de epílogo distintas en los recorridos |
| 11 | Relaciones mantenidas | ✅ | Guardado y carga + rollback |
| 12 | Guardar y cargar restaura todo | ✅ | Escenario `save_load` |
| 13 | Rollback sin duplicar | ✅ | Escenario `rollback_redo` |
| 14 | Sin labels inexistentes | ✅ | `validate_catalog` + lint |
| 15 | Completable sin opcionales | ✅ | `mt_test_lazy` |
| 16 | Epílogo con distintas combinaciones | ✅ | 5 recorridos con decisiones distintas |

## Actualización — exploración visual (10 de noviembre de 2026)

| Prueba | Resultado |
|---|---|
| `validate_catalog()` con la nueva comprobación de zonas clicables, mapa y panorámicas | **0 problemas** |
| Lint de Ren'Py (proceso recién arrancado) | **Sin errores ni avisos.** 32 pantallas |
| Recorridos `mt_test_lazy`, `explore`, `explore2`, `explore3`, `greedy` | **Los 5 completos**, mismos resultados que antes (deterministas) |
| Mapa: clic en el marcador → panorámica | **Superado** (escenario RenForge + captura) |
| Panorámica: clic en un personaje → panel → actividad → diálogo con siluetas | **Superado** (casa/Agustín, plaza/Jair) |
| Guardar y cargar en mitad de un diálogo con siluetas en pantalla | **Superado.** Estado y siluetas restaurados |
| Corregido durante la prueba | `Scroll()` no funcionaba con el ajuste personalizado (se sustituyó por una función propia); `ColorizeMatrix` no se puede multiplicar por `Matrix` (se creó `AlphaBoostMatrix`); el autojugador perdía el avance rápido tras elecciones dentro de bucles |

### Rediseño de papel e iconos

| Prueba | Resultado |
|---|---|
| Lint (proceso recién arrancado) | **Sin errores ni avisos.** 36 pantallas |
| `validate_catalog()` | **0 problemas** |
| Recorridos `mt_test_lazy`, `explore`, `greedy` | **Completos**, mismos resultados |
| Capturas revisadas | Diálogo de pergamino, mapa sin paneles oscuros, panorámica con letrero, tarjeta de objeto y de personaje, mochila vacía y con objetos + aviso con icono, diario (Personajes), resumen del día |

No revisado con captura: Santa Catalina, Sachaca, Mercado, Sabandía y Picantería en la panorámica (se validaron por datos), y el tinte de noche.

## No verificado todavía

- **Mochila** y las pestañas *Lugares*, *Conocimientos* y *Recuerdos* del diario: revisadas por código; sin captura propia.
- El lint se ejecutó **antes** de la corrección del diario (un cambio de 6 líneas en una pantalla; la recarga posterior no dio errores).
- El acceso indebido a un lugar **cerrado por horario** (no por bloqueo) se comprueba con la misma función, pero no tuvo una prueba propia.
- El **equilibrio** de las decisiones: ver los hallazgos en `NARRATIVE_ROUTES.md`.
- La **precisión científica** de los textos educativos: pendiente de revisión con el IGP.

## Cómo repetir las pruebas

```
renforge_jump  mt_test_lazy | mt_test_explore | mt_test_explore2 | mt_test_explore3 | mt_test_greedy
renforge_eval  validate_catalog()
renforge_eval  export_event_catalog_md()
```
