# Estudio de Cine

Un espacio de producción para trabajar con animación 3D, gráficos 2D, análisis de referencias, montaje y sonido. La guía [Director creativo](.agents/skills/director-creativo/SKILL.md) coordina el trabajo con Codex. [Motion Graphics 3D · FORMA](.agents/skills/motion-graphics-3d/SKILL.md) sigue disponible de forma independiente.

## Empezar

Desde la raíz del estudio, con Python disponible, ejecuta lo siguiente.

~~~sh
python cine.py doctor
python cine.py nuevo Producto_01
python cine.py forma plan Proyectos/Producto_01/3D/ejemplo-pc.json
python cine.py galeria
~~~

Abre Proyectos.html para buscar y reproducir los MP4 locales. La galería conserva las rutas de los proyectos anteriores. Omite referencias internas, segmentos partN y carpetas de dependencias. Vuelve a generarla después de cada entrega.

Cada proyecto nuevo incluye un brief, referencias, 3D, gráficos, audio, montaje y exportaciones. Copia el ejemplo a plan.json y adapta los planos al guion. El ejemplo describe nueve planos y 1200 fotogramas a 30 fps. Los modelos y movimientos se crean para cada producción.

## Instalación en otro equipo

Instala Python, uv, Node.js 22 o superior, FFmpeg y ffprobe. En Windows, desde PowerShell, ejecuta una vez

~~~powershell
uv venv --python 3.11 .venv
uv pip install --python .venv/Scripts/python.exe bpy==4.3.0 "numpy<2" pillow opencv-python-headless==4.10.0.84
npm ci
~~~

En macOS y Linux usa .venv/bin/python. Para comparar referencias instala también Bun y [Reanimate](https://github.com/NiazMorshed2007/reanimate) con sus dependencias en .local/reanimate o en ~/.codex/skills/reanimate. Sigue las instrucciones del autor para la captura con navegador. Para usar las guías de [HyperFrames](https://github.com/heygen-com/hyperframes) instala sus skills en el agente. El CLI de HyperFrames y Canvas se instalan con npm ci. La generación de voz, música y efectos depende de los servicios disponibles en el agente.

## Herramientas

| Comando | Uso |
|---|---|
| python cine.py doctor | Comprueba los módulos y ejecutables |
| python cine.py forma --help | Planificación, muestras, render reanudable, codificación y verificación |
| python cine.py python escena.py | Ejecuta Python con Blender, Pillow, NumPy y OpenCV |
| python cine.py hyperframes --help | Composición y animación HTML |
| python cine.py canvas escena.js | Ejecuta Node con Canvas disponible desde el proyecto |
| python cine.py reanimate frames --help | Extrae fotogramas de referencia |
| python cine.py reanimate compare --help | Compara fotogramas y tiempos |
| python cine.py ffmpeg -version | Motor de montaje y mezcla |
| python cine.py ffprobe -show_streams entrega.mp4 | Inspecciona video y audio |

Los argumentos de archivo se resuelven desde la raíz del repositorio. Usa una carpeta de versión nueva al cambiar cámara, materiales o geometría. Importa [estudio.py](.agents/skills/motion-graphics-3d/assets/estudio.py) solo en un proceso independiente porque inicializa una escena vacía. FORMA_FONT permite indicar una fuente local autorizada.

## Código y archivos locales

Se conserva el historial de motion-graphics-3d. El repositorio distribuye las herramientas y la documentación. La galería, las producciones, los entornos y los recursos de clientes se mantienen locales. Para respaldarlos hay que copiar también sus carpetas fuera de Git.

[Licencia MIT](LICENSE). Las herramientas externas y los recursos de terceros conservan sus licencias.
