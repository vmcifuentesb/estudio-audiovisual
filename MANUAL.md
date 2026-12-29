# Manual de Estudio Audiovisual

[Volver a la portada](README.md) · [Explorar la biblioteca](biblioteca_prompts/README.md)

## Cómo hacer un pedido

Describe lo que quieres conseguir. Puedes empezar con una idea y pedir un guion antes de producir el video. Si tienes material, indica la carpeta o adjunta los archivos.

> Quiero **[resultado]** para **[público y plataforma]**. Usa **[materiales]**. Debe durar **[tiempo]** y verse en **[formato]**. Conserva **[elementos esenciales]**. Entrégame **[archivos]**.

No hace falta conocer los motores. Si aún no sabes qué estilo elegir, pide dos propuestas con sus diferencias de ritmo, encuadre y sonido. Para probar una idea antes de producirla completa, pide una muestra de cinco segundos.

## Pedidos que puedes copiar

### Editar grabaciones y referencias

**Reel con referencia**

«Analiza los primeros 15 segundos de este reel. Marca cuánto dura cada plano, dónde cambia la velocidad y cuándo aparece el texto. Aplica ese ritmo a mis ocho clips y usa mis propios títulos».

**Cortometraje con material de archivo**

«Organiza mis videos por lugar y momento del día. Prepara una selección con el nombre del archivo y los tiempos de entrada y salida. Luego monta una historia de tres minutos que empiece y termine en la estación».

**Entrevista y cortes para redes**

«Con esta entrevista y su transcripción con tiempos, elige tres respuestas que se entiendan por separado. Prepara tres cortes verticales de hasta 45 segundos con subtítulos. Conserva el sentido de cada respuesta».

### Crear videos y animaciones

**Lanzamiento de una aplicación**

«Crea un anuncio de 20 segundos en 9:16. Dedica tres segundos al problema, doce a demostrar la solución y cinco al cierre. Usa estas capturas reales y respeta los colores de la marca».

**Tutorial de TikTok**

«Abre con el resultado final. Después enseña cómo conseguirlo en tres pasos con mi grabación de pantalla. Amplía los controles pequeños y coloca los rótulos lejos de los botones de la app».

**Motion graphics y datos**

«Anima este gráfico a partir del CSV. Mantén la misma escala, destaca el mes de mayor crecimiento y cierra con una frase que se pueda comprobar con los datos».

**Producto en 3D**

«Con este modelo de una cámara, crea una vista de despiece. Separa el objetivo, el cuerpo y la batería, identifica las piezas y vuelve a ensamblarlas. Muéstrame tres encuadres antes del render final».

Si partes de fotos, especifica qué vistas o medidas tienes. Un modelo nuevo puede requerir trabajo de modelado. Una sola foto deja partes del objeto sin definir.

### Preparar versiones y reutilizar recursos

**Campaña por lotes**

«Usa mi catálogo con foto, nombre y precio. Crea una plantilla de 10 segundos, prueba el nombre más largo y el más corto y revisa que los precios coincidan antes de producir el resto».

**Adaptación de formatos**

«Del anuncio horizontal, prepara un reel 9:16 y una versión 4:5. Reencuadra cada plano, recoloca los textos y conserva el producto completo. Entrega un MP4 por formato y una copia sin rótulos».

**Sonido y accesibilidad**

«Reduce el volumen de mi música cuando haya diálogo, conserva las pausas y entrega una versión subtitulada y el archivo SRT». Aporta la pista autorizada y el texto si lo tienes. La transcripción automática, las voces y la música generada dependen de los servicios disponibles.

## Generar tomas nuevas con IA

El estudio puede crear gráficos y escenas 3D desde cero. Para generar video a partir de una descripción o una foto con un modelo de IA se necesita un generador. El estudio puede usar [Google Flow en el navegador](FLOW.md) con tu sesión y los créditos de tu cuenta. Puedes pedir una vista previa del texto y los ajustes antes de generar.

### Ejemplo de un anuncio de café de 15 segundos

| Tiempo | Imagen | Procedencia |
|---|---|---|
| 0–4 s | Amanecer sobre una finca con neblina | Clip generado en Flow |
| 4–10 s | Preparación del café y detalle del empaque | Grabación real aportada |
| 10–15 s | Producto, logo y llamada a la acción | Composición del estudio |

Puedes pedir «Escribe la instrucción para el amanecer, prepara el montaje con un espacio reservado para ese plano y usa mi grabación para que la etiqueta sea exacta».

Una instrucción para la primera toma podría ser «Plano general vertical de una finca de café al amanecer. La cámara avanza lentamente sobre las hojas. La niebla se abre y revela una montaña al fondo. Luz cálida desde la izquierda, sin texto».

1. Prepara el guion y las instrucciones de cada plano con el estudio.
2. Genera las tomas en [Google Flow](https://support.google.com/flow/answer/16353334?hl=es-419) y guarda los clips en la carpeta del proyecto.
3. Pide al estudio que seleccione los fragmentos, iguale el color, mezcle el sonido y exporte el anuncio.

**Para hacerlo desde el chat**, pide «Usa $google-flow en el navegador y prepara un plano del amanecer». FlowAGENT Pro es una alternativa opcional para el cliente MCP. Autoriza el uso de créditos solo después de revisar el texto, el modelo y las imágenes. Otra vía es implementar un plugin para la [API oficial de generación de video de Google](https://ai.google.dev/gemini-api/docs/video). Esta opción genera clips mediante la API y no implica acceso a tus proyectos de Flow. Antes de enviar material de clientes, revisa los permisos, el tratamiento de los archivos y el coste.

## Qué puedes agregar al estudio

| Recurso | Cómo aprovecharlo |
|---|---|
| Logo, paleta, tipografías y tono | Una ficha por cliente en `marcas/<slug>/` permite mantener su identidad en futuras piezas. |
| Intros, fondos, efectos, modelos y música autorizada | Guárdalos en `Biblioteca/` e indica qué proyectos pueden utilizarlos. |
| Referencias y notas de estilo | Usa `Proyectos/<nombre>/Referencias/` para indicar qué te interesa de cada ejemplo. |
| Plantillas repetibles | Define qué cambia en cada versión, por ejemplo la foto, el precio o el idioma. |
| Nuevas capacidades | Puedes solicitar un plugin para transcripción, seguimiento o generación de video. Requiere integración y pruebas antes de aparecer en el catálogo. |

## Cómo revisar y recibir el trabajo

Pide un primer corte y da cambios por tiempo. Por ejemplo, «En 00:06 prolonga el plano medio segundo. En 00:12 agranda el precio y baja la música hasta que termine la voz».

Puedes solicitar el MP4, subtítulos, pistas separadas si están disponibles y los archivos fuente del motor utilizado. Para un proyecto editable en una aplicación concreta, indica cuál desde el inicio para comprobar la compatibilidad.

Abre `Proyectos.html` para ver la galería local. Pide «Actualiza la galería» cuando agregues videos. La carpeta de cada proyecto contiene sus entregas en `Exportaciones/`. Los materiales privados se respaldan por separado y quedan fuera del repositorio público.
