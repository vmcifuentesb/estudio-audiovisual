# AL-01 — Kinetic Strobe ("Don't Blink" · Apple / Nike)

## 1. Metadatos
- **ID:** `AL-01`
- **Motor:** Remotion (`1080×1920`, `60 fps`, `120 BPM` exactos = `30f/beat`, `15f/corchea`)
- **Duración ideal:** `15s – 30s`
- **Audio:** Percusión minimalista seca (kick, clap, finger snap, rimshot, silencio súbito + golpe de impacto). **Sin voz en off obligatoria.**

## 2. Firma Estética (Por qué es Arte y NO una Plantilla)
- **Tipografía Monumental como Protagonista Absoluta:** Palabras solas o pares de palabras a **`130px – 250px`**, ocupando todo el ancho útil del celular (`85%–92%` del frame). Imposible no leerlas.
- **Color-Blocking Duro al Beat:** Cambios instantáneos (0 frames de fade blando!) entre los 3 planos de la marca:
  1. Fondo Oscuro profundo + Texto Blanco puro.
  2. Color de Acento puro a sangre completa + Texto Blanco o Oscuro.
  3. Fondo Claro puro + Tinta Oscura / Acento.
  4. Fotografía real *full-bleed* (primeros planos dramáticos, alto contraste) intercalada en ráfagas rítmicas de 15–45 frames.
- **Geometría Física Temática (Cero Cajas SaaS):** En lugar de tarjetas con `border-radius`, usa elementos gráficos abstractos del universo de la marca (ej. para boxeo: 3 cuerdas horizontales de ring que vibran al impacto, ondas circulares de golpe, conteo gigante `3·2·1`, persianas tipográficas que se abren en corte seco).
- **Gestos Macro de Producto (1 Solo Dato Gigante):** Cuando mencionas una función de la app, NO dibujas una pantalla entera: muestras **1 solo dato monumental** (ej. `7:00 AM` a `220px` + trazo check gigante, `24H` a `300px`, `CLARO / OSCURO` dividiendo la pantalla en 2 bloques duros).

## 3. Reglas de Física & Ritmo
- **Cortes secos en beat (`0f` de crossfade)** alternados con entradas de impacto en `4–8 frames` (`spring` con `stiffness: 280, damping: 18, mass: 0.5`).
- **Flash de inversión de 2 frames** en golpes clave (silencio de 15 frames → golpe masivo).
- **Cero frames muertos:** incluso en un golpe de 30 frames, hay micro-escala continua (`1.00 → 1.04`), vibración amortiguada de impacto o barrido de línea/foto.

## 4. Lista de Exclusión Negativa
- **PROHIBIDO:** badges, píldoras, tarjetas redondeadas tipo dashboard, barras de ecualizador arriba, cajas de subtítulos separadas abajo, iconos genéricos de tiendas, texto `< 52px`.
