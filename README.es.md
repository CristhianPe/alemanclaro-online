<p align="center">
  <img src="alemanclaro-web/assets/alemanclaro-banner.jpg" alt="alemanclaro.online — Alemán claro A1–B1" width="100%" />
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README.de.md">Deutsch</a> · <strong>Español</strong>
</p>

# <img src="alemanclaro-web/assets/icon-mark.png" alt="Icono alemanclaro.online" width="32" align="center" /> alemanclaro.online

Plataforma web gratuita, directa y sin registros para aprender alemán desde cero (niveles **A1 a B1**) pensada para hispanohablantes.

**Web en vivo:** https://alemanclaro.online

---

## Sobre este proyecto

Este es un proyecto personal autodidacta. Nació con un doble propósito:

1. **Aprender alemán con claridad** — organizando lo que realmente cuesta a quienes hablamos español (géneros *der / die / das*, verbos separables, casos *Akkusativ* y *Dativ*, conjugaciones y falsos amigos) en herramientas prácticas y sin relleno.
2. **Aprender y compartir desarrollo web real** — construyendo una arquitectura rápida, accesible, sin frameworks pesados y lista para producción, abierta para que otras personas que también estén aprendiendo puedan estudiar el código, sugerir mejoras, corregir ejemplos o aportar nuevo vocabulario.

Si estás aprendiendo alemán, desarrollando tus primeros proyectos web o quieres ayudar a mejorar la plataforma, tus ideas, issues y pull requests son bienvenidos.

---

## Qué incluye hoy

- **Sistema visual por color:** artículos diferenciados de forma consistente (`der` en azul, `die` en rojo, `das` en verde) y casos gramaticales claros (`Akkusativ` en azul, `Dativ` en rojo).
- **Diccionario didáctico fragmentado (16,725 entradas):** carga bajo demanda mediante JSON por letra inicial y un índice global de búsqueda (`alemanclaro-web/data/`), con 809 términos por nivel (A1–C1) y 377 verbos con conjugación completa en *Präsens*, *Präteritum* y *Perfekt*.
- **Contrastes frecuentes (*A vs. B*):** mapas visuales para distinguir verbos que suelen confundirse al traducir del español (*wissen / kennen / können*, *legen / liegen / stellen / stehen*, *kommen / ankommen / bekommen*, *wohnen / leben / mieten / vermieten*).
- **Prefijos verbales:** análisis visual de cómo prefijos separables e inseparables (`an-`, `auf-`, `aus-`, `ein-`, `mit-`, `um-`, `be-`, `ver-`) transforman el verbo raíz.
- **Flashcards interactivas:** práctica rápida con audio (`de-DE`), autoevaluación y guardado de repaso en `localStorage`, sin necesidad de crear cuenta.
- **Modo claro / oscuro editorial:** tipografía legible (`Newsreader` + `Inter`) y diseño responsive para móvil y escritorio.

---

## Estructura del repositorio

```text
alemanclaro-online/
├── alemanclaro-web/          # Sitio estático listo para Cloudflare Pages
│   ├── index.html            # Estructura principal de la plataforma
│   ├── styles.css            # Diseño editorial, modo oscuro y responsive
│   ├── app.js                # Lógica del diccionario, flashcards, audio y filtros
│   ├── favicon.ico           # Icono multi-resolución del navegador
│   ├── _headers              # Cabeceras HTTP de seguridad y caché para Cloudflare Pages
│   ├── robots.txt            # Reglas básicas para rastreadores
│   ├── assets/               # Identidad visual (banner OG, icono marca y favicons PNG)
│   └── data/                 # 33 archivos JSON (shards por letra, essentials e índice)
├── scripts/                  # Scripts Python para construir y enriquecer los shards JSON
│   ├── build_dictionary_shards.py
│   ├── vocab_a2.py
│   ├── vocab_part2.py
│   ├── vocab_enrichments.py
│   └── vocab_verbs_b1.py
├── CONTRIBUTING.md           # Guía para colaborar y proponer mejoras
├── README.md                 # Versión en inglés
├── README.de.md              # Versión en alemán
└── LICENSE                   # Licencia MIT
```

---

## Cómo probarlo en local

No necesitas instalar dependencias de Node ni herramientas de compilación. Basta con servir la carpeta `alemanclaro-web` con cualquier servidor HTTP estático:

```bash
python -m http.server 8765 -d alemanclaro-web
```

Después abre `http://localhost:8765` en tu navegador.

---

## Cómo puedes ayudar

- **Alemán / Didáctica:** reportar traducciones poco naturales, proponer mejores ejemplos A1–B1 o añadir notas sobre usos cotidianos en Alemania.
- **Frontend / UX:** mejorar la accesibilidad, el rendimiento en móviles o proponer ejercicios interactivos nuevos.
- **Ideas y errores:** abre un *Issue* describiendo qué estabas probando y qué te gustaría ver en la plataforma.

Revisa [CONTRIBUTING.md](CONTRIBUTING.md) para ver cómo enviar cambios paso a paso.

---

## Licencia

Distribuido bajo la licencia [MIT](LICENSE). Puedes usar, estudiar y adaptar el código libremente dando el crédito correspondiente.
