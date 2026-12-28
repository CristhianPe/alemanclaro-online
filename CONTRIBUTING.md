# Cómo contribuir a alemanclaro.online

Gracias por tu interés en aprender y ayudar a mejorar **alemanclaro.online**. Este proyecto está abierto tanto a personas que estudian alemán como a desarrolladores autodidactas que quieran aportar mejoras.

---

## Formas de colaborar

1. **Correcciones de alemán o español:**
   - Ejemplos poco naturales, errores de género (*der / die / das*), plurales o tiempos verbales.
   - Nuevas notas de uso útil para hispanohablantes (por ejemplo, falsos amigos o diferencias entre regiones).
2. **Mejoras de interfaz y código:**
   - Ajustes de legibilidad en móvil o escritorio en `alemanclaro-web/styles.css`.
   - Mejoras de accesibilidad, teclado o lógica en `alemanclaro-web/app.js`.
3. **Nuevas ideas:**
   - Si quieres proponer un módulo nuevo (ejercicios de declinación, contrastes nuevos, guías), abre primero un **Issue** para comentarlo.

---

## Flujo recomendado para enviar cambios

1. Haz un **Fork** del repositorio en tu cuenta de GitHub.
2. Clona tu fork y crea una rama descriptiva:
   ```bash
   git checkout -b mejora/ejemplos-verbos-a2
   ```
3. Prueba la web en local antes de subir cambios:
   ```bash
   python -m http.server 8765 -d alemanclaro-web
   ```
4. Verifica que en la consola del navegador no aparezcan errores y que en móvil (`390 px` de ancho) no haya desbordamiento horizontal.
5. Haz tu commit con un mensaje claro y abre un **Pull Request** explicando qué mejora el cambio y cómo probarlo.

---

## Pautas del proyecto

- **Código limpio y ligero:** mantenemos el frontend en HTML, CSS y JavaScript vanilla sin dependencias externas pesadas.
- **Tono claro y sin relleno:** las explicaciones deben ser directas, honestas y fáciles de entender para alguien que estudia por su cuenta.
- **Consistencia de colores:**
  - `der` (masculino) → azul
  - `die` (femenino) → rojo
  - `das` (neutro) → verde
  - `Akkusativ` → azul · `Dativ` → rojo
