# Google Flow · plugin 9

[Portada](README.md) · [Manual](MANUAL.md)

## Desde el navegador (opción predeterminada)

Pide «Usa $google-flow para preparar una toma vertical de una finca de café al amanecer. Muéstrame el pedido y el coste antes de generar».

La [skill del estudio](.agents/skills/google-flow/SKILL.md) usa la interfaz web de [Google Flow](https://labs.google/fx/tools/flow). Inicia sesión tú mismo en la pestaña que abre el asistente. El acceso depende de que Google acepte ese navegador. El estudio puede revisar las opciones disponibles, preparar la toma y, con autorización, solicitarla con los créditos de tu cuenta. La disponibilidad de descarga depende del navegador.

## Importación automática de descargas

El gestor local revisa Descargas cada cuatro segundos mientras está activo. Requiere Python 3.11 o superior, FFmpeg y FFprobe en PATH. Si el navegador bloquea la descarga, el gestor queda a la espera del MP4 local.

Para un proyecto existente, registra una frase distintiva del nombre de descarga o el identificador que aparece en el archivo. Puedes repetir `--alias`. El registro sustituye las reglas anteriores del proyecto. La resolución y la duración son filtros opcionales para todas sus tomas.

```powershell
python cine.py recursos registrar Demo_del_Rio --alias "Camera above river" --tamano 720 1280 --segundos 8
python cine.py recursos vigilar
```

Un solo monitor atiende todos los proyectos registrados. También reconoce el nombre del proyecto en el MP4. Ignora nombres sin coincidencia o ambiguos. Elige nombres distintivos porque revisa también archivos anteriores. Puedes indicar otra carpeta con `--entrada`.

Tras dos lecturas estables y la decodificación completa, guarda una copia en `Proyectos/Demo_del_Rio/Montaje/Flow/Escena_001.mp4`. El JSON contiguo registra el origen, la duración, las pistas y la huella SHA-256 para detectar duplicados dentro del proyecto. Conserva el original en Descargas.

Consulta `python cine.py recursos estado` desde otra terminal. Usa `python cine.py recursos detener` para cerrar el monitor y `python cine.py recursos escanear` para una revisión puntual con el monitor detenido. Tras reiniciar Windows, vuelve a iniciar la vigilancia.

### Extensión local de Chrome

1. Registra el proyecto como se indica arriba. Incluye el enlace de su proyecto de Flow en `Brief.md` para reconocer archivos con nombres genéricos. Usa un único proyecto de destino por enlace.
2. Ejecuta `python cine.py recursos extension`. Se genera una copia privada en `.local/flow-chrome` con los nombres, alias e identificadores registrados. Mantén esa carpeta fuera de Git.
3. En Chrome abre `chrome://extensions`, activa **Modo de desarrollador**, pulsa **Cargar descomprimida** y selecciona la carpeta generada. Comprueba el proyecto en el panel de la extensión. Tras cambiar las reglas o el código, vuelve a generar la carpeta y pulsa **Recargar** en Chrome.
4. Con el gestor activo, inicia la descarga oficial de un MP4 en Flow. Chrome debe guardar en la misma carpeta que vigila el gestor. Comprueba la importación con `python cine.py recursos estado`.

La extensión solicita el permiso de descargas, que permite observar las descargas del perfil. Solo propone un nombre para MP4 con referencia de origen de Flow, fuera de incógnito y sin otra extensión como iniciadora. Si Chrome comunica la ruta del proyecto, usa su identificador. Si solo comunica el origen, necesita un alias en el nombre. Ante conflicto o falta de referencia, conserva el nombre original. El gestor sigue aplicando sus propias reglas de nombres a los archivos locales.

La extensión no inicia descargas, no lee cookies ni envía datos. No puede recuperar un archivo bloqueado o cambiar las confirmaciones del navegador. Para desactivarla, usa el interruptor en `chrome://extensions`.

## Alternativa opcional por terminal

Los comandos de terminal que siguen corresponden al adaptador MCP. Su estado es independiente de la sesión en el navegador.

El estudio incluye un cliente MCP para FlowAGENT. El proveedor, la extensión de Chrome y la licencia se obtienen por separado. El cliente arranca el servidor MCP por entrada y salida estándar cuando se solicita una operación. No registra un servidor global en Codex.

## Pruébalo sin cuenta ni créditos

Desde la raíz, crea un proyecto nuevo o sustituye Cafe por uno que ya tengas.

~~~sh
python cine.py nuevo Cafe
python cine.py flow estado
python cine.py flow video Cafe --texto "Travelling lento sobre una finca de café al amanecer" --modelo lite --formato 9:16
~~~

El último comando muestra el pedido y su destino sin instalar, conectar ni enviar nada. También puedes pedir «Prepara una toma vertical en Flow para Cafe, muéstrame el pedido y espera mi aprobación». Para animar una imagen guarda el archivo en Proyectos/Cafe/Referencias y añade por ejemplo `--imagen taza.png`. El cliente admite una imagen inicial y un clip por pedido.

## Por qué se eligió FlowAGENT

Ambos proveedores son independientes de Google. La comparación se basa en sus declaraciones y en una revisión estática parcial del paquete de FlowAGENT 1.4.14. No se ha auditado una sesión real ni verificado que el código de la tienda coincida con el incluido en el paquete.

| Aspecto | FlowAGENT | MCP for Google Flow |
|---|---|---|
| Conexión | Servidor local y extensión que actúa sobre la pestaña de Flow | Extensión y servidor remoto de Prime Automator |
| Datos | El proveedor declara que las instrucciones y archivos circulan entre equipo, navegador y Google | El servicio conserva órdenes recientes con texto, estado, nombres de referencias y vistas previas de imágenes |
| Condiciones | La generación por MCP requiere Pro | El control por IA requiere Pro o prueba habilitada |
| Riesgo relevante | Permisos de depuración, descargas y almacenamiento en Chrome. El puente local admite solicitudes de extensiones | Un intermediario adicional procesa las órdenes y mantiene conexiones autorizadas |

Se priorizó mantener los pedidos fuera de un servidor intermediario. La extensión de FlowAGENT tiene permisos potentes. El paquete consulta actualizaciones de selectores y contiene validación remota para algunas licencias aunque su política describe verificaciones locales. Usa un perfil de Chrome dedicado con solo las extensiones necesarias. Comprueba los términos y permisos vigentes antes de usar materiales de terceros.

Fuentes del proveedor para [FlowAGENT](https://chromewebstore.google.com/detail/flowagent/dienlhpcdmbflfnljhpnhdackigmgacd) y su [política de privacidad](https://flowagent.master401200.workers.dev/privacy). Documentación de [MCP for Google Flow](https://chromewebstore.google.com/detail/mcp-for-google-flow/hdhdkocdjpghppjicolaapkgmmcaeooi) y su [política de privacidad](https://primeautomator.com/mcp-privacy).

## Activación voluntaria

1. Revisa los términos de FlowAGENT y comprueba que tu plan permite usar MCP. La licencia del conector es independiente de los créditos de Google Flow.
2. Solo si decides instalarlo, usa Node.js 20 o superior y npm. Ejecuta `python cine.py instalar flow`. El instalador descarga el paquete del proveedor, comprueba la huella SHA-256 fijada en el catálogo e instala en .local/flow sin scripts de npm. Si la huella cambia, se detiene. La huella identifica el paquete revisado y no acredita la identidad del autor.
3. Ejecuta `python cine.py flow probar` para comprobar la negociación MCP sin generar contenido. El diagnóstico general solo incluye esta prueba cuando hay un proveedor instalado.
4. Añade la extensión desde la tienda indicada y activa tu licencia con el proveedor. Nunca pegues claves, cookies ni contraseñas en el chat o el repositorio. Abre [Google Flow](https://flow.google.com/) en una sola pestaña visible con la cuenta y el proyecto de destino. Compruébalos en pantalla antes de enviar.
5. Ejecuta `python cine.py flow estado`. Con el proveedor instalado la consulta puede iniciar un puente en segundo plano en 127.0.0.1. Repite la consulta cuando la extensión esté conectada. El estado comprueba señales del puente, no certifica tu identidad ni garantiza el saldo disponible.

## Envío y seguimiento

Revisa el texto, la imagen, el modelo y el coste en Flow. Solo tras autorizar el uso de créditos añade `--usar-creditos` al comando de vista previa. Los modelos aceptados por el adaptador son lite, fast, quality y omni, sujetos a disponibilidad. Puedes elegir 9:16 o 16:9.

El cliente solicita una sola generación y devuelve un identificador. Consulta `python cine.py flow trabajo ID` sustituyendo ID por el identificador recibido. Si hay una interrupción, revisa primero la cola en Flow para no repetir un cargo. El destino solicitado es Proyectos/Cafe/Montaje/Flow. Comprueba el archivo antes de editarlo.

La variable CINE_OFFLINE=1 impide instalar o enviar solicitudes mediante este adaptador. No detiene procesos que ya estén activos ni controla el tráfico de Chrome. La licencia, el historial local y la extensión se gestionan con el proveedor.
