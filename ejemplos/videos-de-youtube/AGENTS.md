# Vídeos de YouTube

Este proceso saca los vídeos del canal de una clínica de fisioterapia, de la idea a la publicación. Cada vídeo es una carpeta en `videos/`, y cada paso tiene su hoja en `pasos/`.

## Qué hacer con cada encargo

| Si te piden | Haz esto |
|---|---|
| un vídeo nuevo | sigue la hoja de [00 · Encargo](pasos/00_encargo/INSTRUCCIONES.md) y después la del paso 01 |
| seguir con un vídeo | lo que dice «Seguir con un vídeo», aquí debajo |
| un cambio en algo ya hecho | es una revisión: apunta en ese fichero `estado: no aprobado: <lo que pide>` y arréglalo como dice «Seguir con un vídeo» |
| quien lleva el canal aprueba algo en el chat | en ese fichero, `estado: aprobado` y debajo `revisado: <quién>, <fecha>`; si quedaba algo por decidir, añade `; seguimos aunque <lo pendiente>`. Lanza `herramientas/estado.py` y di qué paso toca |
| quien lleva el canal pide un paso con el anterior sin aprobar | su orden lo aprueba: haz lo de la fila de arriba y sigue con ese paso |
| en qué punto va todo | lanza `python3 herramientas/estado.py` (en Windows, `py`) y cuenta lo que diga [ESTADO.md](ESTADO.md) |
| cambiar cómo se hace un paso | cambia su hoja en `pasos/`; los vídeos ya hechos no se tocan. Si añades o quitas un paso, mueve antes los terminados a `videos/_archivo/`, donde el tablero no mira |

## Seguir con un vídeo

En su carpeta, el primer paso que no está en `estado: aprobado` es el que toca:

- **Si no tiene fichero:** haz el paso, con su hoja.
- **Si está `por revisar`:** no lo toques. Di quién lo revisa, según su hoja; si lo revisa otra IA o un script, lanza la revisión.
- **Si está `no aprobado: <por qué>`:** arregla lo que dice ese motivo, y nada más, en el mismo fichero, y déjalo otra vez `por revisar`.

## Los pasos

- [01 · Idea](pasos/01_idea/INSTRUCCIONES.md): el tema convertido en una idea con promesa
- [02 · Guion](pasos/02_guion/INSTRUCCIONES.md): el guion que se lee al grabar
- [03 · Grabación](pasos/03_grabacion/INSTRUCCIONES.md): las tomas
- [04 · Edición](pasos/04_edicion/INSTRUCCIONES.md): el vídeo montado
- [05 · Miniatura](pasos/05_miniatura/INSTRUCCIONES.md): la imagen que se ve antes de entrar
- [06 · Publicación](pasos/06_publicacion/INSTRUCCIONES.md): título, descripción y capítulos

## Reglas

- Un paso cada vez: lee su hoja y solo lo que diga su «Lee», más lo que pida la skill que use.
- Lo que deja cada paso lleva arriba su estado, entre dos líneas `---`: `por revisar`, `aprobado` o `no aprobado: <por qué>`. Quien revisa cambia esa línea en el propio fichero y, si quiere, añade debajo `revisado: <quién>, <fecha>`. El `00_encargo.md` no lleva.
- Cada vez que cambies una línea `estado:`, lanza `herramientas/estado.py`, para que el tablero no se quede viejo.
- Nada pasa al paso siguiente sin `estado: aprobado`, y quien hace un paso no lo aprueba.
- Un paso «a mano» lo hace una persona: di qué toca y espera. Uno «por aprender» se hace con la persona en el chat.
- En las hojas, `{video}` es la carpeta de cada vídeo. Las demás rutas van desde aquí.
- Lo que vale para todos los pasos está en `comun/`.
