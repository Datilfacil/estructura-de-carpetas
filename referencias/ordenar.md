# Ordenar una carpeta que ya existe

Una carpeta que ya se usa tiene cosas que dependen de sus rutas: automatizaciones (Zapier, n8n, un script nocturno), un `CLAUDE.md` que apunta a ficheros concretos, enlaces desde otros documentos. Si se mueve sin mirar, se rompen cosas que no se notan hasta días después.

## 1. Mirar sin tocar

Hasta que la persona diga que sí, no se mueve, se renombra, se borra ni se edita nada de la carpeta. Lo que escribas va en ficheros nuevos.

Haz un inventario en un fichero nuevo, `inventario.md`, junto a la carpeta o dentro. De cada fichero apunta:

- **qué es:** instrucciones (un prompt, un `CLAUDE.md`), material que no cambia (precios, plantillas, la voz), trabajo de una pieza (una propuesta, sus notas), un duplicado o una versión vieja;
- **quién lo usa por su ruta:** busca su nombre en el resto de ficheros, en las automatizaciones que nombre la persona y en los `CLAUDE.md`;
- **qué choca:** dos ficheros que dicen cosas distintas sobre lo mismo (dos listas de precios, dos prompts «buenos»).

## 2. Ver si dentro hay un proceso

Si varias piezas pasan por los mismos pasos (transcripción, notas, propuesta, correo), dentro hay un proceso: propón montarlo con la forma de esta skill, con `pasos/`, `comun/` y una carpeta por pieza. Si es una biblioteca de documentos sin pasos, basta con agruparlos por tipo y un `AGENTS.md` que diga dónde está cada cosa. No todo tiene que ser un proceso.

## 3. Proponer, y esperar

Entrega cuatro cosas:

- **El árbol nuevo**, en un bloque de código pequeño.
- **El mapa de migración:** cada fichero, de dónde a dónde, o «se queda» o «al archivo», con el motivo. Si son muchos, en `mapa-de-migracion.md`.
- **Lo que se puede romper y cómo evitarlo:** la ruta que hay que cambiar en la automatización, o el fichero que se queda donde está porque algo lo lee cada noche.
- **Las preguntas**, todas juntas y tres como mucho. Por ejemplo, qué lista de precios manda o cuál de los dos prompts es el bueno.

Luego espera el sí.

## 4. Mover con red

- Si algo depende de las rutas, ensaya antes en una copia (`ensayo/`) y comprueba que todo sigue funcionando.
- Mueve en el orden del mapa y cambia las referencias a la vez.
- Si ha quedado un proceso, a cada pieza que ya existía créale su `00_encargo.md` con lo que se sepa de ella, ponle a lo que ya tiene el nombre de su paso, según el mapa, y escribe `estado: aprobado` en lo que ya está hecho y dado por bueno. Sin eso, el tablero no la ve.
- Lo viejo que vale como historia va a `_archivo/`. Lo que hay que quitar va a la papelera, nunca se borra del todo.
- Los nombres de la persona se respetan: sus carpetas con mayúsculas o espacios no se renombran sin preguntarle.

## 5. Comprobar

- Si ha quedado un proceso, lanza `comprobar.py` y `estado.py`.
- Haz la prueba del recién llegado.
- Comprueba que las automatizaciones siguen encontrando sus ficheros.
