# Fase 3: adaptar la CV

Cada vacante recibe su propia CV: una página, una columna, sin tablas ni íconos, con el vocabulario del aviso y solo hechos verificados. Una CV adaptada pasa mejor los filtros automáticos y quien la lee ve en segundos que la persona encaja.

## Pasos

1. Lee el aviso completo y guárdalo en `aplicaciones/avisos/<NN-empresa-cargo>.md`.
2. Mira las claves disponibles:
   ```bash
   python3 <skill>/scripts/cv.py claves perfil/hechos.json
   ```
3. Escribe un `spec.json` en una carpeta temporal:
   ```json
   {
     "titulo": "Analista de Relaciones Internacionales",
     "resumen": "2 a 4 frases con el vocabulario del aviso y solo hechos verificados.",
     "habilidades": [["Análisis", "Análisis político, redacción de informes"], ["Idiomas", "Español (nativo), Inglés (C1)"]],
     "vinetas": {"empresa-a": ["clave1", "clave2", "clave3"], "empresa-b": ["clave4"]},
     "proyectos": ["proyecto1"],
     "proyectos_primero": false
   }
   ```
   - `vinetas`: qué claves mostrar de cada trabajo y en qué orden. Pon primero lo que más se parece al aviso. Un trabajo que no aparece aquí muestra sus claves `por_defecto`.
   - `proyectos_primero: true` pone los proyectos antes de la experiencia. Úsalo cuando los proyectos propios demuestran mejor lo que pide la vacante.
4. Genera la CV:
   ```bash
   python3 <skill>/scripts/cv.py crear perfil/hechos.json /ruta/spec.json cv/<NN-empresa-cargo>
   ```
   El script guarda el PDF, el HTML y una copia del spec. Si sale de más de una página, saca viñetas hasta que quepa. Revisa cada aviso de "no verificada" y quita esa palabra, salvo que la persona confirme que sí la usó. En ese caso, agrégala a `habilidades_verificadas`.

## CV en otro idioma

Si el aviso está en un idioma distinto al de `perfil/hechos.json`:
1. Crea una traducción fiel, por ejemplo `perfil/hechos-en.json`, con las mismas claves y sin agregar ni exagerar nada. "Responsable de" no se convierte en "lideré", ni "coordiné" en "dirigí".
2. Pon `"idioma": "en"` en esa copia. Los títulos de las secciones salen en ese idioma.
3. Traduce también `habilidades_verificadas`. Puedes agregar ahí habilidades que se desprenden directamente de una viñeta verificada, por ejemplo "Dashboards" si una viñeta dice que construyó un tablero.
4. Anota en la ficha la fecha de la traducción y pídele a la persona que la revise la primera vez.

Cuando la persona corrija un hecho, actualízalo en todas las versiones.

## Qué hace buena una CV

- **Resumen:** cargo y años, las 2 o 3 cosas que más se parecen al aviso, con un dato concreto. Sin adjetivos vacíos como "apasionado" o "proactivo".
- **Habilidades:** primero las que pide el aviso y la persona tiene. Las demás, después o fuera. Nunca algo que no esté verificado.
- **Viñetas:** unas 4 o 5 del trabajo más reciente y 2 o 3 de los anteriores. Los trabajos viejos pueden ir con una sola.
- **Idioma:** si el aviso está en español, la CV va en español, y lo mismo con cualquier otro idioma. Para el título del archivo, usa el nombre de la persona, por ejemplo `Nombre_Apellido_CV.pdf`. El script lo hace solo con `nombre_archivo` de hechos.json.

## Errores comunes

- Copiar requisitos del aviso como habilidades sin que la persona los tenga.
- Hacer pasar un proyecto propio por empleo.
- Una CV de dos páginas: muchos reclutadores solo leen la primera.
- Fechas que no coinciden con LinkedIn o con lo que la persona dice en la entrevista.
- Rehacer una CV que ya se envió: la nueva va en otra carpeta, porque la persona tiene que poder abrir la que mandó si la llaman. `--reemplazar` es solo para CV que todavía no se han enviado.
