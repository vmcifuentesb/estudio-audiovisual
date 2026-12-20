# 📐 Ley de Legibilidad Móvil y Anti-Plantilla (Mobile-First Readability Law)

> **Regla obligatoria para todo video vertical `9:16` (`1080×1920`) producido en la agencia.**
> Un video vertical se ve en teléfonos de ~6 pulgadas (~390px lógicos de ancho: un tercio de 1080px). Todo diseño que "se ve bonito en monitor de escritorio" pero tiene textos de 14–26px **fracasa en el teléfono real**.

---

## 1. Tamaños Mínimos Obligatorios en Lienzo `1080×1920`

| Rol Tipográfico | Tamaño Mínimo | Tamaño Ideal | Regla |
| :--- | :--- | :--- | :--- |
| **Titular / Golpe Heroico** | `100px` | `130px – 240px` | Máximo 1–3 palabras por línea. Alto contraste inmediato. |
| **Número / Dato Macro** | `160px` | `220px – 360px` | Un solo número o dato por golpe (ej. `7:00`, `24H`, `12`). |
| **Caption / Frase Corta** | `52px` | `58px – 76px` | Sin cajas pesadas ni párrafos. Máximo 3–5 palabras por golpe. |
| **Texto Secundario / Macro UI** | `46px` | `52px – 68px` | **PROHIBIDO cualquier texto menor a `44px`** en `9:16`. |

---

## 2. Reglas Anti-Plantilla (Cero "SaaS Genérico")

1. **CERO Badges / Píldoras decorativas:** Prohibido llenar la pantalla de etiquetas tipo `NUEVA APP`, `PASO 01`, `CALENDARIO`, `App Store / Google Play` en cajitas repetitivas, salvo petición expresa del cliente.
2. **CERO Mockups Completos Llenos de Texto Chico:** Nunca recrees una pantalla entera con 15 campos de `16px`. En su lugar usa **Macro-UI** (zoom extremo a 1 solo elemento gigante) o **Tipografía + Fotografía Full-Bleed**.
3. **Máximo 1 Foco Visual por Escena:** El espectador en móvil tiene 0.5–1.5 segundos para entender cada corte. Si hay 4 tarjetas + 1 header + 1 caption abajo, el ojo no sabe dónde mirar.
4. **CERO Barras HUD Repetitivas:** No pegues el mismo encabezado superior + ecualizador + caja inferior de captions en todos los videos. Cada estilo artístico tiene su propia gramática visual.
5. **Los Captions son Parte del Arte:** En videos sin voz en off, o bien la **tipografía gigante es el caption mismo** (estilo *Apple "Don't Blink"*), o se integra con contraste limpio directo sobre el arte sin cajas genéricas.

---

## 3. Prueba del "Brazo Extendido" en QA Visual
Al inspeccionar cualquier still con `read_file`, pregúntate:
- ¿Se lee el **100%** del texto en pantalla reduciendo la imagen al tamaño de un teléfono en la mano?
- Si la respuesta es "no" para cualquier texto (aunque sea dentro de una UI simulada), **elimínalo o agrándalo al triple**.
