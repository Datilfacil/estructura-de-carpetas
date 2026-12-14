---
como: [skill nombre-de-la-skill, instrucciones, a mano o por aprender]
---

# [NN] · [Nombre del paso]

[Lo único que hace este paso, en una frase.]

## Lee
- `{pieza}/[NN-1]_[paso-anterior].md`
- `comun/[lo-que-haga-falta].md`

No leas: [lo que sobra en este paso aunque parezca útil, como otras piezas o las hojas de otros pasos].

## Haz
1. Si algo de lo que lees de la pieza no está en `estado: aprobado` (menos `00_encargo.md`, que no lleva), para y dilo.
2. [Con la skill `nombre`, o el proceso en pasos numerados y cortos. Si es «a mano», qué hace la persona y qué entrega. Si es «por aprender», que no se hace por cuenta de la IA: se hace en el chat con la persona y se apunta qué se elige y por qué.]

## Deja
`{pieza}/[NN]_[nombre].md`, con `estado: por revisar` arriba.

## Revisa
[Quién lo revisa (una persona, un script u otra IA en una conversación nueva, nunca quien lo hizo) y qué mira.] Si vale, `estado: aprobado`. Si no, `estado: no aprobado: <qué falla>`, y se rehace en el mismo fichero, que vuelve a `por revisar`.
