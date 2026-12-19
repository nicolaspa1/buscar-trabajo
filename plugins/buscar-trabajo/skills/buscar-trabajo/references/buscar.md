# Fase 2: buscar vacantes

Buscamos volumen con criterio: muchas solicitudes, siempre en vacantes **recientes** donde la persona cumple de verdad buena parte de lo que piden. Funciona para cualquier área: relaciones internacionales, programación, salud, finanzas, educación, ventas, etc.

## 1. Antes de buscar: el perfil de búsqueda

No busques nada hasta tener estas respuestas en `perfil/ficha.md`. Las preguntas están en "Entrevista inicial" de SKILL.md.
- Cargos objetivo y **palabras clave** en cada idioma, con sinónimos. Por ejemplo, "relaciones internacionales" también puede ser "cooperación internacional", "asuntos públicos", "international affairs", "program officer", "policy analyst" o "partnerships".
- Nivel: practicante, junior, intermedio, senior o dirección.
- Lugar: ciudad, país, remoto desde qué países, disposición a mudarse.
- Sueldo mínimo y objetivo, con moneda y periodo.
- Tipo de empleador que prefiere y los que quiere evitar.

## 2. Ventana de tiempo de las vacantes

Una vacante reciente tiene más probabilidad de seguir abierta y de que alguien lea la solicitud. Por eso la búsqueda va por niveles:

| Nivel | Antigüedad del aviso | Cuándo usarlo |
|---|---|---|
| 1 | **Últimos 7 días** | Siempre primero. Estas solicitudes van antes que las demás |
| 2 | **Hasta 14 días** | Búsqueda normal |
| 3 | **Hasta 21 días** | Si los niveles 1 y 2 dan menos de unas 10 vacantes buenas |
| 4 | **Hasta 30 días** | Solo si sigue habiendo pocas, o en áreas con poca oferta |

- **Más de 30 días: no postules.** La excepción es un aviso con fecha de cierre explícita que todavía no pasó, como en organismos internacionales, sector público, becas y convocatorias. Ahí manda la fecha de cierre, no la de publicación.
- Si la fecha de cierre es en menos de 3 días, la vacante es urgente: avísale a la persona.
- Anota siempre la fecha del aviso y la de cierre, si existe. Si el sitio solo dice "hace 2 semanas", conviértelo a fecha.
- La persona puede cambiar estos plazos. Si lo hace, anótalo en la ficha.

En LinkedIn, el filtro "Fecha de publicación" ofrece últimas 24 horas, última semana y último mes. Para 14 o 21 días, usa "último mes" y descarta a mano lo que sea más viejo.

## 3. Dónde buscar

Lee `references/fuentes.md`: tiene las fuentes por área y país. En resumen:
- **LinkedIn** (en el navegador de la persona, con su sesión) para cualquier área. Úsalo para **descubrir y leer** vacantes.
- **Portales generales y locales:** Indeed, Computrabajo, elempleo, Bumeran, Glassdoor y los portales públicos de empleo del país.
- **Portales del área:** cada área tiene los suyos, por ejemplo organismos internacionales y ONG para relaciones internacionales, o tecnología y startups para programación.
- **Páginas de empleo de los empleadores** que le interesan a la persona. Para los que usan Greenhouse, Lever o Ashby, `scripts/ats.py` lista sus vacantes sin abrir el navegador:
  ```bash
  python3 <skill>/scripts/ats.py greenhouse <empresa> --filtro analyst
  ```

Siempre que puedas, postula en la página oficial del empleador. Comprueba que el dominio sea real: hay avisos falsos que piden pagos o datos personales.

### Reglas de LinkedIn

La cuenta de LinkedIn es de la persona, y LinkedIn restringe las cuentas que detecta como automatizadas. Para cuidarla:
- Busca y lee a ritmo humano. Revisa pocas páginas por sesión y no recorras perfiles ni empresas en masa.
- **"Solicitud sencilla" (Easy Apply):** prepara las respuestas y la CV, llena el formulario si la persona lo pide y deja que **ella** pulse el botón de enviar.
- No envíes mensajes, solicitudes de conexión ni publicaciones sin su aprobación explícita de cada texto.
- Si la vacante lleva a la página del empleador, postula allí.

## 4. Filtrar

Postula cuando:
- la vacante está dentro de la ventana de tiempo;
- acepta el lugar o la modalidad de la persona;
- la persona cumple más o menos la mitad de los requisitos, o más, y el núcleo del trabajo es algo que ya hizo o estudió;
- el sueldo publicado, si lo hay, llega a su mínimo.

Descártala cuando:
- el lugar o el permiso de trabajo la excluye claramente;
- el máximo publicado está por debajo de su mínimo;
- pide una profesión o licencia que no tiene, como una matrícula profesional o un título específico obligatorio.

Que falte una herramienta, una habilidad secundaria o unos años de experiencia no es motivo para descartarla. Se postula y, si preguntan, se dice la verdad.

Antes de postular, revisa que no sea un duplicado ni se pase del máximo por empresa:
```bash
python3 <skill>/scripts/seguimiento.py existe "<Empresa>" "<Cargo>"
```
No postules de nuevo a un empleador donde la persona ya avanza en un proceso, salvo que ella lo pida.

## 5. Mostrar y guardar

Antes de las primeras solicitudes, muéstrale la lista a la persona. Ordénala por ajuste y fecha, con empresa, cargo, lugar, fecha del aviso o de cierre, sueldo si lo hay y por qué encaja. Pídele que apruebe cuáles postular. Cuando ya conozcas su criterio, puedes avanzar con las que encajan claramente si ella lo autorizó.

Guarda cada vacante revisada en `aplicaciones/candidatas.md`: empresa, cargo, enlace, idioma, fecha del aviso, fecha de cierre, sueldo y decisión con motivo.

## Varios agentes en paralelo

Si repartes la búsqueda:
- dale a cada agente un tema o una fuente y un rango de números de CV;
- que cada uno reserve la vacante antes de trabajarla con `mkdir aplicaciones/reservas/<empresa>-<cargo>`; si el comando falla, otro agente ya la tiene;
- que cada uno use solo su propia pestaña **en el navegador de la persona** y la cierre al terminar;
- solo tú escribes en `seguimiento.md`.
