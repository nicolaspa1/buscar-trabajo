# Fase 4: postular

## Antes de llenar

- Revisa que no sea un duplicado y que no se pase del máximo por empresa (`seguimiento.py existe`).
- Ten lista la CV de esa vacante y la ficha de la persona.
- Lee los términos del sitio. Si prohíben herramientas automatizadas, piden un pago, exclusividad o un contrato de prueba, no envíes. Anota la vacante para que la envíe la persona.

## Llenar el formulario en el navegador

- Usa una pestaña propia y ciérrala cuando la solicitud quede confirmada y registrada.
- **Sube la CV primero:** muchos formularios se autocompletan leyendo la CV y pueden sobrescribir campos. Después revisa campo por campo. Un error típico: ponen como "empresa actual" un trabajo que ya terminó. Escribe "<Empresa> (hasta <mes año>)".
- **Preguntas de disposición** ("¿aceptas trabajar en horario X?"): responde según las preferencias de la ficha.
- **Preguntas de experiencia:** di la verdad, aunque sea "no" o "0 años".
- **Preguntas demográficas:** "prefiero no responder", salvo que la persona diga otra cosa.
- **Consentimientos opcionales** de marketing, SMS o bolsa de talento: déjalos sin marcar. Rechaza las cookies que no son necesarias.
- **Respuestas libres:** 2 a 4 frases cortas y concretas que unan esta vacante con trabajo real de la persona. Nada de frases grandilocuentes.
- **Datos que no están en la ficha** (documento, fecha de nacimiento, sueldo anterior, referencias, familiares en la empresa): no los inventes. Deja la solicitud en espera y pregúntale a la persona.
- **CAPTCHA, verificaciones humanas, cuentas o contraseñas:** déjaselos a la persona. Deja todo listo y avísale qué falta.

## Sueldo

Usa la regla de la ficha. Una regla razonable, si la persona no tiene una:
- Si el aviso publica un rango: pide cerca del 90 % del máximo, nunca menos de su mínimo.
- Si el máximo publicado está por debajo de su mínimo: no postules, salvo que ella lo apruebe.
- Si no hay rango: pide su cifra objetivo.

Anota en la ficha de la solicitud la cifra exacta que enviaste, con moneda y periodo. En la entrevista te la van a preguntar.

## Enviar

Envía una sola vez. Si no queda claro si se envió, revisa la página y el correo de confirmación antes de volver a intentarlo.

## Postular por correo

Algunas vacantes solo reciben CV por correo. Escribe un correo corto en el idioma del aviso:
- **asunto:** el cargo y el nombre de la persona;
- **cuerpo:** 3 o 4 frases que unan la vacante con su experiencia real;
- **adjunto:** la CV adaptada.

Muéstraselo a la persona y envíalo solo cuando lo apruebe. Guarda el texto en `aplicaciones/correos.md`.

## Registrar, siempre después de confirmar el envío

1. Crea `aplicaciones/fichas/<NN-empresa-cargo>.md` con:
   - cargo, empresa en una frase, enlace y fecha;
   - CV usada y sueldo pedido (con el rango publicado);
   - requisitos clave y respuestas exactas enviadas;
   - qué contar en la entrevista y puntos débiles;
   - contactos, si el aviso los da.
2. Agrega la solicitud al seguimiento:
   ```bash
   python3 <skill>/scripts/seguimiento.py agregar --empresa "X" --cargo "Y" --idioma Inglés \
     --sueldo "8500 USD/mes" --cv NN-empresa-cargo --enlace "https://..."
   ```
3. Si un correo trae un código o enlace que **solo** confirma el correo de esa solicitud, y la persona lo autorizó, úsalo en esa misma solicitud.
