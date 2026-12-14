---
name: estructura-de-carpetas
description: Monta procesos largos para que la IA los haga paso a paso, como idear, escribir, grabar, editar y publicar un vídeo de YouTube, sacar una propuesta tras cada reunión o el informe de cada cliente. Cada paso es una carpeta con su hoja (qué lee, qué hace, qué deja y quién lo revisa) que usa una skill o unas instrucciones cortas. Cada vídeo, cliente o propuesta tiene su carpeta con lo que sale de cada paso, y un tablero dice en qué punto va cada uno. Deja claro que cada tarea se aprende antes en un chat y se guarda como skill, y que la estructura solo las encadena. También ordena para la IA una carpeta que ya existe, sin mover nada sin permiso. Úsala siempre que pida una estructura de carpetas, «monta el proceso de…», encadenar u organizar varias skills, un flujo de trabajo de varios pasos con IA, «estructura esto», «ordena esta carpeta para la IA» o «ICM esto», aunque no diga «skill». No es para una sola tarea (eso es una skill) ni para el orden de las ideas de un guion.
---

# Procesos largos en carpetas

Esta skill monta procesos largos para que la IA los haga paso a paso y para que una persona vea en todo momento en qué punto va cada cosa. El ejemplo de referencia es un vídeo de YouTube: idea, guion, grabación, edición, miniatura y publicación. Sirve igual para una propuesta después de cada reunión o para el informe mensual de cada cliente.

**Qué hace falta:** una IA que lea y escriba en una carpeta de tu ordenador, como Claude Code o Cowork. Una vez montado, el proceso lo puede seguir cualquier IA que lea `AGENTS.md`.

**Si existe `referencias/casa.md`, léelo antes de nada.** Son las reglas de casa de quien usa la skill, y mandan sobre lo de aquí. Es privado: no va en ninguna copia que se comparta.

## La idea, en una frase

**Primero se aprende a hacer cada tarea con la IA, en un chat, y se guarda como skill o como unas instrucciones cortas. Después, las tareas se encadenan en una estructura de carpetas.** Esta skill hace lo segundo y explica lo primero a quien no lo tenga.

1. **Aprender la tarea.** En un chat y con un caso real, se corrige hasta que sale bien. Lo hace la persona, porque el criterio de qué está bien es suyo.
2. **Guardarla.** Si es grande, como skill. Si cabe en unas líneas, como instrucciones en la hoja de su paso.
3. **Encadenarla.** Cada tarea pasa a ser un paso del proceso, con su hoja, lo que deja y su revisión. Esto es lo que monta esta skill.

*Por qué en este orden:* una estructura no enseña a hacer nada, solo ordena lo que ya se sabe hacer. Si se monta antes de tiempo, se llena de instrucciones inventadas que la IA sigue al pie de la letra, y todos los pasos salen mal a la vez.

## Cuándo sí y cuándo no

- **Una sola tarea** (un guion, un anuncio, un correo): es una skill, no carpetas. Dilo, no montes nada y ofrécele el camino de `referencias/aprender-una-tarea.md` para convertirla en skill.
- **Varias tareas en orden, con revisión entre ellas y que se repiten** (cada vídeo, cada propuesta, cada informe): esto.
- **Algo que se hace una vez:** basta con un chat.
- **Pasos que tienen que ir solos, sin que nadie revise, o que eligen por su cuenta qué camino seguir:** eso es programar una automatización, no un proceso en carpetas.

## Cómo queda un proceso

```
videos-de-youtube/
├─ AGENTS.md          qué es y qué hacer con cada encargo
├─ CLAUDE.md          @AGENTS.md
├─ ESTADO.md          el tablero: en qué paso va cada vídeo (lo escribe estado.py)
├─ pasos/             la receta, escrita una vez
│  ├─ 00_encargo/     INSTRUCCIONES.md: cómo se abre un vídeo nuevo
│  ├─ 01_idea/        INSTRUCCIONES.md
│  ├─ 02_guion/       INSTRUCCIONES.md: usa la skill guion-de-youtube
│  ├─ 03_grabacion/   INSTRUCCIONES.md: lo hace una persona
│  ├─ 04_edicion/
│  ├─ 05_miniatura/   INSTRUCCIONES.md: por aprender
│  └─ 06_publicacion/
├─ comun/             lo que vale para todos los pasos: la voz, el canal
├─ videos/            una carpeta por vídeo
│  └─ 2026-12-13-espalda-trabajo-sentado/
│     ├─ 00_encargo.md
│     ├─ 01_idea.md   estado: aprobado
│     └─ 02_guion.md  estado: por revisar
└─ herramientas/      estado.py y comprobar.py
```

A cada vídeo, propuesta o informe lo llamamos **pieza**, y al `INSTRUCCIONES.md` de cada paso, su **hoja**. El ejemplo entero, con dos vídeos a medias, está en `ejemplos/videos-de-youtube/`; la skill `guion-de-youtube` es un nombre de ejemplo.

## Las reglas, y su porqué

1. **Un paso, una carpeta, una hoja.** Cada paso es una carpeta en `pasos/` con su `INSTRUCCIONES.md`, y hace una sola cosa. *Por qué:* un paso que hace dos cosas obliga a la IA a cargar las dos y las mezcla, y si sale mal, no se sabe cuál de las dos falló.
2. **Cada hoja dice cómo se hace el paso:** con una skill, con unas instrucciones cortas, a mano o «por aprender». *Por qué:* el saber hacer de cada tarea vive en su skill o en su hoja. La estructura pone el orden, lo que pasa de un paso a otro y la revisión.
3. **Lee, haz, deja y revisa.** Toda hoja tiene esos cuatro apartados: qué leer, qué hacer, qué dejar y quién lo revisa. *Por qué:* son las cuatro preguntas que se hace cualquiera que llega nuevo a un paso, sea persona o IA.
4. **Lo que deja un paso se llama como el paso.** El paso `02_guion` deja `02_guion.md` en la carpeta de cada vídeo, y es ese fichero el que lee el paso siguiente. *Por qué:* abriendo la carpeta de un vídeo se ve qué pasos tiene hechos, y nadie tiene que acordarse de nombres.
5. **Quien hace un paso no lo aprueba.** Lo aprueba una persona, un script u otra IA en una conversación nueva, y lo apunta arriba del fichero: `estado: aprobado`, o `estado: no aprobado: <por qué>`. Nada pasa al paso siguiente sin `aprobado`. *Por qué:* nadie ve sus propios fallos, y un fallo cazado en su paso se arregla en un minuto, mientras que en el siguiente se multiplica.
6. **La receta se escribe una vez; cada vídeo va en su carpeta.** Las hojas y lo común no se copian en cada vídeo. *Por qué:* si mejoras un paso, mejora para todos los vídeos que vengan, y puedes llevar varios a la vez, cada uno en su paso.
7. **Cada paso lee lo justo:** `AGENTS.md`, su hoja y lo que diga su «Lee», nunca la carpeta entera. Entre todo, menos de unas 5.000 palabras. *Por qué:* la IA acierta más cuando lee poco y lo que toca.
8. **`AGENTS.md` es corto: menos de 60 líneas.** Dice qué es el proceso y qué hacer con cada encargo; lo demás está en las hojas y en `comun/`. `CLAUDE.md` solo dice `@AGENTS.md`. *Por qué:* es lo primero que lee la IA cada vez, y si engorda, todo lo demás se lee peor. Muchas herramientas de IA (Codex, Cursor, Copilot…) leen `AGENTS.md`, y Claude lee `CLAUDE.md`, que lo trae.
9. **El estado está en los ficheros.** El tablero, `ESTADO.md`, lo escribe `herramientas/estado.py` a partir de esas líneas, y nunca se escribe a mano. *Por qué:* «¿en qué punto va?» se contesta mirando, sin fiarse de la memoria de nadie.

## Cómo se monta

### 1. Entender el proceso

Pregunta lo justo: tres cosas como mucho, y todas en el mismo mensaje.

- Qué sale al final (un vídeo publicado, una propuesta enviada) y cuál es la pieza que se repite (cada vídeo, cada cliente).
- Qué pasos tiene, en orden. Si no lo tiene claro, propón tú la lista.
- Quién revisa.

Si con lo que ya ha dicho basta, no preguntes: escribe en la propuesta lo que supones.

### 2. Repasar cómo se hace hoy cada paso

Cada paso es de uno de estos cuatro tipos:

- **skill:** ya tiene una skill que lo hace. Apunta su nombre exacto.
- **instrucciones:** es corto y lo tiene claro. Cabe en unas diez líneas de «Haz».
- **a mano:** lo hace una persona, como grabar o dar el visto bueno a un precio. La hoja dice qué tiene que dejar y cómo se comprueba.
- **por aprender:** todavía no lo sabe hacer con IA, o no le gusta cómo sale.

**Los pasos «por aprender» explícaselos claro.** Ese saber hacer no lo pone la estructura: lo aprende la persona en un chat, con un caso real, y lo guarda como skill o como instrucciones. Dale el camino en cuatro o cinco líneas, sacado de `referencias/aprender-una-tarea.md`. Mientras tanto, el paso se queda «por aprender»: con cada pieza, se hace en el chat con la persona, nunca por cuenta de la IA. El primer vídeo que pase por ese paso es su primer chat de aprendizaje.

No inventes las instrucciones de un paso que nadie sabe hacer todavía: escribirías un método que nadie ha probado, y la IA lo seguiría como si fuera bueno.

Si no sabes cómo se hace hoy un paso y no puedes preguntarlo: si depende del criterio de la persona (qué idea vale, cómo se le escribe a un cliente), déjalo «por aprender»; si es mecánico (rellenar una plantilla, apuntar dónde está algo), escribe unas instrucciones mínimas. Dilo en la propuesta.

### 3. Proponer el árbol y esperar el sí

Enséñalo en un bloque de código pequeño, con una línea por carpeta: qué hace cada paso y de qué tipo es. Di dónde lo vas a crear. Monta cuando diga que sí.

### 4. Montarlo

- Copia las plantillas de `plantillas/`: `AGENTS.md` a la raíz, `paso-00_encargo.md` como hoja de `pasos/00_encargo/` y `paso.md` como hoja de cada paso. Rellena todos los huecos `[…]`. Cómo escribir una hoja buena está en `referencias/hojas.md`.
- En las plantillas, la carpeta de cada pieza se llama `{pieza}`. Cámbialo por la palabra del proceso (`{video}`, `{propuesta}`, `{informe}`), en minúsculas y sin tildes, en `AGENTS.md` y en todas las hojas.
- Crea `CLAUDE.md` con una sola línea: `@AGENTS.md`.
- Crea `comun/` con lo que vale para todos los pasos (la voz, la marca, el formato), pero solo con lo que ya tenga. Lo que falte, apúntalo y díselo.
- Crea vacía la carpeta de las piezas (`videos/`, `propuestas/`…).
- Copia `scripts/estado.py` y `scripts/comprobar.py` a `herramientas/`.

### 5. Comprobarlo

1. Lanza `python3 herramientas/comprobar.py` hasta que no dé problemas.
2. Lanza `python3 herramientas/estado.py`, que escribe el primer `ESTADO.md`.
3. **La prueba del recién llegado:** una IA sin memoria de esta conversación abre la carpeta y, con tres lecturas como mucho, sabe qué es, qué paso toca en cada pieza y qué tiene que leer. Si puedes, lánzala como subagente. Si no, recórrelo tú leyendo solo lo que leería ella. Lo que no encuentre se arregla en `AGENTS.md` o en la hoja.

### 6. Enseñarle a usarlo

Díselo con sus palabras:

- «Empieza un vídeo sobre…»: la IA abre su carpeta con `00_encargo.md` y hace el paso 01.
- «Sigue con el vídeo de…»: va al primer paso sin aprobar. Lo hace, lo rehace si volvió con «no aprobado» o dice quién tiene que revisarlo.
- «¿En qué punto va todo?»: lanza `estado.py` y lo cuenta.

Y dile por dónde empezar: si hay pasos «por aprender», por el primero de ellos, con la pieza de esta semana.

Cuando un vídeo llega a un paso «a mano», la IA dice qué hay que hacer y espera. Cuando llega a uno «por aprender», ofrece hacerlo juntos en el chat.

## Si ya hay una carpeta hecha

Si la persona trae una carpeta que ya usa (un lío de documentos, un proceso a medias), no se monta de cero: se ordena. Lee `referencias/ordenar.md`. Lo principal es no mover, renombrar ni borrar nada sin su sí, y mirar antes qué depende de esas rutas.

## Herramientas

Se copian a `herramientas/` del proceso y se lanzan con `python3` (en Windows, `py`). Si la IA no puede lanzar programas, que mire la línea `estado:` de cada fichero y cuente en el chat en qué punto va cada pieza; `ESTADO.md` se queda como está hasta que alguien lance `estado.py`.

| Script | Qué hace |
|---|---|
| `comprobar.py` | Repasa la estructura: que cada hoja tenga sus cuatro apartados y ningún hueco sin rellenar, que los pasos vayan numerados sin saltos, que ningún paso lea lo que deja uno posterior, que exista todo lo que se lee y que cada fichero de las piezas lleve su `estado:`. |
| `estado.py` | Escribe el tablero, `ESTADO.md`: qué paso toca en cada pieza, cuáles esperan revisión y qué pasos están por aprender. |

## Para no pasarse

- Si solo lo has hecho una o dos veces, todavía no toca: espera a hacerlo unas cuantas veces más y a saber qué pasos tiene.
- Cinco o seis pasos suelen bastar. Si salen quince, varios son tareas de un mismo paso.
- Lo que ya hace una skill no se copia en la hoja: se nombra la skill y basta.
- Las hojas no se copian en cada pieza.

## Referencias

- `referencias/hojas.md`: cómo escribir una hoja buena, con un ejemplo de cada tipo de paso y cómo se revisa.
- `referencias/aprender-una-tarea.md`: cómo aprender una tarea en un chat y guardarla como skill. Sirve para explicárselo a la persona dueña del proceso.
- `referencias/ordenar.md`: cómo ordenar una carpeta que ya existe.
- `referencias/casa.md`, si existe: las reglas de casa de quien usa la skill.

---

*De dónde viene:* la idea de dar el trabajo a la IA en carpetas que dicen qué leer en cada paso la propusieron Van Clief y McDermott con su método ICM. Este procedimiento es de Castello Consulting: está pensado para procesos largos, con una carpeta por pieza, la revisión apuntada en cada fichero y las tareas aprendidas antes en un chat.
