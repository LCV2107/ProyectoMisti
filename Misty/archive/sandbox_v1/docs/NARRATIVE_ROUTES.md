# Mapa de rutas narrativas (Etapa 1)

```
DÍA 1  Llegada ──► [libre: Casa · Plaza] ──► Primera cena (anuncio de la excursión)
DÍA 2  Valentina y Jair ─ decisión: ¿con quién hablas primero? (+1 relación)
         └► se abren Santa Catalina, Sachaca, Mercado y Picantería
       [libre ×2]
DÍA 3  [libre] ─ EXCLUYENTES: dibujar con Valentina (Santa Catalina)  ⟷  mirador con Jair (Sachaca)
       ¿Qué es un volcán? ─ pregunta final (correcta: +1 Agustín) · el diálogo reconoce lo visitado
       [libre]
DÍA 4  [libre] ─ FECHA LÍMITE: compras del mercado · repaso con amigos (compiten por la misma mañana)
       Planificación ─ Valentina trae un mapa si su confianza es ≥ 2 · el diálogo reconoce lo aprendido
       Mochila ─ preparación «completa» o «parcial» (Agustín completa lo que falte)
DÍA 5  Excursión ─ elige 2 de: observar / foto (necesita cámara) / recoger basura
                 ─ seguridad: quedarse con el grupo / adelantarse (Agustín lo detiene)
       Descenso ─ «bien» si la preparación fue completa o conoce la altura; si no, «mareo» leve
       Sueño ─ elige 3 de 4 preguntas (historia, estructura, peligros, contaminación); se guarda el orden
                └► mensaje central fijo
DÍA 6  Al despertar ─ diálogo según la PRIMERA pregunta · abre Sabandía
       [libre ×2] ─ aniversario (noche) · contar el sueño (diálogo según las preguntas hechas)
DÍA 7  [libre] ─ despedirse de los amigos · completar el diario · escenas por confianza
       Despedida ─ EPÍLOGO VARIABLE ──► regreso a Huaraz (siempre)
```

## Puntos de convergencia

Todas las ramas convergen en los 11 eventos principales. Ninguna decisión opcional puede impedirlos: el calendario los lanza en su periodo y las invariantes lo verifican en cada turno.

## Variaciones del epílogo (`compute_ending()` en `story/ending.rpy`)

| Eje | Valores | Condición |
|---|---|---|
| Amigos en el terminal | ambos / valentina / jair / mensaje | Confianza ≥ 3 |
| Lo aprendido | amplio / medio / básico | ≥ 8 / ≥ 5 / < 5 conocimientos |
| Ambiente | comprometido / algo / ninguno | ≥ 2 / 1 / 0 acciones ambientales |
| Foto del Misti | sí / no | Cámara de Jair + elegir la foto |
| Agustín | cercano / normal | Escena de confianza (relación ≥ 3) |
| Reflexión final | según la primera pregunta del sueño | `dream_order[0]` |

## Escenas que reconocen decisiones anteriores

| Escena | Reacciona a |
|---|---|
| Primera cena | Haber recorrido la plaza |
| Lección de volcanes | Santa Catalina o el mirador visitados |
| Planificación | Conocer la altura o los riesgos; confianza con Valentina |
| Mochila | Objetos conseguidos, cámara, brújula |
| Excursión | Brújula, mapa, altura, partes del volcán, cámara |
| Sueño (pregunta de contaminación) | Haber recogido basura en el Misti |
| Al despertar / contar el sueño / epílogo | Preguntas y orden del sueño |
| Secreto de Jair | Conocer los riesgos o la vigilancia volcánica |
| Picantería | Si es domingo (adobo) |

## Hallazgos de equilibrio (recorridos automáticos, ver TEST_REPORT.md)

Siguiendo la recomendación de evaluar las decisiones por separado de los sistemas:

1. **La preparación «completa» no apareció en ningún recorrido.** Exige dos compras distintas (2 periodos) entre los días 2 y 4, que compiten con el repaso y las escenas de personajes. Es intencionado, pero quizá demasiado exigente: valorar unir las compras o adelantar alguna pista.
2. **El conocimiento «amplio» (≥ 8) no se alcanzó** (máximo observado: 7). Es alcanzable si el jugador lo busca a propósito (unos 5 periodos), pero un jugador que explora al azar no llega.
3. **La foto del Misti tiene una ventana muy estrecha:** la cámara solo se consigue el miércoles por la tarde. Conviene ampliarla.
4. **«Recoger basura» en la excursión aparece casi siempre**, porque solo hay 2 o 3 opciones y se eligen 2. Para que la decisión ambiental tenga peso, quizá conviene que cueste algo (perderse la foto u observar).
5. **Las relaciones suben con facilidad** con la política «personajes» (5/5). El umbral de 3 para el epílogo «ambos» puede ser bajo.

## Siguiente prioridad: matriz completa de ramificaciones

El siguiente documento clave es una matriz completa de los siete días con, para cada decisión:

- opciones y requisitos;
- qué desbloquea y qué excluye;
- en qué escenas posteriores se reconoce (lectura de `decisions`, `flags`, `knowledge`);
- objetivo de diseño: qué hace que explorar sea más atractivo que avanzar diálogos.

El catálogo actual (`docs/EVENT_CATALOG.md`, generado desde el código) es la base de esa matriz.
