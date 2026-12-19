# Fase 2: buscar vacantes

Lo que se busca es volumen con criterio: muchas solicitudes en vacantes donde la persona cumple de verdad buena parte de lo que piden.

## Dónde buscar

- **Bolsas y agregadores:** LinkedIn, Indeed, Himalayas, We Work Remotely, Wellfound, Get on Board (Latinoamérica), Computrabajo y portales locales. Úsalos para **descubrir** vacantes. Después busca la vacante en la página de empleo de la empresa o en su sistema de selección (ATS) y postula ahí, porque allí llega directo a quien contrata.
- **Sistemas de selección con API pública:** muchas empresas usan Greenhouse, Lever o Ashby. Con `scripts/ats.py` ves todas sus vacantes abiertas sin abrir el navegador:
  ```bash
  python3 <skill>/scripts/ats.py greenhouse <empresa> --filtro backend
  python3 <skill>/scripts/ats.py ashby <empresa> --filtro engineer --detalle <id>
  ```
  El identificador de la empresa sale de la URL de su página de empleos, por ejemplo `boards.greenhouse.io/<empresa>` o `jobs.ashbyhq.com/<empresa>`.
- **Consultoras y empresas de staffing** que contratan en el país de la persona. Suelen tener procesos rápidos.

Comprueba que el dominio sea de verdad de la empresa. Hay avisos falsos que piden pagos o datos.

## Cómo filtrar

Postula cuando:
- la vacante está abierta y, en lo posible, se publicó o actualizó en los últimos 30 días;
- acepta el país o la zona horaria de la persona;
- la persona cumple más o menos la mitad de los requisitos, o más, y el núcleo del trabajo es algo que ya hizo;
- el sueldo publicado, si lo hay, llega al mínimo de la persona.

Descártala cuando el lugar o el permiso de trabajo la excluye claramente, el máximo publicado está por debajo de su mínimo, o el lenguaje o la especialidad principal es algo que nunca ha usado.

Que falte una tecnología secundaria o unos años de experiencia no es motivo para descartarla. Se postula y, si preguntan, se dice la verdad.

Antes de postular, revisa en `seguimiento.md` que no sea un duplicado y que no se pase del máximo por empresa:

```bash
python3 <skill>/scripts/seguimiento.py existe "<Empresa>" "<Cargo>"
```

No postules otra vez a una empresa donde la persona ya está avanzando en un proceso, salvo que ella lo pida.

## Qué guardar

Por cada vacante revisada, agrega una fila en `aplicaciones/candidatas.md` con:
- empresa, cargo, enlace, idioma y fecha del aviso;
- sueldo publicado;
- decisión (postular, descartar o la envía la persona) y el motivo.

Si dices que una empresa contrata rápido o que recibió inversión, cita la fuente. Si no la tienes, escribe "no confirmado".

## Varios agentes en paralelo

Si repartes la búsqueda entre varios agentes:
- dale a cada uno un tema o una lista de empresas;
- dale a cada uno un rango de números de CV, por ejemplo 100-199 para uno y 200-299 para otro;
- que cada uno reserve la vacante antes de trabajarla con `mkdir aplicaciones/reservas/<empresa>-<cargo>`. Si el comando falla, otro agente ya la tiene;
- que cada uno use solo su propia pestaña y la cierre al terminar;
- que solo uno, tú, escriba en `seguimiento.md`, cuando reúnas los reportes.

Pásales esta skill y `perfil/` como contexto. Diles que reporten una línea por solicitud enviada y la lista de las descartadas con su motivo.
