# Batch SVG Sanitizer Pro

[![GitHub Release](https://img.shields.io/github/v/release/hellohukam/Batch-SVG-Sanitizer?color=1abc9c&logo=github)](https://github.com/hellohukam/Batch-SVG-Sanitizer/releases)
[![Platform](https://img.shields.io/badge/platform-Windows%20x64-blue.svg)](https://github.com/hellohukam/Batch-SVG-Sanitizer/releases)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A high-performance standalone Windows desktop utility for designers, web developers, and SVG artists to sanitize, clean, and compress vector SVG files in bulk for web deployment and production stock workflows.

---

## Key Features

- **Metadata & Editor Junk Stripping**: Removes bloated `<metadata>`, `<desc>`, `<title>`, Adobe Illustrator XML tags, CorelDraw data, and Figma artifacts.
- **Namespace & Proprietary Tag Cleaning**: Strips non-standard namespaces and vendor tags (`sodipodi:`, `inkscape:`, `sketch:`, `i:pgf`, etc.).
- **Minification & Precision Optimization**: Strips XML comments, doctype declarations, unused attributes, and minimizes inter-tag whitespace without visual distortion.
- **Batch Processing**: Recursively processes and optimizes hundreds of SVG files in seconds.
- **Thread-Safe Modern GUI**: Features an intuitive dark-themed Tkinter interface, realtime file savings analytics, progress bar, and safe abort control.
- **Standalone Portable Binary**: Runs instantly on Windows 10/11 x64 with no Python runtime or external dependencies.

---

## Quick Start (Pre-built Binary)

1. Download `BatchSVGSanitizer.exe` from the [Releases](https://github.com/hellohukam/Batch-SVG-Sanitizer/releases) page.
2. Run `BatchSVGSanitizer.exe`.
3. Choose your **SVG Directory** containing vector graphics.
4. Click **SANITIZE & OPTIMIZE**.
5. Sanitized SVGs are saved to a dedicated `Optimized_SVGs/` folder within the target directory.

---

## Running from Source

### Prerequisites
- Python 3.10+

### Installation

```bash
# Clone the repository
git clone https://github.com/hellohukam/Batch-SVG-Sanitizer.git
cd Batch-SVG-Sanitizer

# Install build dependencies
pip install pyinstaller
```

### Run Application
```bash
python src/main.py
```

---

## Building Standalone Executable

To compile into a standalone Windows `.exe` using PyInstaller:

```bash
pyinstaller BatchSVGSanitizer.spec
```

The resulting executable will be saved in the `dist/` directory.

---

## Technical Stack

- **GUI Framework**: Tkinter / TTK
- **XML/SVG Engine**: Python Standard Library `xml.etree.ElementTree` & Regex sanitizer
- **Compiler**: PyInstaller

---

## License & Author

Developed and maintained by [hellohukam](https://github.com/hellohukam). Released under the MIT License.
