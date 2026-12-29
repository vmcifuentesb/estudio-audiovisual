---
name: google-flow
description: Usa Google Flow desde el navegador para preparar, generar y descargar clips con la cuenta del usuario. Úsala cuando se solicite Flow, una prueba de acceso o una toma con Flow para Estudio Audiovisual.
---

# Google Flow en el navegador

Usa la web como vía predeterminada. No instales FlowAGENT ni extensiones, ni configures un MCP. Si solo se solicita un guion o un prompt, trabaja localmente.

## Acceso y proyecto

Reutiliza una pestaña de Flow accesible o abre [Google Flow](https://labs.google/fx/tools/flow) en el navegador integrado. Si el usuario quiere iniciar sesión, muestra la pestaña y cede el control con la función de toma de control del navegador. Deja que complete la autenticación y las verificaciones de Google. Nunca solicites credenciales en el chat ni copies cookies. Si Google rechaza el navegador, ofrece la preparación local del prompt y el montaje de clips importados.

Al volver, comprueba que se vea el espacio de trabajo. Elige el proyecto indicado. Para una prueba usa un proyecto nuevo si es necesario y evita modificar trabajos existentes. No publiques ni compartas los resultados.

## Preparación y generación

En el compositor selecciona Video. Comprueba las opciones visibles de modelo, relación de aspecto, duración, número de resultados y créditos. Para una prueba propone una sola toma sin archivos privados y la opción compatible de menor coste visible. Si el usuario solicita animar una imagen, sube solo los archivos autorizados para Google.

Escribe el prompt con sujeto, acción, cámara, iluminación y sonido. Antes de generar comprueba el texto y los ajustes en pantalla. Si falta autorización para el pedido y el gasto, informa de las condiciones visibles y espera confirmación. Si no aparece el precio, dilo. No contrates planes ni compres créditos. En una prueba de acceso o vista previa detente antes de generar.

Tras el envío observa el progreso hasta obtener un clip o un error. Si se interrumpe la sesión, comprueba los resultados y la cola antes de repetir. No vuelvas a gastar créditos automáticamente.

## Entrega

Comprueba el resultado en Flow. Si se pide el archivo, usa la descarga oficial y verifica que sea accesible. Para montarlo en el estudio, guarda el clip en Proyectos/<nombre>/Montaje/Flow con un nombre de versión libre. Verifica duración, dimensiones y pistas con python cine.py ffprobe -v error -show_streams -show_format antes de entregar. Si el navegador no permite recuperar el archivo, conserva el enlace del proyecto y explica qué quedó pendiente.
