# Desarrollo sandbox (versión 1) — archivado el 13/11/2026

Contiene la primera versión del juego: 7 días con mañana/tarde/noche, mapa de
exploración libre, panorámicas con zonas clicables, 25 actividades opcionales,
relaciones, mochila como recurso, eventos con requisitos y pruebas automáticas.

Se sustituyó por la versión de **7 capítulos con minijuegos**. Este código NO se
carga en el juego porque está fuera de `game/`.

## Cómo restaurarlo
1. Mover (o copiar) `archive/sandbox_v1/game/{core,data,story,screens}` a `game/`.
2. Sustituir `game/screens.rpy` y `game/minimal_ui.rpy` por las copias de esta carpeta.
3. Quitar de `game/` las carpetas de la versión por capítulos (`chapters`, `minigames`)
   para evitar labels duplicados (p. ej. `start`).
4. Documentación y resultados de pruebas: `archive/sandbox_v1/docs` y `tests`.

Las imágenes (`game/images/`) y fuentes son compartidas por ambas versiones.
