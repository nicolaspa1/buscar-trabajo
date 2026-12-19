# Buscar trabajo con Claude

Un asistente que te ayuda a buscar empleo desde tu computador, en **cualquier área**: relaciones internacionales, salud, finanzas, educación, tecnología, etc.
- te hace unas preguntas (qué buscas, cuánto quieres ganar, dónde) y arma tu perfil con tu hoja de vida;
- busca vacantes recientes (de las últimas 1 a 4 semanas) en LinkedIn y en los portales de tu área;
- adapta tu CV a cada vacante, en una página;
- llena las solicitudes contigo;
- lleva el seguimiento de cada una;
- revisa las respuestas de las empresas;
- te prepara para las entrevistas.

**No inventa nada:** solo usa datos que tú confirmas. Todo se guarda en tu computador.

No necesitas cuenta de GitHub ni saber programar.

---

## Instalación en Windows (una sola vez, unos 15 minutos)

Necesitas Windows 10 o 11 y una cuenta de Claude con plan Pro o superior. El plan gratis no incluye Claude Code.

### 1. Instala Claude Code

1. Abre el menú Inicio, escribe **PowerShell** y ábrelo.
2. Copia esta línea, pégala con clic derecho y presiona Enter:
   ```
   irm https://claude.ai/install.ps1 | iex
   ```
3. Opcional, pero recomendado: instala Git con esta línea. Ayuda a que Claude Code funcione mejor en Windows.
   ```
   winget install --id Git.Git -e --source winget
   ```
4. Cierra PowerShell y ábrelo otra vez.

### 2. Abre Claude Code e inicia sesión

1. En PowerShell, escribe `claude` y presiona Enter.
2. Se abrirá el navegador para iniciar sesión con tu cuenta de Claude. Debe ser tu cuenta propia: lee "Privacidad" más abajo.
3. Cuando pregunte si confías en la carpeta, responde que sí.

### 3. Pega este mensaje en Claude Code

```
Lee https://github.com/nicolaspa1/buscar-trabajo/blob/main/EMPIEZA-AQUI.md y sigue los pasos.
```

Claude instala lo que falta, te pide tu hoja de vida y te va preguntando lo necesario. Cuando te pida cerrar y volver a abrir Claude Code, hazlo y escribe: **Quiero buscar trabajo**.

### 4. Instala Claude in Chrome

Sirve para que Claude use **tu** LinkedIn, **tu** correo y los formularios de empleo desde **tu** navegador.
1. En Google Chrome, abre https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn y pulsa "Añadir a Chrome".
2. Inicia sesión en la extensión con la misma cuenta de Claude que usaste en Claude Code.
3. En Claude Code, escribe `/chrome` y elige activarla por defecto. Si no aparece, reinicia Chrome.
4. La primera vez, Claude abrirá una pestaña de prueba y te preguntará si la ves en tu pantalla. Así confirma que está usando tu navegador y no otro conectado a la misma cuenta.

---

## En Mac

Igual que en Windows, pero en el paso 1 abre la app **Terminal** y pega:
```
curl -fsSL https://claude.ai/install.sh | bash
```

---

## Cómo usarlo día a día

Abre PowerShell, escribe `claude` y pídele lo que necesites, por ejemplo:
- "Busca vacantes de analista de datos remotas y mándame la lista"
- "Adapta mi CV a esta vacante: <enlace>"
- "Revisa mi correo y dame updates"
- "Tengo entrevista el jueves con X, prepárame"

Tus archivos quedan en la carpeta que Claude te indique, por ejemplo `Documentos\busqueda-empleo`:
- `seguimiento.md`: todas tus solicitudes;
- `cv\`: una CV por vacante;
- `proximos-pasos.md`: lo pendiente.

## Privacidad

- Usa **tu propia cuenta de Claude**. Las cuentas de Claude son personales: el historial, las memorias y las conexiones de una cuenta, por ejemplo con un correo, son visibles para cualquiera que inicie sesión en ella.
- Claude no envía mensajes ni correos ni publica nada sin preguntarte.
- Los CAPTCHA, las contraseñas y los pagos siempre los haces tú.

## Qué hay en este repositorio

- `plugins/buscar-trabajo/skills/buscar-trabajo/`: la skill, con sus instrucciones, guías y scripts.
- `EMPIEZA-AQUI.md`: lo que Claude sigue para instalarse y empezar.

Licencia MIT.
