# Memoria del script de procesado de imágenes

## Descripción general
Script Python (`main.py`) que procesa imágenes TIF de gafas, las exporta a múltiples tamaños y opcionalmente superpone la etiqueta `easy-click.png` en la esquina superior derecha.

## Carpetas
- `originales/` — TIFs de entrada
- `exportadas/` — salida organizada por subcarpetas según tamaño
- `easy-click.png` — overlay que se aplica a los SKUs de la lista `easy_click_names`

## Tamaños de exportación (`sizes`)
| Ancho | Alto | Carpeta | Formato | Notas |
|-------|------|---------|---------|-------|
| 40    | 40   | 40      | JPEG    | Miniatura |
| 150   | 150  | 150     | JPEG    | Miniatura |
| 300   | 300  | 300     | JPEG    | |
| 600   | 640  | 600     | JPEG    | Ratio 15:16 |
| 1024  | 1093 | 1024    | JPEG    | Ratio 15:16 — **tamaño base** |
| 1200  | 1280 | 1200    | PNG     | Ratio 15:16 — Opticalia.com (gafas) |

El ratio 15:16 se aplica a todos los tamaños a partir de 600px.

## Configuración del overlay easy-click
Todos los valores están calibrados usando **1024px como altura de referencia** (`base_overlay_size = 1024`).

El factor de escala se calcula como: `scale = height / base_overlay_size`

### Valores base (referencia 1024px de altura)
| Variable | Valor | Descripción |
|----------|-------|-------------|
| `base_overlay_size` | 1024 | Altura de referencia para el escalado |
| `base_overlay_y`    | 200  | Posición Y del overlay (distancia desde arriba) |
| `base_margin_right` | 88   | Margen derecho base → da **110px en el tamaño 1200** (scale=1.25) |

### Margen derecho resultante por tamaño
| Tamaño | Altura | Scale | margin_right |
|--------|--------|-------|--------------|
| 40     | 40     | 0.039 | ~3px         |
| 150    | 150    | 0.146 | ~13px        |
| 300    | 300    | 0.293 | ~26px        |
| 600    | 640    | 0.625 | 55px         |
| 1024   | 1093   | 1.067 | ~94px        |
| 1200   | 1280   | 1.25  | **110px**    |

### Comportamiento del overlay
- El overlay, `overlay_y` y `margin_right` se escalan **siempre proporcionalmente** con `scale = height / base_overlay_size`, para todos los tamaños.

### Tamaño resultante del overlay (easy-click.png original: 235×65px)
| Tamaño | Altura | Scale | overlay (px)   | overlay_y |
|--------|--------|-------|----------------|-----------|
| 40     | 40     | 0.039 | ~9×3           | ~8px      |
| 150    | 150    | 0.146 | ~34×10         | ~29px     |
| 300    | 300    | 0.293 | ~69×19         | ~59px     |
| 600    | 640    | 0.625 | ~147×41        | 125px     |
| 1024   | 1093   | 1.067 | ~251×69        | ~213px    |
| 1200   | 1280   | 1.25  | **294×81**     | 250px     |

## Limpieza de nombres de archivo
- `_1` al final se elimina: `GNGA0001AZL_1` → `GNGA0001AZL`
- Ceros iniciales en sufijo numérico se eliminan: `GNGA0001AZL_03` → `GNGA0001AZL_3`

## Calidad JPEG
`jpg_quality = 90`
