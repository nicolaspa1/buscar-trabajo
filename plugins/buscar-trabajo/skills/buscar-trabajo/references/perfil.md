# Fase 1: armar el perfil

El perfil es la única fuente de verdad. Si está incompleto o tiene errores, todas las CV y solicitudes salen mal. Vale la pena dedicarle tiempo al principio.

## Qué pedir

1. **La CV actual de la persona** (PDF, Word o texto) y su LinkedIn, si quiere compartirlo. De ahí sacas el primer borrador.
2. **Qué busca:** cargos, nivel, países o "remoto desde X", idiomas en que puede trabajar, presencial o remoto, y el sueldo mínimo y el ideal, con moneda y periodo.
3. **Datos para formularios:** nombre legal, correo, teléfono, ciudad, enlaces (LinkedIn, portafolio o publicaciones), nivel de cada idioma y años de experiencia. También permiso de trabajo o patrocinio de visa, disponibilidad para empezar, si acepta mudarse y empleo actual. Si ya terminó su último trabajo, anota la fecha exacta.
4. **Preferencias de trabajo:** qué hacer con los correos de rechazo (archivarlos, mandarlos a la papelera o dejarlos), cuántos cargos como máximo por empresa (3 es razonable), qué empresas evitar y el tono de los mensajes informales.
5. **Lo que no quiere contestar o no sabe todavía:** documento, fecha de nacimiento, sueldo anterior, referencias. Anótalo en la ficha como "en espera": así nadie lo responde a ciegas.

No pidas todo de una vez. Arma el borrador con la CV, muéstrale qué falta y pregunta en grupos pequeños.

## Cómo llenar `perfil/hechos.json`

Es la experiencia verificada que usa `scripts/cv.py`. `iniciar.py` lo crea vacío; llénalo y borra la línea `_completar`. Para ver el formato completo, mira el ejemplo ficticio `assets/hechos-ejemplo.json` (el script se niega a usarlo para una CV real). Cada trabajo tiene **viñetas con clave**: cada una es un logro concreto, escrito una sola vez y aprobado por la persona. Después, cada CV elige qué claves mostrar.

Para escribir buenas viñetas:
- Que digan qué hizo, con qué y qué resultado tuvo, con números reales si los hay ("redujo el tiempo de cierre de 5 a 2 días"). Si no hay número, no lo inventes. Una descripción precisa vale más.
- Que se distinga su parte de la del equipo: "única responsable", "con otra persona del equipo", "uno de los responsables".
- Escribe variantes de la misma viñeta, con claves distintas, cuando sirven para vacantes distintas, por ejemplo una versión técnica y otra de liderazgo.
- Los proyectos propios cuentan como evidencia, pero van en "Proyectos". Preséntalos como propios, nunca como empleo.
- `habilidades_verificadas` es la lista de habilidades, herramientas, idiomas y conocimientos que la persona realmente tiene. El script avisa cuando una CV nombra algo que no está ahí.
- Si la persona busca en varios idiomas, puedes tener un `hechos.json` por idioma, o escribir una CV base en el otro idioma y reutilizarla.

Antes de usar el perfil para enviar solicitudes, pídele a la persona que lo revise completo.

## Cómo llenar `perfil/ficha.md`

Usa la plantilla `assets/ficha-plantilla.md`. Allí van los datos de formularios, el sueldo por idioma o mercado, las respuestas estándar ya aprobadas (por qué busca, trabajo en equipos remotos, etc.) y la sección "En espera". Cada dato nuevo lleva la fecha en que la persona lo confirmó.

Cuando la persona corrija algo, por ejemplo "sí tengo 4 años con Go", reemplaza el dato viejo en vez de agregar otro que lo contradiga. Revisa también si alguna solicitud ya enviada dijo lo contrario y anótalo en su ficha, para aclararlo si la empresa llama.
