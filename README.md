# Animeverse — Wiki de anime y series

**Alumno:** Juan Pedro Mares Lara · **Número de control:** IS22110477 · **Grupo:** ISVC52A · ITESI · Diciembre 2026

## Introducción y objetivos
Animeverse es una enciclopedia web original para explorar series de animación japonesa. Integra ocho vistas/secciones (Inicio, Historia, Catálogo y fichas, Cronología, Galería, Curiosidades, Comunidad y Acerca de), 15 registros, buscador, filtros, ordenamiento, favoritos, validación de formularios, CRUD, comentarios, cuestionario, SQLite y XML.

**Objetivo general:** aplicar diseño web, programación, gestión de contenido y tecnologías de intercambio de datos en una wiki temática. **Específicos:** diseñar una interfaz adaptable; crear y consultar un catálogo; implementar persistencia local y SQLite; procesar XML/DTD/XSLT y documentar el despliegue.

## Temática y tecnologías
Se eligió anime y series por su variedad de títulos, estudios, años y categorías, que permite explorar relaciones entre contenidos. Tecnologías: HTML5, CSS3, JavaScript, DOM, `localStorage`, Fetch, `DOMParser`, XML/DTD/XSLT, Python 3 estándar, `http.server` y SQLite. Las tarjetas usan ilustraciones SVG conceptuales creadas para este proyecto; representan motivos generales sin copiar personajes, logotipos, pósteres ni imágenes de terceros. Las sinopsis son textos originales de síntesis.

## Arquitectura
```mermaid
flowchart LR
 U[Usuario / navegador] --> F[HTML CSS JavaScript]
 F -->|JSON CRUD| S[Servidor Python local]
 S --> DB[(SQLite)]
 F -->|Fetch XML| X[catalogo.xml / DOMParser]
 X --> D[catalogo.dtd]
 X --> T[catalogo.xsl]
```
Cliente-servidor: el navegador presenta y procesa la interfaz; Python recibe solicitudes HTTP, valida campos básicos y consulta SQLite. Es una arquitectura de tres capas lógica (presentación, aplicación, datos), desplegada en una sola máquina local; múltiples capas permitirían separar servicios y base de datos. La versión estática de Pages solo tiene localStorage: CRUD/comentarios se conservan por navegador. El servidor SQLite local habilita base de datos y servicio XML. Para publicación con backend, usar alojamiento que ejecute Python y migrar SQLite a base gestionada si se requieren varios usuarios.

Web 1.0: consulta estática; 2.0: aportes y contenido interactivo; 3.0 suele asociarse a datos enlazados, semántica y experiencias descentralizadas. La wiki tiene lectura, búsqueda, comentarios y CRUD (rasgos 2.0); XML estructurado habilita intercambio, pero por sí solo no convierte la aplicación en Web 3.0.

## Interfaz y vistas
La cabecera fija enlaza las ocho secciones; el diseño usa fondo oscuro, acento coral, kanji como identidad tipográfica, tarjetas, filtros y cuadrículas que se adaptan a móvil. La galería es una composición original CSS. Boceto conceptual: barra superior y búsqueda → portada dividida en texto/arte → catálogo en tarjetas → secciones editoriales → pie. Las capturas reales de funcionamiento se guardarán en `docs/evidencias/`.

## Archivos
`index.html`, `css/styles.css`, `js/app.js`, `data/catalogo.xml`, `data/catalogo.dtd`, `data/catalogo.xsl`, `backend/server.py`, `docs/`. Al iniciar el backend se crea `database.sqlite` local automáticamente.

## Funcionalidades y datos
- Búsqueda por título/categoría/estudio; selector de categoría; orden alfabético, año y nota. Las 15 sinopsis ampliadas se cargan del XML en Pages y de SQLite en el servidor local.
- Cronología horizontal adaptable: cada hito abre una explicación ampliada y un enlace a su fuente primaria.
- Ficha de detalle; favoritos en `localStorage`; crear, editar y eliminar con confirmación.
- Comentarios con alias y texto requeridos, límites de longitud; cuestionario con respuesta inmediata.
- XML carga 15 fichas con `fetch` y `DOMParser`; el panel indica cuántas leyó. El servidor entrega `/api/catalogo.xml` desde SQLite.
- SQLite: `series(id,title,year,category,studio,score,symbol,synopsis)` y `comments(id,alias,message)`. Datos de prueba se importan desde XML en primer inicio. El endpoint de demostración no debe exponerse públicamente sin autenticación, validación reforzada, protección contra abuso y HTTPS.

### XML y tecnologías relacionadas
XML es un formato de marcado extensible con etiquetas definidas por el autor; DTD declara elementos/atributos permitidos. XSLT transforma el catálogo a una tabla HTML (`catalogo.xsl`). En Chrome/Edge local, abre `data/catalogo.xml` para ver la presentación; el XML enlaza el DTD para validación estructural. SGML es el metalenguaje histórico del que derivan HTML/XML; XHTML es HTML expresado con reglas XML; SAX notifica eventos secuenciales de análisis, mientras DOM construye un árbol navegable en memoria. Aquí se usa DOMParser/DOM.

## Instalación y uso
Requiere Python 3.10 o superior, sin paquetes externos. En la carpeta del proyecto:
```powershell
python backend/server.py
```
Abre `http://localhost:8000`. Detén con Ctrl+C. Sin backend, `index.html` funciona en modo estático, pero el navegador puede bloquear `fetch` del XML; usa el servidor local para XML/API. CRUD estático y comentarios se guardan solo en ese navegador mediante localStorage.

## Manual de usuario
Usa navegación o buscador; el catálogo permite filtrar y ordenar. “Ver ficha” abre detalles. El corazón guarda favorito en ese navegador. Panel inferior añade entradas; Editar solicita nuevo título y × elimina. El cuestionario muestra retroalimentación; el formulario agrega una nota. “Cargar/actualizar datos XML” vuelve a importar el archivo XML.

## Seguridad, límites y trabajo pendiente
El servidor es demostrativo para uso local: no tiene autenticación/roles ni está preparado para Internet. Usar datos ficticios; no alojarlo públicamente tal cual. Para producción: HTTPS, autenticación administrativa, validación del lado servidor, control de acceso, límites por IP, protección CSRF, escape de salida, copias y base administrada. Los endpoints actuales deben endurecerse antes de publicar CRUD/comentarios.

El repositorio y la aplicación web ya están publicados. Las evidencias de pantalla y el video demostrativo aún deben agregarse antes de entregar. La versión publicada es estática; el backend Python y SQLite se ejecutan localmente para demostrar las funciones conectadas a la base de datos. Consulta la [guía de capturas y entrega](docs/GUIA_ENTREGA.md) y el [guion del video](docs/GUION_VIDEO.md).

## Referencias y créditos
- Actividad de regularización, Semana 17, Desarrollo de Aplicaciones Web, ITESI (documento proporcionado, 2026).
- Encyclopaedia Britannica, “Anime”: https://www.britannica.com/art/anime-Japanese-animation
- Sitios oficiales de editoriales y estudios de cada franquicia; confirmar fechas y atribuciones al ampliar las fichas.
- Ilustraciones SVG conceptuales originales del proyecto, símbolos tipográficos y composición CSS; no se redistribuyen imágenes de franquicias.

## Evidencias de funcionamiento

Guarda capturas PNG auténticas de la aplicación ejecutándose en `docs/evidencias/`. Tómalas después de publicar los últimos cambios y recargar la página con Ctrl+F5. No uses maquetas como evidencia.

1. `01-inicio.png`: inicio y navegación.
2. `02-catalogo-filtros.png`: catálogo con búsqueda o filtro aplicado.
3. `03-ficha-favorito.png`: ficha abierta y favorito marcado.
4. `04-comunidad.png`: cuestionario y comentarios.
5. `05-xml.png`: catálogo después de cargar/actualizar los datos XML en el servidor local.
6. `06-admin-crud.png`: formulario de administración y una ficha de prueba añadida.
7. `07-movil.png`: diseño adaptable en vista móvil.
8. `08-pages.png`: URL pública y página cargada.

Cuando las guardes, insértalas aquí con enlaces relativos, por ejemplo: `![Inicio](docs/evidencias/01-inicio.png)`. Comprueba que cada archivo esté incluido en el repositorio.

## Entrega

- **Nombre:** Juan Pedro Mares Lara
- **Número de control:** IS22110477
- **Grupo:** ISVC52A
- **Proyecto:** Animeverse Wiki
- **Temática:** Anime y series
- **Repositorio:** https://github.com/periclespeculilla/animeverse-wiki
- **Aplicación publicada:** https://periclespeculilla.github.io/animeverse-wiki/
- **Video demostrativo (3–5 min):** pendiente de grabar y agregar el enlace.

La página publicada en GitHub Pages permite consultar el frontend estático. Para demostrar SQLite, el CRUD conectado, los comentarios y el servicio XML, ejecuta el backend local como indica la sección de instalación.
