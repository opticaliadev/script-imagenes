🖼️ Image Processing Script

    A Python script that automatically processes TIF/TIFF images, converts them to multiple formats and resolutions, and organizes the outputs neatly into folders — all while preserving image quality and aspect ratio.
  
  🚀 Features
  
      ✅ Converts TIF/TIFF images to JPEG and PNG formats
      📐 Preserves aspect ratios (no stretching or distortion)
      📏 Generates multiple resized versions per image
      ⚙️ Optimizes file sizes without noticeable quality loss
      🗂️ Automatically organizes outputs by size in structured folders
      🏷️ Applies an "easy-click" label overlay to selected SKUs

  🧩 Requirements

    💡 On some Windows systems, you may need to install Python from the **Microsoft Store** for it to work properly.  
  
    Python 3.x
    Pillow (PIL) library
    
    Install dependencies:
      pip install Pillow

  📸 Output Sizes
  
    The script generates the following image versions:

    Size (px)	    Format        Notes
    40×40	          JPEG	      Thumbnail
    150×150	          JPEG	      Small preview
    300×300	          JPEG	      Medium preview
    600×640	          JPEG	      Standard image (15:16)
    1024×1093	      JPEG	      Large image (15:16)
    1200×1280	      PNG	      Ecommerce image (15:16)

  📁 Directory Structure

    The script automatically checks for the 'exportadas' folder and creates it (including the size folders) if it doesn’t already exist.
  
        project/
        ├── originales/        # Place your input TIF/TIFF files here
        ├── easy-click.png     # Easy-click label overlay image
        └── exportadas/        # Output folders (created automatically)
            ├── 40/            # 40x40 JPEGs
            ├── 150/           # 150x150 JPEGs
            ├── 300/           # 300x300 JPEGs
            ├── 600/           # 600x640 JPEGs
            ├── 1024/          # 1024x1093 JPEGs
            └── 1200/          # 1200x1280 PNGs

⚙️ Usage

     You can use this tool in two different ways — directly with Python, or as a compiled executable.

    🐍 Option 1: Run with Python
    Place your .tif or .tiff images in the originales/ folder.
    Run the script:
      python main.py
        or
      python3 main.py
    Processed images will appear in the exportadas/ folder, organized by size.

    💻 Option 2: Run as Executable (.exe)
    
    Navigate to the dist/ folder (created after building or downloading the executable).
    Place your .tif or .tiff images inside the originales/ folder — next to the .exe file.
    Double-click the .exe file to run the program.
    The processed images will be generated automatically in the exportadas/ folder.
    📝 Note: This mode doesn’t require Python to be installed — ideal for end users or production environments.

🔧 Configuration

    You can modify parameters directly in the script:

    Variable	          Description	                                      Default
    jpg_quality	          JPEG output quality (0–100)	                      90
    sizes	              List of output dimensions and formats	              (see code)
    input_folder	      Input directory path	                              "originales"
    output_folder	      Output base directory	                              "exportadas"
    overlay_path	      Path to the easy-click label image	              "easy-click.png"
    easy_click_names      List of TIFF filenames (without extension) that      []
                          should receive the easy-click label overlay
    base_overlay_size     Reference height used to scale the overlay           1024
    base_overlay_y        Vertical offset of the overlay at base size          300

🖌️ Processing Details

    - Uses Lanczos resampling for high-quality resizing
    - Maintains aspect ratio using the contain method
    - JPEGs are saved with optimized compression
    - PNGs are lossless but optimized for size
    - Detects the background color from the source image (pixel at 15,15) and uses it to fill the canvas

  🏷️ Easy-Click Label

    The script can overlay an "easy-click" label on specific product images. To use this feature:

    1. Place the `easy-click.png` overlay image in the project root.
    2. Add the TIFF filename (without extension) to the `easy_click_names` list in `main.py`:

       easy_click_names = [
           "PHGA0025NEG",
           "GNGA0001AZL",
       ]

    The overlay is automatically scaled proportionally for each output size and positioned
    on the right side of the image. The scaling is calibrated against a base height of 1024px.

📄 License
    
    This project is open source and available under the MIT License.
