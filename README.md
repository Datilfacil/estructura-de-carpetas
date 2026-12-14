# Estructura de carpetas

Una skill para Claude que monta procesos largos en carpetas, para que la IA los haga paso a paso y tú veas en qué punto va cada cosa.

El ejemplo es un vídeo de YouTube: idea, guion, grabación, edición, miniatura y publicación. Sirve igual para la propuesta que sale de cada reunión o para el informe de cada cliente.

## Cómo funciona

1. **Primero aprendes cada tarea con la IA, en un chat,** y la guardas como skill o como unas instrucciones cortas.
2. **Después, esta skill las encadena en carpetas:** una por paso, con una hoja que dice qué leer, qué hacer, qué dejar y quién lo revisa.
3. **Cada vídeo, cliente o propuesta tiene su carpeta** con lo que sale de cada paso, y un tablero, `ESTADO.md`, dice en qué paso va cada uno.

Lo que todavía no sabes hacer con IA no se inventa: queda «por aprender» y se hace contigo en el chat. Y nada pasa al paso siguiente sin revisarse.

## Instalarla

Hace falta una IA que lea y escriba en una carpeta de tu ordenador, como Claude Code o Cowork.

**En Claude Code:**

```bash
git clone https://github.com/Datilfacil/estructura-de-carpetas ~/.claude/skills/estructura-de-carpetas
```

**En la app de escritorio de Claude (Cowork):** descarga [estructura-de-carpetas.zip](https://github.com/Datilfacil/estructura-de-carpetas/releases/latest/download/estructura-de-carpetas.zip) y súbelo en el apartado de skills de los ajustes.

## Usarla

Dile a Claude «monta el proceso de…» o «estructura esto». Te pregunta lo justo, te propone las carpetas y las monta cuando le digas que sí. A partir de ahí:

- «Empieza un vídeo sobre…»
- «Sigue con el vídeo de…»
- «¿En qué punto va todo?»

También ordena una carpeta que ya tengas, sin mover nada sin tu permiso.

## Qué trae

- `SKILL.md`: el método y sus reglas, con el porqué de cada una.
- `plantillas/`: el `AGENTS.md` y las hojas que se copian a cada proceso.
- `referencias/`: cómo escribir una hoja, cómo aprender una tarea en un chat y cómo ordenar una carpeta que ya existe.
- `scripts/`: `estado.py`, que escribe el tablero, y `comprobar.py`, que repasa la estructura.
- `ejemplos/videos-de-youtube/`: un canal inventado con dos vídeos a medias.

Si añades `referencias/casa.md` con tus propias reglas, la skill lo lee antes que nada y mandan sobre las suyas.

## De dónde viene

La idea de darle el trabajo a la IA en carpetas que dicen qué leer en cada paso viene del método ICM de Van Clief y McDermott ([icm-architect](https://github.com/RinDig/icm-architect)). Este procedimiento, pensado para procesos largos, es de [Castello Consulting](https://castello.consulting).

Licencia MIT: puedes usarla, cambiarla y compartirla, siempre que mantengas el aviso de `LICENSE`.
