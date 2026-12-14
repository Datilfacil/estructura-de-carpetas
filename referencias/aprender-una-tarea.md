# Aprender una tarea en un chat y guardarla

Una estructura de carpetas no enseña a hacer nada: encadena tareas que ya se saben hacer. Este es el camino para que una tarea llegue a saberse hacer. Explícaselo así a la persona dueña del proceso, con sus palabras y con su paso concreto, en cuatro o cinco líneas.

## El camino

1. **Un chat para una tarea.** No para el proceso entero: solo para «escribir el guion» o solo para «hacer la miniatura».
2. **Un caso real.** El vídeo de esta semana, no uno inventado, con lo que haga falta: ejemplos que te gusten, tu forma de hablar, el formato.
3. **Corregir diciendo por qué.** «Más corto» enseña poco. «Más corto, porque a los veinte segundos la gente se va» enseña la regla. El porqué es lo que se guarda.
4. **Repetir con otro caso.** Cuando sale bien a la primera dos o tres veces seguidas, la tarea está aprendida.
5. **Guardarla.**
   - Si cabe en unas diez líneas, esas líneas son el «Haz» de la hoja del paso, con `como: instrucciones`.
   - Si no, en ese mismo chat se pide: «convierte lo que hemos hecho en una skill, con el proceso, cada regla con su porqué y un ejemplo bueno». Claude tiene una skill que lo hace, `skill-creator`. Con Claude Code, la skill nueva se guarda en `~/.claude/skills/<nombre>/`. Si no, se sube en la sección de skills de los ajustes de Claude; en ese caso `comprobar.py` no la ve y avisa de que no la encuentra, y no pasa nada.
6. **Probarla con un caso nuevo** antes de meterla en el proceso. Si falla, se vuelve al punto 3.
7. **Apuntarla en su paso:** en la hoja va `como: skill <nombre>` arriba, y en el «Haz», «con la skill `<nombre>`».

## Por qué lo hace la persona y no la IA sola

El criterio de qué está bien es de quien sabe del tema. La IA puede proponer, pero si se inventa el criterio, la estructura repite el mismo error en cada pieza, y con buena letra.

## Mientras no está aprendida

El paso se queda con `como: por aprender`. Con cada pieza, se hace en el chat con la persona, y la primera pieza que pasa por ese paso es justo el chat del punto 1. Así se aprende trabajando, sin parar el proceso.

## Cómo saber que una skill está bien

- Hace la tarea entera con un caso nuevo sin que haya que corregirla.
- Cada regla trae su porqué, y no solo lo que se hizo aquella vez.
- Es corta: el detalle va en ficheros aparte dentro de la skill, que se leen cuando hacen falta.
