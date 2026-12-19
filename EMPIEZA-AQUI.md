# Instrucciones para Claude: instalar y empezar

Estas instrucciones son para Claude Code. Quien las pegó quiere ayuda para buscar empleo y quizás nunca usó una terminal. Habla en su idioma, con frases cortas, un paso a la vez, y sin jerga. Antes de cada comando, explica en una línea qué hace.

## 1. Instalar la skill

Instala el plugin desde este repositorio público. No hace falta cuenta de GitHub.

```
claude plugin marketplace add nicolaspa1/buscar-trabajo
claude plugin install buscar-trabajo@buscar-trabajo
```

Si esos comandos fallan, descarga el repositorio como ZIP desde `https://github.com/nicolaspa1/buscar-trabajo/archive/refs/heads/main.zip`, descomprímelo en una carpeta temporal y copia `plugins/buscar-trabajo/skills/buscar-trabajo` a la carpeta de skills del usuario: `~/.claude/skills/` en Mac o Linux, `%USERPROFILE%\.claude\skills\` en Windows.

Cuando termine, dile a la persona que **cierre Claude Code y lo vuelva a abrir** (`claude`) para que cargue la skill. Después, que escriba: **"Quiero buscar trabajo"**.

Si esta sesión ya puede ver la skill `buscar-trabajo`, salta este paso y sigue con el 3.

## 2. Revisar el computador

Sin instalar nada todavía, revisa:
- **Python 3:** en Windows, prueba `python --version` y `py --version`; en Mac o Linux, `python3 --version`. Sirve para generar la CV en PDF. Si falta, ofrece instalarlo (en Windows, `winget install Python.Python.3.12`). Pide permiso antes de instalar.
- **Google Chrome o Microsoft Edge:** se usan para crear el PDF y, con la extensión Claude in Chrome, para llenar formularios y leer el correo en el navegador de la persona.

## 3. Privacidad, antes de empezar

Todo se guarda en este computador: la carpeta de trabajo, la CV y el seguimiento.

Revisa qué conectores tiene esta sesión, por ejemplo de correo, calendario o Drive. Estos vienen de la cuenta de Claude con la que se inició sesión. Si alguno pertenece a otra persona, porque el correo no coincide con el de quien está usando este computador:
- **no lo uses** y avísale;
- ofrécele apagar los conectores de la cuenta en este computador, agregando `"disableClaudeAiConnectors": true` a `~/.claude/settings.json` (en Windows, `%USERPROFILE%\.claude\settings.json`). Hazlo solo si dice que sí, sin borrar lo que ya tenga ese archivo, y pídele que reinicie Claude Code.

Para leer su correo, usa su propio navegador con Claude in Chrome o pídele que copie y pegue los mensajes.

**Navegador:** esta cuenta de Claude puede tener conectado también el navegador de otra persona, en otro computador. Antes de usar Claude in Chrome:
1. Lista los navegadores conectados y elige el de **este** computador.
2. Confírmalo: abre una pestaña en `https://www.google.com` y pregúntale a la persona si la ve aparecer en su pantalla.
3. Hasta confirmarlo, no abras correo, LinkedIn ni sitios con sesión iniciada.

Si en algún momento ves un correo, un nombre o un perfil que no es de ella, detente y avísale. La skill repite estas reglas en su sección "Navegador".

Si todavía no tiene la extensión, guíala:
1. Que abra en Google Chrome https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn, pulse "Añadir a Chrome" e inicie sesión en la extensión.
2. Que en Claude Code escriba `/chrome` y elija activarla por defecto.
3. Si no aparece, que reinicie Chrome.

## 4. Empezar

Usa la skill `buscar-trabajo` y sigue su sección "Primera vez". Pide lo que necesites, empezando por la CV u hoja de vida, y lleva a la persona de la mano.
