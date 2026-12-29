---
name: director-creativo
description: Coordina producciones del Estudio Audiovisual, desde el guion hasta la entrega. Úsala para anuncios, reels, montajes y piezas que combinen Blender, gráficos 2D, referencias, voz o sonido.
---

# Dirección del Estudio Audiovisual

1. Distingue una consulta de un encargo. Para una producción nueva usa python cine.py nuevo Nombre_01. Para continuar una existente, localiza primero sus fuentes y revisa el montaje anterior. Conserva las versiones aprobadas.
2. Registra en Brief.md el objetivo, destino, relación de aspecto, duración, fps, sonido y recursos disponibles. Desglosa el guion en planos con tiempo, acción, cámara y transición. Calcula cortes acumulados en fotogramas. Decide una resolución y frecuencia común para el montaje.
3. Selecciona solo los módulos que aportan al encargo.
   - Producto, mecanismos o cámaras 3D. Sigue motion-graphics-3d del repositorio. Adapta el plan en 3D/plan.json, prepara la escena en un proceso separado y usa cine.py forma para plan, sample, render, encode y verify. Aísla los fotogramas por versión.
   - Referencia visual. Usa Reanimate para extraer tiempos y comparar fotogramas con el mismo encuadre y fps. Revisa también arranque, pico y cierre del movimiento.
   - Gráficos y rótulos. Usa HyperFrames para composición HTML y líneas de tiempo o Canvas para dibujo programático. Conserva los proyectos Canvas existentes y sus dependencias. Usa OpenCV para análisis y selección de tomas.
   - Sonido. Usa audio aportado y autorizado o la herramienta de sonido habilitada para voz, música original y efectos solicitados. Guarda pistas separadas en Audio y ajusta la mezcla al diálogo.
4. Monta con FFmpeg en Montaje. Antes de un render extenso revisa muestras del principio, centro, final y cortes. Comprueba proporciones, legibilidad, sincronía y color. Exporta con un nombre de versión nuevo en Exportaciones.
5. Comprueba con ffprobe duración, dimensiones, fps y pistas. Revisa el resultado visual y el audio cuando corresponda. Actualiza con python cine.py galeria. Entrega el video y sus editables y comunica cualquier limitación pendiente.

## Dirección de motion y marcas

Usa un único brief y un solo historial por marca. Consulta python cine.py marcas y .marca-local.json o agency.config.json. En modo single-brand usa singleBrandDir. En multi-brand busca marcas/<slug>. Para edición directa de metraje omite la investigación de marca salvo que el encargo la pida.

Cuando haya que explorar un estilo consulta trend-scout, fuentes_inspiracion.md y las últimas entradas de historial_estilos.md según antiRepetitionWindow. Revisa biblioteca_prompts/ y motion-design para elegir ritmo, anticipación, curvas, jerarquía y transiciones. Para lanzamientos móviles sigue la guía de legibilidad de 07-app-launch-database.

Activa solo el motor elegido con python cine.py. Remotion cubre interfaces, React, Lottie y Three.js. Motion Canvas permite diagramas y transformaciones vectoriales. HyperFrames sirve para líneas de tiempo HTML. Para 3D físico usa FORMA. Los comandos remotion y motion-canvas trabajan en sus propias carpetas y reciben ../Proyectos/<nombre>/Exportaciones/ como destino. Mantén los recursos y entradas de clientes fuera de Git.

Revisa la composición a tamaño de destino, los cortes y los puntos de máxima velocidad. Comprueba lectura, foco visual y continuidad. Tras validar la entrega registra fecha, archivo, formato, motor, estilo, cámara, composición y notas en el historial de la marca, si corresponde.
