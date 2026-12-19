# Instrucciones para Claude: instalar y empezar

Estas instrucciones son para Claude Code. Quien las pegó quiere ayuda para buscar empleo y quizás nunca usó una terminal. Habla en su idioma, con frases cortas, un paso a la vez, y sin jerga. Antes de cada comando, explica en una línea qué hace.

## 1. Instalar la skill (solo descargas públicas, sin cuenta ni git)

La persona no tiene cuenta de GitHub y no necesita una: todo se descarga con `curl` desde enlaces públicos. Explícale en una línea que vas a descargar el asistente a su carpeta de Claude y pide permiso.

**Windows (PowerShell):**
```powershell
$zip = "$env:TEMP\buscar-trabajo.zip"; $tmp = "$env:TEMP\buscar-trabajo-src"
curl.exe -fsSL -o $zip https://github.com/nicolaspa1/buscar-trabajo/archive/refs/heads/main.zip
if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
Expand-Archive -Path $zip -DestinationPath $tmp -Force
$dest = "$env:USERPROFILE\.claude\skills\buscar-trabajo"
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.claude\skills" | Out-Null
if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
Copy-Item -Recurse "$tmp\buscar-trabajo-main\plugins\buscar-trabajo\skills\buscar-trabajo" $dest
Remove-Item -Recurse -Force $tmp, $zip
Test-Path "$dest\SKILL.md"
```

**Mac o Linux:**
```bash
tmp=$(mktemp -d) && curl -fsSL -o "$tmp/bt.zip" https://github.com/nicolaspa1/buscar-trabajo/archive/refs/heads/main.zip \
 && unzip -q "$tmp/bt.zip" -d "$tmp" && mkdir -p ~/.claude/skills && rm -rf ~/.claude/skills/buscar-trabajo \
 && cp -R "$tmp/buscar-trabajo-main/plugins/buscar-trabajo/skills/buscar-trabajo" ~/.claude/skills/ && rm -rf "$tmp" \
 && ls ~/.claude/skills/buscar-trabajo/SKILL.md
```

Si la última línea confirma que existe `SKILL.md`, quedó instalada. Para actualizarla más adelante, se repite lo mismo.

**No hace falta reiniciar:** lee ahora mismo `SKILL.md` desde la carpeta donde quedó instalada y síguelo en esta misma sesión. Sus guías están en `references/` y sus scripts en `scripts/`, en esa misma carpeta. En las próximas sesiones la skill se carga sola cuando la persona diga, por ejemplo, "quiero buscar trabajo".

Si `curl` falla por la red, pídele que abra en el navegador https://github.com/nicolaspa1/buscar-trabajo/archive/refs/heads/main.zip para que se descargue el ZIP. Después descomprímelo desde su carpeta de Descargas con los mismos pasos.

## 2. Revisar el computador

Sin instalar nada todavía, revisa:
- **Python 3:** en Windows, prueba `python --version` y `py --version`; en Mac o Linux, `python3 --version`. Sirve para generar la CV en PDF. Si falta, ofrece instalarlo (en Windows, `winget install Python.Python.3.12`). Pide permiso antes de instalar.
- **Google Chrome o Microsoft Edge:** se usan para crear el PDF y, con la extensión Claude in Chrome, para llenar formularios y leer el correo en el navegador de la persona.

## 3. Privacidad, antes de empezar

Todo pasa en **este** computador y con las cuentas de **esta** persona: su carpeta de trabajo, su CV, su navegador, su LinkedIn y su correo. Trabaja solo con su carpeta de trabajo y los archivos que ella te pase. No busques archivos en otras carpetas ni uses memorias, conversaciones anteriores, sesiones remotas u otros agentes de la cuenta: la cuenta de Claude puede ser prestada.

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

Usa la skill `buscar-trabajo` y sigue su sección "Primera vez":
1. Pide la CV u hoja de vida.
2. Haz la entrevista inicial: objetivo, área y cargos, cuánto quiere ganar, lugar, idiomas, empleadores y desde cuándo buscar vacantes.
3. Busca en LinkedIn, desde su navegador, y en los portales de su área.

La persona puede ser de cualquier área, por ejemplo relaciones internacionales: usa las fuentes de esa área (`references/fuentes.md`), no las de tecnología.
