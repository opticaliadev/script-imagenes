from PIL import Image, ImageOps
import os
import re

# --- CONFIGURACIÓN ---
input_folder = "originales"
output_folder = "exportadas"
overlay_path = "easy-click.png"

# (ancho, alto, carpeta, formato)
sizes = [
    (40, 40, "40", "JPEG"),
    (150, 150, "150", "JPEG"),
    (300, 300, "300", "JPEG"),
    (600, 640, "600", "JPEG"),      # Ratio 15:16
    (1024, 1093, "1024", "JPEG"),   # Ratio 15:16
    (1200, 1280, "1200", "PNG"),      # Ratio 15:16 (Gafas para Opticalia.com)
#     (1200, 1280, "1200", "JPEG"),      # Ratio 15:16 (solo modelos para Opticalia.com)
]

jpg_quality = 90

# Nombres de fotos easy-click (nombre del archivo TIFF sin extensión)
easy_click_names = ["GNGA0010BEI", "GNGA0010CAR", "GNGA0010NEG", "GNGA0011BEI", "GNGA0011CAR", "GNGA0011NEG", "GNGA0012BEI", "GNGA0012CAR", "GNGA0012NEG", "GNGA0013CAR", "GNGA0013NEG", "GNGA0014CAR", "GNGA0014NEG", "GNGA0015CAR", "GNGA0015NEG", "TRS682910", "TRS682980", "TRS780310", "TRS780330", "TRS780510", "TRS780520", "TLGA0012CAR", "TLGA0012NEG", "TLGM0010CAR", "TLGM0010NEG", "TLGM0013NEG", "TLGM0013ORO", "TLGM0013PLT", "PHGA0023CAR", "PHGA0023NEG", "PHGA0023ROS", "PHGA0024CAR", "PHGA0024NEG", "PHGA0024ROS", "PHGA0025CAR", "PHGA0025NEG", "PHGA0026AZL", "PHGA0026CAR", "PHGA0026NEG", "PHGA0027AZL", "PHGA0027CAR", "PHGA0027NEG"]

# Valores base de la etiqueta easy-click (calibrados para 1024px de alto)
base_overlay_size = 1024
base_overlay_y = 200
base_margin_right = 88   # → 110px en tamaño 1200 (scale=1.25), proporcional al resto

# --- CREAR CARPETAS ---
folders = set([folder for _, _, folder, _ in sizes])
for folder in folders:
    os.makedirs(os.path.join(output_folder, folder), exist_ok=True)

# --- LISTAS DE RESULTADOS ---
exportadas_ok = []
exportadas_error = []

# --- LIMPIAR NUMEROS ---
def limpiar_nombre(nombre):
    """
    - Quita el '_1' si el nombre termina en '_1'
    - Quita el 0 inicial si hay un guion bajo seguido de 0 y más dígitos.
    Ejemplo: GNGA0001AZL_1 → GNGA0001AZL
    Ejemplo: GNGA0001AZL_03 → GNGA0001AZL_3
    """
    # Primero, quitar '_1' al final si existe
    nombre = re.sub(r'_1$', '', nombre)
    # Luego, quitar el 0 inicial de otros números
    nombre = re.sub(r'_(0)(\d+)$', r'_\2', nombre)
    return nombre

# --- CARGAR ETIQUETA EASY-CLICK ---
overlay_original = Image.open(overlay_path).convert("RGBA") if easy_click_names else None

# --- PROCESAR IMÁGENES ---
for filename in os.listdir(input_folder):
    if filename.lower().endswith((".tif", ".tiff")):
        input_path = os.path.join(input_folder, filename)
        print(f"📷 Procesando: {filename}")

        try:
            with Image.open(input_path) as img:
                img = img.convert("RGB")

                # Detectar color de fondo (esquina superior izquierda)
                background_color = img.getpixel((15, 15))

                # Limpiar nombre del archivo
                name_only = os.path.splitext(filename)[0]
                name_only = limpiar_nombre(name_only)

                for width, height, folder, fmt in sizes:
                    # Redimensionar manteniendo proporciones
                    resized = ImageOps.contain(img, (width, height), Image.LANCZOS)

                    # Crear lienzo del tamaño exacto deseado con color de fondo detectado
                    canvas_mode = "RGBA" if fmt == "PNG" else "RGB"
                    canvas = Image.new(canvas_mode, (width, height), background_color)

                    # Centrar imagen redimensionada
                    x = (width - resized.width) // 2
                    y = (height - resized.height) // 2
                    canvas.paste(resized, (x, y))

                    # Aplicar etiqueta easy-click si corresponde
                    original_name = os.path.splitext(filename)[0]
                    base_name = re.sub(r'_\d+$', '', original_name)
                    if base_name in easy_click_names:
                        scale = height / base_overlay_size
                        if height > base_overlay_size:
                            overlay_y = base_overlay_y
                            overlay = overlay_original.copy()
                        else:
                            overlay_y = round(base_overlay_y * scale)
                            overlay = overlay_original.resize(
                                (round(overlay_original.width * scale), round(overlay_original.height * scale)),
                                Image.LANCZOS,
                            )
                        canvas_rgba = canvas.convert("RGBA")
                        margin_right = round(base_margin_right * scale)
                        overlay_x = width - overlay.width - margin_right
                        canvas_rgba.paste(overlay, (overlay_x, overlay_y), overlay)
                        if fmt == "JPEG":
                            canvas = canvas_rgba.convert("RGB")
                        else:
                            canvas = canvas_rgba

                    # Definir ruta de salida
                    output_subfolder = os.path.join(output_folder, folder)
                    ext = "jpg" if fmt == "JPEG" else "png"
                    output_path = os.path.join(output_subfolder, f"{name_only}.{ext}")

                    # Guardar con formato correspondiente
                    if fmt == "JPEG":
                        canvas.save(output_path, fmt, quality=jpg_quality, optimize=True)
                    else:
                        canvas.save(output_path, fmt, optimize=True)

                    print(f"   ✅ Guardado: {output_path}")

                exportadas_ok.append(filename)

        except Exception as e:
            print(f"   ❌ Error al procesar {filename}: {e}")
            exportadas_error.append(f"{filename} - {e}")

# --- GUARDAR REGISTROS ---
ok_path = os.path.join(output_folder, "exportadas_ok.txt")
error_path = os.path.join(output_folder, "exportadas_error.txt")

with open(ok_path, "w", encoding="utf-8") as f:
    f.write("\n".join(exportadas_ok) if exportadas_ok else "Ninguna imagen exportada correctamente.")

with open(error_path, "w", encoding="utf-8") as f:
    f.write("\n".join(exportadas_error) if exportadas_error else "Sin errores.")

print("\n🚀 Proceso completado.")
print(f"✅ Exportadas correctamente: {len(exportadas_ok)}")
print(f"⚠️  Con errores: {len(exportadas_error)}")
print(f"📄 Se generaron los archivos:\n   - {ok_path}\n   - {error_path}")
