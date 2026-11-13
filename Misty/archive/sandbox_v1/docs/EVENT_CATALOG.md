# Matriz de eventos

> Generado automáticamente desde `game/data/event_catalog.rpy` con `export_event_catalog_md()`. No editar a mano.

## Calendario

| Día | Fecha | Mañana | Tarde | Noche |
|---|---|---|---|---|
| 1 | Martes 10 de agosto | **m_arrival** | free | **m_d1_dinner** |
| 2 | Miércoles 11 de agosto | **m_meet_friends** | free | free |
| 3 | Jueves 12 de agosto | free | **m_volcano_lesson** | free |
| 4 | Viernes 13 de agosto | free | **m_planning** | **m_backpack** |
| 5 | Sábado 14 de agosto | **m_excursion** | **m_excursion_return** | **m_dream** |
| 6 | Domingo 15 de agosto | **m_wake** | free | free |
| 7 | Lunes 16 de agosto | free | **m_farewell** | closed |

## Lugares

| id | Nombre | Origen | Periodos | Desbloqueo |
|---|---|---|---|---|
| `casa` | Casa de Agustín | Acontecimiento del cuento | Mañana, Tarde, Noche | efecto `unlock` |
| `plaza` | Plaza de Armas | Por verificar con el texto del cuento | Mañana, Tarde, Noche | efecto `unlock` |
| `santa_catalina` | Monasterio de Santa Catalina | Por verificar con el texto del cuento | Mañana, Tarde | efecto `unlock` |
| `sachaca` | Mirador de Sachaca | Por verificar con el texto del cuento | Mañana, Tarde | efecto `unlock` |
| `tienda` | Mercado del barrio | Ampliación narrativa | Mañana, Tarde | efecto `unlock` |
| `sabandia` | Molino de Sabandía | Por verificar con el texto del cuento | Mañana, Tarde | `flag, sabandia_invite` |
| `picanteria` | Picantería | Por verificar con el texto del cuento | Tarde, Noche | efecto `unlock` |
| `misti` | Volcán Misti | Acontecimiento del cuento | Mañana, Tarde, Noche | oculto |

## Categoría `main`

| event_id | Título | Lugar › zona | Días | Periodos | Coste | Requisitos | Efectos | Excluye | Origen |
|---|---|---|---|---|---|---|---|---|---|
| `m_arrival` | Llegada a Arequipa | casa | 1–7 | calendario | 1 | — | `journal, llegada`<br>`note, miguel_1`<br>`note, agustin_1`<br>`unlock, plaza` | — | Acontecimiento del cuento |
| | *Miguel llega y se encuentra con Agustín. Se desbloquea la exploración.* | | | | | | | | |
| `m_d1_dinner` | Primera cena | casa | 1–7 | calendario | 1 | — | `journal, plan_excursion`<br>`flag, excursion_announced` | — | Por verificar con el texto del cuento |
| | *Agustín anuncia la excursión del sábado.* | | | | | | | | |
| `m_meet_friends` | Valentina y Jair | plaza | 1–7 | calendario | 1 | — | `journal, amigos`<br>`note, valentina_1`<br>`note, jair_1`<br>`rel, valentina, 1`<br>`rel, jair, 1`<br>`unlock, santa_catalina`<br>`unlock, sachaca`<br>`unlock, tienda`<br>`unlock, picanteria` | — | Acontecimiento del cuento |
| | *Miguel conoce a Valentina y Jair. Decisión: con quién hablar primero (+1).* | | | | | | | | |
| `m_volcano_lesson` | ¿Qué es un volcán? | casa | 1–7 | calendario | 1 | — | `journal, leccion`<br>`know, que_es_volcan`<br>`know, partes_volcan`<br>`know, historia_misti` | — | Acontecimiento del cuento |
| | *Actividad educativa con Agustín. Pregunta final: si Miguel acierta, +1 Agustín.* | | | | | | | | |
| `m_planning` | Planificando la excursión | casa | 1–7 | calendario | 1 | — | `journal, planificacion`<br>`flag, rules_heard` | — | Acontecimiento del cuento |
| | *Reglas de seguridad. Valentina trae un mapa si la relación es buena.* | | | | | | | | |
| `m_backpack` | Preparar la mochila | casa | 1–7 | calendario | 1 | — | `journal, mochila` | — | Acontecimiento del cuento |
| | *Se evalúa la preparación. Agustín completa lo imprescindible que falte.* | | | | | | | | |
| `m_excursion` | Excursión al Misti | misti | 1–7 | calendario | 1 | — | `journal, excursion`<br>`memory, excursion` | — | Acontecimiento del cuento |
| | *6:00 a. m. Decisiones de observación, foto, cuidado ambiental y seguridad.* | | | | | | | | |
| `m_excursion_return` | El descenso | misti | 1–7 | calendario | 1 | — | `journal, regreso` | — | Por verificar con el texto del cuento |
| | *Regreso. La preparación cambia cómo se siente Miguel.* | | | | | | | | |
| `m_dream` | El Señor Misti | — | 1–7 | calendario | 1 | — | `journal, sueno`<br>`note, misti_1`<br>`memory, sueno` | — | Acontecimiento del cuento |
| | *Sueño: Miguel elige 3 de 4 preguntas; el orden se registra.* | | | | | | | | |
| `m_wake` | Al despertar | casa | 1–7 | calendario | 1 | — | `journal, despertar`<br>`flag, sabandia_invite` | — | Por verificar con el texto del cuento |
| | *Conversación con Agustín según la primera pregunta del sueño.* | | | | | | | | |
| `m_farewell` | Despedida | casa | 1–7 | calendario | 1 | — | `journal, despedida` | — | Acontecimiento del cuento |
| | *2:00 p. m. Epílogo variable y regreso a Huaraz.* | | | | | | | | |

## Categoría `character`

| event_id | Título | Lugar › zona | Días | Periodos | Coste | Requisitos | Efectos | Excluye | Origen |
|---|---|---|---|---|---|---|---|---|---|
| `c_agustin_charla` | Conversar con Agustín sobre la ciudad | casa › agustin | 1–3 | T, N | 1 | — | `rel, agustin, 1`<br>`note, agustin_2`<br>`flag, sabandia_invite` | — | Ampliación narrativa |
| | *Agustín habla de Arequipa y menciona la campiña (abre Sabandía).* | | | | | | | | |
| `c_agustin_huaraz` | Contarle a Agustín sobre la familia | casa › agustin | 3–7 | M, T, N | 1 | `done, c_agustin_charla` | `rel, agustin, 1`<br>`note, agustin_3`<br>`memory, huaraz_charla` | — | Ampliación narrativa |
| `c_agustin_confianza` | Una charla tranquila con papá | casa › agustin | 6–7 | M, T, N | 1 | `rel, agustin, 3` | `note, agustin_4`<br>`memory, agustin_confianza`<br>`flag, agustin_close` | — | Ampliación narrativa |
| `c_jair_fotos` | Ayudar a Jair con sus fotos | plaza › jair | 2–4 | T | 1 | — | `rel, jair, 1`<br>`memory, fotos_plaza` | — | Ampliación narrativa |
| | *Decisión: aceptar la cámara prestada de Jair.* | | | | | | | | |
| `c_valentina_dibujo` | Acompañar a Valentina a dibujar | santa_catalina › valentina | 3–3 | M | 1 | — | `rel, valentina, 2`<br>`note, valentina_2`<br>`know, uso_sillar`<br>`memory, dibujo_patios` | c_jair_mirador | Ampliación narrativa |
| | *Excluyente con «Ir con Jair al mirador» (misma mañana).* | | | | | | | | |
| `c_jair_mirador` | Ir con Jair al mirador | sachaca › jair | 3–3 | M | 1 | — | `rel, jair, 2`<br>`note, jair_2`<br>`know, volcanes_arequipa`<br>`memory, mirador_jair`<br>`flag, sabandia_invite` | c_valentina_dibujo | Ampliación narrativa |
| | *Excluyente con «Acompañar a Valentina». Abre Sabandía.* | | | | | | | | |
| `c_valentina_secreto` | Valentina quiere enseñarte algo | plaza › valentina | 4–7 | M, T, N | 1 | `rel, valentina, 3` | `note, valentina_3`<br>`memory, cuaderno_valentina`<br>`rel, valentina, 1` | — | Ampliación narrativa |
| `c_jair_secreto` | Jair te espera en el mirador | sachaca › jair | 4–7 | M, T | 1 | `rel, jair, 3` | `note, jair_3`<br>`memory, jair_miedo`<br>`rel, jair, 1` | — | Ampliación narrativa |
| `c_picanteria_amigos` | Invitar a Valentina y Jair a comer | picanteria › mesa_larga | 3–6 | T, N | 1 | `any, ('rel', 'valentina', 2), ('rel', 'jair', 2)` | `rel, valentina, 1`<br>`rel, jair, 1`<br>`memory, picanteria_amigos` | — | Ampliación narrativa |
| `c_contar_sueno` | Contarles el sueño a tus amigos | plaza › valentina, jair | 6–7 | M, T | 1 | — | `rel, valentina, 1`<br>`rel, jair, 1`<br>`flag, told_dream` | — | Ampliación narrativa |
| | *Diálogo distinto según las preguntas hechas en el sueño.* | | | | | | | | |
| `c_despedida_amigos` | Despedirte de Valentina y Jair | plaza › valentina, jair | 7–7 | M | 1 | — | `memory, despedida_amigos`<br>`flag, said_goodbye` | — | Ampliación narrativa |
| `c_diario_final` | Completar el diario con papá | casa › agustin | 7–7 | M | 1 | — | `memory, diario_final`<br>`flag, diary_complete`<br>`rel, agustin, 1` | — | Ampliación narrativa |

## Categoría `exploration`

| event_id | Título | Lugar › zona | Días | Periodos | Coste | Requisitos | Efectos | Excluye | Origen |
|---|---|---|---|---|---|---|---|---|---|
| `o_casa_ventana` | Mirar el Misti por la ventana | casa › ventana | 1–7 | M, T, N | 0 | — | `flag, seen_misti_window` | — | Ampliación narrativa |
| | *Observación sin coste. El texto cambia con lo aprendido.* | | | | | | | | |
| `x_plaza_recorrido` | Recorrer la Plaza de Armas | plaza › portales | 1–7 | M, T | 1 | — | `know, patrimonio_arequipa`<br>`memory, plaza` | — | Ampliación narrativa |
| `o_plaza_catedral` | Observar la fachada de la catedral | plaza › catedral | 1–7 | M, T, N | 0 | — | `flag, seen_cathedral` | — | Ampliación narrativa |
| `x_plaza_aniversario` | Pasear por la plaza en el aniversario | plaza › fuente | 6–6 | N | 1 | — | `memory, aniversario` | — | Ampliación narrativa |
| | *Ambiente festivo genérico; no se inventa un programa real.* | | | | | | | | |
| `e_picanteria` | Comer en una picantería con papá | picanteria › mesa | 2–7 | T, N | 1 | — | `rel, agustin, 1`<br>`memory, picanteria` | — | Ampliación narrativa |
| | *El plato cambia si es domingo.* | | | | | | | | |

## Categoría `educational`

| event_id | Título | Lugar › zona | Días | Periodos | Coste | Requisitos | Efectos | Excluye | Origen |
|---|---|---|---|---|---|---|---|---|---|
| `c_repaso_amigos` | Repasar lo aprendido con tus amigos | casa › mesa | 4–4 | M | 1 | `done, m_volcano_lesson` | `rel, valentina, 1`<br>`rel, jair, 1`<br>`know, riesgos_volcanicos` | — | Ampliación narrativa |
| | *Compite con las compras (fecha límite: jueves/viernes).* | | | | | | | | |
| `c_azotea_estrellas` | Mirar el cielo desde la azotea | casa › escalera | 2–4 | N | 1 | — | `rel, agustin, 1`<br>`know, monitoreo_volcanico`<br>`item, brujula`<br>`memory, azotea` | — | Ampliación narrativa |
| `e_santa_catalina` | Visitar el monasterio | santa_catalina › cartel | 2–6 | M, T | 1 | — | `know, uso_sillar`<br>`memory, monasterio` | — | Ampliación narrativa |
| `e_sachaca_volcanes` | Reconocer los volcanes desde el mirador | sachaca › panel | 2–7 | M, T | 1 | — | `know, volcanes_arequipa`<br>`memory, mirador` | — | Ampliación narrativa |
| `e_tienda_abrigo` | Buscar abrigo y gorro | tienda › ropa | 2–4 | M, T | 1 | — | `item, abrigo`<br>`item, gorro`<br>`know, condiciones_altura` | — | Mecánica del videojuego |
| | *Fecha límite: día 4.* | | | | | | | | |
| `e_sabandia_molino` | Visitar el Molino de Sabandía | sabandia › molino | 3–7 | M, T | 1 | — | `know, cuidado_entorno`<br>`memory, molino` | — | Ampliación narrativa |
| | *Decisión ambiental: recoger la basura de la acequia.* | | | | | | | | |

## Categoría `optional`

| event_id | Título | Lugar › zona | Días | Periodos | Coste | Requisitos | Efectos | Excluye | Origen |
|---|---|---|---|---|---|---|---|---|---|
| `e_tienda_provisiones` | Comprar agua y comida para la excursión | tienda › frutas | 2–4 | M, T | 1 | — | `item, agua`<br>`item, comida`<br>`flag, bought_supplies` | — | Mecánica del videojuego |
| | *Fecha límite: día 4. Decisión ambiental: botella reutilizable.* | | | | | | | | |
| `o_tienda_mapa` | Comprar un mapa de la zona | tienda › quiosco | 2–4 | M, T | 0 | `not_has, mapa` | `item, mapa` | — | Mecánica del videojuego |
