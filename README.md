🖼️ Image Processing Script

    A Python script that automatically processes TIF/TIFF images, converts them to multiple formats and resolutions, and organizes the outputs neatly into folders — all while preserving image quality and aspect ratio.
  
  🚀 Features
  
      ✅ Converts TIF/TIFF images to JPEG and PNG formats
      📐 Preserves aspect ratios (no stretching or distortion)
      📏 Generates multiple resized versions per image
      ⚙️ Optimizes file sizes without noticeable quality loss
      🗂️ Automatically organizes outputs by size in structured folders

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
    600×400	          JPEG	      Standard image
    1024×640	      JPEG	      Large image
    960×1200	      PNG	      Ecommerce image

  📁 Directory Structure

    The script automatically checks for the 'exportadas' folder and creates it (including the size folders) if it doesn’t already exist.
  
        project/
        ├── originales/        # Place your input TIF/TIFF files here
        └── exportadas/        # Output folders (created automatically)
            ├── 40/            # 40x40 JPEGs
            ├── 150/           # 150x150 JPEGs
            ├── 300/           # 300x300 JPEGs
            ├── 600/           # 600x400 JPEGs
            ├── 1024/          # 1024x640 JPEGs
            └── 1200/          # 960x1200 PNGs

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

    Variable	      Description	                                  Default
    jpg_quality	      JPEG output quality (0–100)	                  90
    sizes	          List of output dimensions and formats	          (see code)
    input_folder	  Input directory path	                          "originales"
    output_folder	  Output base directory	                          "exportadas"

🖌️ Processing Details

    - Uses Lanczos resampling for high-quality resizing
    - Maintains aspect ratio using the contain method
    - JPEGs are saved with optimized compression
    - PNGs are lossless but optimized for size

📄 License
    
    This project is open source and available under the MIT License.
