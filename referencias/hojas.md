# Cómo escribir una hoja de paso

La hoja (`pasos/NN_nombre/INSTRUCCIONES.md`) es, junto con `AGENTS.md` y lo que ella misma manda leer, lo único que lee la IA cuando hace un paso. Si la hoja es buena, el paso sale bien con cualquier IA y con cualquier pieza.

## La forma

```markdown
---
como: skill guion-de-youtube
---

# 02 · Guion

Convierte la idea aprobada en el guion que se lee al grabar.

## Lee
- `{video}/01_idea.md`
- `comun/voz.md`

No leas: otros vídeos ni las hojas de otros pasos.

## Haz
1. Si algo de lo que lees del vídeo no está en `estado: aprobado` (menos `00_encargo.md`, que no lleva), para y dilo.
2. Escribe el guion con la skill `guion-de-youtube`.
3. Que no pase de ocho minutos leído en voz alta.

## Deja
`{video}/02_guion.md`, con `estado: por revisar` arriba.

## Revisa
Quien graba lo lee en voz alta. Si vale, cambia arriba a `estado: aprobado`. Si no, a `estado: no aprobado: <qué falla>`, y se rehace en el mismo fichero, que vuelve a `por revisar`.
```

- **Arriba, `como:`** dice de qué tipo es el paso: `skill <nombre>`, `instrucciones`, `a mano` o `por aprender`.
- **El título** lleva el número y el nombre del paso, y debajo va una frase con lo único que hace.
- **Los cuatro apartados** van siempre, con esos nombres: Lee, Haz, Deja y Revisa. `comprobar.py` los busca.

## Las rutas

- `{video}` es la carpeta de la pieza que se está haciendo. En las plantillas se llama `{pieza}`, y cada proceso la cambia por su palabra (`{video}`, `{propuesta}`, `{informe}`), en minúsculas y sin tildes. Es la misma en `AGENTS.md` y en todas las hojas.
- Todas las demás rutas van desde la raíz del proceso, como `comun/voz.md` o `pasos/06_publicacion/plantilla-descripcion.md`. Así no hay `../` que contar.
- Un paso solo lee lo que dejan los pasos de antes, nunca los de después.
- Las rutas van entre acentos graves (`` `así` ``) y no como enlaces: es como las encuentra `comprobar.py`, y un enlace se leería desde la carpeta de la hoja, no desde la raíz.

## Los cuatro tipos de paso

**skill.** El «Haz» nombra la skill y dice con qué la alimenta. Las reglas de la tarea no se copian aquí, porque viven en la skill. *Por qué:* dos copias de las mismas reglas acaban diciendo cosas distintas, y nadie sabe cuál manda.

**instrucciones.** El «Haz» lleva el proceso entero, numerado y corto. Si pasa de unas diez líneas, o cada vez se le añade algo, es una skill que está pidiendo nacer: apréndela en un chat y guárdala.

**a mano.** Lo hace una persona. El «Haz» dice qué tiene que hacer y qué tiene que entregar, y el «Deja» dice qué fichero queda para el paso siguiente. Si la persona entrega vídeos o fotos, se guardan en `{pieza}/NN_nombre/` y la nota `{pieza}/NN_nombre.md` dice qué hay y dónde. Cuando una pieza llega aquí, la IA le dice a la persona lo que toca y espera.

**por aprender.** El «Haz» dice que el paso todavía no se sabe hacer con IA y que, hasta entonces, se hace en el chat con quien lleve el proceso, nunca por cuenta de la IA, apuntando qué se elige y por qué. Cuando quien lleva el proceso diga que ya sale bien (suelen bastar dos o tres veces), se guarda como skill o como instrucciones y se cambia `como:`. Cómo se hace está en `aprender-una-tarea.md`.

## Lo que deja: la línea de estado

Todo lo que deja un paso lleva arriba su estado:

```markdown
---
estado: por revisar
---
```

| Estado | Qué quiere decir |
|---|---|
| `por revisar` | Está hecho, pero nadie lo ha revisado. |
| `aprobado` | Lo ha revisado quien dice la hoja, y el paso siguiente puede empezar. |
| `no aprobado: <por qué>` | Hay que rehacerlo en el mismo fichero, que vuelve a `por revisar`. El porqué es concreto: «el gancho tarda 40 segundos», no «flojo». |

Se puede añadir una línea `revisado: <quién>, <fecha>`. Si alguien decide seguir aunque el revisor dijera que no, se pone `aprobado` y se añade al final de esa línea el motivo: `revisado: Marta, 13-12-2026; seguimos aunque falta el dato de enero`. Así queda escrito por qué se siguió.

El `00_encargo.md` de cada pieza no lleva estado, porque son las palabras de quien lo pide.

## La revisión

La hace siempre alguien distinto de quien hizo el paso:

- **Una persona:** lo normal en lo creativo (un guion, una miniatura) y en lo que sale de casa (un correo a un cliente).
- **Otra IA en una conversación nueva:** sirve para comprobar algo contra unas reglas, como largos, datos o el formato. Recibe solo la hoja, lo que se dejó y las reglas, y escribe el estado. Si la IA puede lanzar subagentes, es uno de ellos.
- **Un script:** para lo mecánico, como sumas, número de caracteres o campos obligatorios.

Si trabajas solo, lo que hace la IA lo revisas tú, y lo que haces tú a mano lo revisa otra IA en una conversación nueva o un script.

Lo que sale de casa (un correo, una publicación, un pago) lo manda siempre una persona: la hoja lo prepara y dice «no lo envíes».

## Lo justo

- La línea «No leas:» dice lo que sobra en ese paso aunque parezca útil: otras piezas, las hojas de otros pasos o `comun/` entero.
- Entre `AGENTS.md`, la hoja y lo fijo que lee, menos de unas 5.000 palabras. `comprobar.py` avisa si se pasa.
- El material que usa un solo paso (un ejemplo bueno, una plantilla) va en la carpeta de ese paso. El que usan varios, en `comun/`.

## Si un paso trabaja con fuentes

Si un paso trabaja con transcripciones, artículos o entrevistas, lo que va entre comillas es literal y dice de dónde sale: el fichero y el minuto, o la página. Lo que se cuenta con otras palabras va sin comillas, y un dato que no sale de ninguna fuente se marca «sin comprobar». *Por qué:* una vez en el guion, una frase inventada parece igual de cierta que una real.

## Errores que se ven mucho

- Una revisión que dice «revisar» sin decir quién. Así no la hace nadie.
- Copiar en la hoja las reglas de una skill.
- Un paso que lee el borrador del paso anterior en vez de lo aprobado.
- Hojas copiadas dentro de cada pieza. Cuando cambias una, las demás se quedan viejas.
- Un «Haz» que crece cada semana: es una skill que está pidiendo nacer.
