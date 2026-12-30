# Estudio Audiovisual

Edición de video, animación, producción 3D y gestión de marcas desde un mismo proyecto. Integra Estudio de Cine, FORMA y App Motion Designers. El repositorio contiene el gestor, las guías, las plantillas y el código reutilizable. Las dependencias de cada motor se preparan al usarlo.

## ¿Qué puedo pedirle al estudio?

Empieza con una idea, una referencia o una carpeta de archivos. Indica dónde se verá el video y qué debe recordar quien lo vea. El estudio puede proponer los planos y elegir las herramientas.

> Con estas grabaciones de pantalla, crea un reel de 20 segundos para lanzar mi app. Abre con el resultado, muestra dos gestos en primer plano y termina con el logo. Quiero una versión vertical y otra horizontal, ambas con subtítulos.

| Si quieres… | Puedes pedir… |
|---|---|
| Editar un reel | «Analiza el ritmo de esta referencia y monta mis clips con cortes similares». |
| Contar una historia | «Con mis videos del viaje, arma un corto de tres minutos y conserva el sonido del lugar». |
| Enseñar algo | «Convierte la grabación en un tutorial de TikTok. Acerca cada botón y señala el cursor». |
| Crear motion graphics | «Anima el logo y explica estos datos con gráficos en movimiento». |
| Mostrar un producto en 3D | «Usa el modelo adjunto para mostrar cómo encajan las piezas y termina con un giro de cámara». |
| Preparar una campaña | «A partir de esta ficha de marca y este catálogo, crea una plantilla y prueba dos productos». |
| Crear tomas con IA | «Prepara las tomas en Google Flow y guarda los MP4 descargados en el proyecto para montarlos». Consulta la [importación automática](FLOW.md#importación-automática-de-descargas) y la [extensión de Chrome](FLOW.md#extensión-local-de-chrome). |

**[Abrir el manual de uso](MANUAL.md)** · [Biblioteca de ideas](biblioteca_prompts/README.md) · [Herramientas disponibles](plugins/catalogo.json)

## Primeros pasos técnicos

Con Python 3.11 o posterior, desde la raíz del repositorio

~~~sh
python cine.py plugins
python cine.py nuevo Producto_01
python cine.py forma plan Proyectos/Producto_01/3D/ejemplo-pc.json
~~~

Estos pasos no descargan motores. Para trabajar con Codex, describe el resultado que necesitas. El [director creativo](.agents/skills/director-creativo/SKILL.md) elige el flujo según el brief. Para continuar una producción abre su carpeta en Proyectos. El comando galeria genera Proyectos.html con búsqueda y filtros para los MP4 locales, incluidos los de videos_completados.

## Plugins bajo demanda

La [skill de Google Flow](.agents/skills/google-flow/SKILL.md) utiliza el navegador. Solo la alternativa MCP requiere instalar FlowAGENT.

| Trabajo | Primer uso | Requisito previo |
|---|---|---|
| Montaje, audio, inspección | python cine.py ffmpeg -version o python cine.py ffprobe -version | FFmpeg y FFprobe del sistema o Node con npm |
| Interfaces y motion con React, Three.js y Lottie | python cine.py remotion studio | Node con npm |
| Diagramas y animación vectorial | python cine.py motion-canvas | Node con npm |
| HTML y GSAP | python cine.py hyperframes check hyperframe | Node con npm |
| Canvas 2D | python cine.py canvas dibujo.js | Node con npm |
| Blender, Cycles y Pillow | python cine.py forma sample Proyectos/Producto_01/3D/plan.json --blend escena.blend | uv |
| Análisis visual | python cine.py opencv analisis.py | uv |
| Video generativo en Google Flow | Pide «Abre Flow y prepara una toma» | [Sesión de Google Flow](FLOW.md) y créditos disponibles |
| Análisis de movimiento | python cine.py reanimate compare --help | Bun y Git |

Usa Node 24 con npm para los motores web. Python y los requisitos previos se instalan por separado. El gestor consulta el [catálogo](plugins/catalogo.json) y reutiliza instalaciones compatibles. La primera ejecución puede necesitar Internet. Los motores pueden requerir navegadores, fuentes o recursos externos. Separa las dependencias Node por motor para evitar conflictos y comparte el entorno Python 3.11 entre OpenCV y Blender. Las bibliotecas que cada motor incorpora internamente pueden coexistir en distintas versiones.

- **Inventario** con python cine.py plugins. El comando doctor comprueba únicamente las herramientas disponibles.
- **Preparación anticipada** con python cine.py instalar remotion. El gestor usa los archivos de bloqueo de npm, los paquetes de Python fijados y una revisión de [Reanimate](https://github.com/NiazMorshed2007/reanimate). Si Reanimate ya está instalado en el estudio o en Codex, se reutiliza.
- **Control de descargas** con CINE_OFFLINE=1 se impiden instalaciones del gestor. Los motores y las páginas web pueden hacer peticiones propias.
- **Rutas** desde la raíz salvo Remotion y Motion Canvas, que se ejecutan dentro de sus respectivas carpetas. Para exportar desde ellas usa ../Proyectos/Producto_01/Exportaciones/. Remotion admite una entrada privada src/index.local.ts y la entrada pública explícita src/index.ts.
- **Producción 3D** con [FORMA](.agents/skills/motion-graphics-3d/SKILL.md). Adapta el ejemplo al guion y ejecuta plan, sample, render, encode y verify. Para ejecutar un guion con Blender usa python cine.py python escena.py. La plantilla estudio.py inicializa una escena vacía y debe importarse en un proceso separado. FORMA_FONT admite una tipografía local.

## Biblioteca y clientes

Consulta la [biblioteca de prompts](biblioteca_prompts/README.md), las [fuentes de inspiración](fuentes_inspiracion.md), [motion-design](.agents/skills/motion-design/SKILL.md) y [trend-scout](.agents/skills/trend-scout/SKILL.md). El historial visual se guarda por marca.

~~~sh
python cine.py marcas new-brand ejemplo --name "Ejemplo"
python cine.py marcas switch-single-brand ejemplo
python cine.py marcas status
python cine.py marcas switch-multi-brand
python cine.py galeria
~~~

El selector guarda la ruta activa en .marca-local.json y conserva una sola ficha en marcas/<slug>. export-brand-repo crea una copia independiente de los archivos versionados y de la marca seleccionada. Revisa el contenido antes de compartirla.

El repositorio conserva las muestras publicadas anteriormente. Las producciones locales, las fichas de clientes, la galería, los archivos de Biblioteca y las entradas privadas de Remotion requieren respaldo separado. Git no guarda los archivos ignorados. La generación de sonido depende del servicio disponible en el agente.

## Verificación

~~~sh
python -m unittest discover -s tests
python cine.py doctor
python cine.py motion-canvas check
python cine.py remotion compositions
~~~

[Licencia de FORMA](LICENSE). Los motores y recursos de terceros mantienen sus respectivas condiciones.
