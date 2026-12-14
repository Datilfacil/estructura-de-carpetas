# [Nombre del proceso]

[Qué produce, en una frase.] Cada [pieza] es una carpeta en `[piezas]/`, y cada paso tiene su hoja en `pasos/`.

## Qué hacer con cada encargo

| Si te piden | Haz esto |
|---|---|
| [una pieza nueva] | sigue la hoja de [00 · Encargo](pasos/00_encargo/INSTRUCCIONES.md) y después la del paso 01 |
| seguir con [una pieza] | lo que dice «Seguir con [una pieza]», aquí debajo |
| un cambio en algo ya hecho | es una revisión: apunta en ese fichero `estado: no aprobado: <lo que pide>` y arréglalo como dice «Seguir con [una pieza]» |
| [quien revisa] aprueba algo en el chat | en ese fichero, `estado: aprobado` y debajo `revisado: <quién>, <fecha>`; si quedaba algo por decidir, añade `; seguimos aunque <lo pendiente>`. Lanza `herramientas/estado.py` y di qué paso toca |
| [quien revisa] pide un paso con el anterior sin aprobar | su orden lo aprueba: haz lo de la fila de arriba y sigue con ese paso |
| en qué punto va todo | lanza `python3 herramientas/estado.py` (en Windows, `py`) y cuenta lo que diga [ESTADO.md](ESTADO.md) |
| cambiar cómo se hace un paso | cambia su hoja en `pasos/`; las piezas ya hechas no se tocan. Si añades o quitas un paso, mueve antes las terminadas a `[piezas]/_archivo/`, donde el tablero no mira |

## Seguir con [una pieza]

En su carpeta, el primer paso que no está en `estado: aprobado` es el que toca:

- **Si no tiene fichero:** haz el paso, con su hoja.
- **Si está `por revisar`:** no lo toques. Di quién lo revisa, según su hoja; si lo revisa otra IA o un script, lanza la revisión.
- **Si está `no aprobado: <por qué>`:** arregla lo que dice ese motivo, y nada más, en el mismo fichero, y déjalo otra vez `por revisar`.

## Los pasos

- [01 · Nombre del paso](pasos/01_nombre-del-paso/INSTRUCCIONES.md): [qué hace, en pocas palabras]
- [02 · Nombre del paso](pasos/02_nombre-del-paso/INSTRUCCIONES.md): [qué hace, en pocas palabras]

## Reglas

- Un paso cada vez: lee su hoja y solo lo que diga su «Lee», más lo que pida la skill que use.
- Lo que deja cada paso lleva arriba su estado, entre dos líneas `---`: `por revisar`, `aprobado` o `no aprobado: <por qué>`. Quien revisa cambia esa línea en el propio fichero y, si quiere, añade debajo `revisado: <quién>, <fecha>`. El `00_encargo.md` no lleva.
- Cada vez que cambies una línea `estado:`, lanza `herramientas/estado.py`, para que el tablero no se quede viejo.
- Nada pasa al paso siguiente sin `estado: aprobado`, y quien hace un paso no lo aprueba.
- Un paso «a mano» lo hace una persona: di qué toca y espera. Uno «por aprender» se hace con la persona en el chat.
- En las hojas, `{pieza}` es la carpeta de cada [pieza]. Las demás rutas van desde aquí.
- Lo que vale para todos los pasos está en `comun/`.
