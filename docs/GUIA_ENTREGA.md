# Guía para terminar la entrega

## 1. Revisión de identidad

El README ya contiene: Juan Pedro Mares Lara · IS22110477 · ISVC52A. La cuenta GitHub indicada es `periclespeculilla`. Antes de hacerlo público, confirma que quieres que esos datos aparezcan públicamente en GitHub. El número de control es un dato de estudiante; si prefieres no publicarlo, quítalo del README antes de subir.

## 2. Crear el repositorio

1. Entra a GitHub con `periclespeculilla` y elige **New repository**.
2. Nombre sugerido: `animeverse-wiki`.
3. Descripción: `Wiki académica de anime y series — Desarrollo de Aplicaciones Web, ITESI 2026`.
4. Selecciona **Public** si el profesor necesita acceder sin iniciar sesión. No agregues README, licencia ni `.gitignore` desde GitHub; ya están en esta carpeta.
5. Crea el repositorio vacío y copia su dirección HTTPS.
6. En esta carpeta ejecuta `git init -b main`, después `git add .`, `git commit -m "feat: crear wiki Animeverse"`, y `git remote add origin https://github.com/periclespeculilla/animeverse-wiki.git`, luego `git push -u origin main`. Si Git solicita identidad, configura `git config user.name` y `git config user.email` con el nombre y correo asociados a tu cuenta. No compartas tokens ni contraseñas.

## 3. Commits progresivos

El historial debe reflejar cambios verdaderos. No se deben fechar ni fingir commits como si se hubieran realizado en semanas anteriores. Para llegar a diez, realiza diez mejoras reales, verificando cada una antes de confirmar:

1. `chore: iniciar estructura del proyecto`
2. `feat: crear portada y navegación`
3. `style: definir identidad visual adaptable`
4. `feat: añadir catálogo inicial de series`
5. `feat: implementar búsqueda y filtros`
6. `feat: agregar fichas y favoritos`
7. `feat: procesar catálogo XML con DOMParser`
8. `feat: conectar API local y SQLite`
9. `feat: añadir comentarios y cuestionario`
10. `docs: completar manual y evidencias`

Cada mensaje describe una mejora que efectivamente se añadió en ese momento. Al finalizar, sube todos los commits con `git push`.

## 4. Publicar el sitio en GitHub Pages

GitHub Pages solo entrega el frontend estático. Se publican búsqueda, filtros, catálogo, fichas y favoritos. SQLite, CRUD conectado, comentarios y API XML de la aplicación requieren un servidor Python activo; no estarán disponibles en Pages. Para la demostración escolar, ejecuta el backend local para mostrar esas partes y explica la diferencia.

1. En GitHub abre **Settings → Pages**.
2. En **Build and deployment**, elige **Deploy from a branch**, rama `main`, carpeta `/ (root)`, y pulsa **Save**.
3. Espera a que GitHub indique la URL `https://periclespeculilla.github.io/animeverse-wiki/`.
4. Abre esa URL en una ventana privada y prueba el inicio, filtros, búsqueda, ficha y favoritos. Las rutas del frontend son relativas y deben funcionar bajo la ruta del repositorio.
5. Si la URL no abre, revisa el estado de Pages en la sección Actions y las instrucciones del repositorio.
6. Copia la URL real al apartado Entrega del README y vuelve a subir ese cambio.

## 5. Capturas auténticas

Con el sitio local (servidor activo en `http://localhost:8000`) o publicado abierto en Edge, usa **Win + Shift + S** y guarda PNG en `docs/evidencias/`. Crea esa carpeta. Captura:

- `01-inicio.png`: portada y navegación.
- `02-catalogo-filtros.png`: catálogo con búsqueda o filtro aplicado.
- `03-ficha-favorito.png`: detalle abierto y botón favorito visible.
- `04-comunidad.png`: pregunta interactiva y formulario de comentarios.
- `05-xml.png`: catálogo actualizado tras pulsar “Cargar / actualizar datos XML”.
- `06-admin-crud.png`: panel abierto y una ficha añadida; retira datos de prueba si no deben quedar.
- `07-movil.png`: vista móvil emulada con DevTools (Ctrl+Shift+M).
- `08-pages.png`: URL pública y sitio cargado.

No uses maquetas como prueba del funcionamiento: las capturas deben mostrar la aplicación ejecutándose realmente.

## 6. Video de 3 a 5 minutos

Graba pantalla con Xbox Game Bar (`Win + Alt + R`) o Clipchamp. No muestres contraseñas, tokens, correo personal ni información privada. Guarda como `docs/demo-animeverse.mp4` si el tamaño del repositorio lo permite; en caso contrario súbelo a OneDrive/YouTube con acceso para el docente y pega el enlace en Entrega.

## 7. Lista final de entrega

- [ ] README con los datos correctos y enlaces públicos.
- [ ] Repositorio accesible al docente.
- [ ] Sitio publicado y comprobado en una ventana nueva.
- [ ] Diez commits auténticos y descriptivos.
- [ ] Capturas reales guardadas en `docs/evidencias/`.
- [ ] Video de 3–5 minutos o enlace con permisos comprobados.
- [ ] XML, DTD, XSLT, backend y guía local incluidos.
- [ ] Sin credenciales, tokens o secretos en el repositorio.
- [ ] Backend no expuesto en Internet sin autenticación y protección adicional.
