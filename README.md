# Batch SVG Sanitizer Pro

A powerful vector optimization utility designed to drastically shrink SVG file sizes for production and web deployment.

## Features
* **Metadata Stripping:** Removes bloated `<metadata>`, `<desc>`, and `<title>` tags often left by design tools like Illustrator or Figma.
* **Namespace Cleaning:** Strips proprietary namespaces (e.g., `sodipodi:`, `inkscape:`, `sketch:`) that are useless for the web.
* **Whitespace Minimization:** Removes unnecessary comments, DOCTYPEs, XML declarations, and inter-tag whitespace.
* **Batch Processing:** Point it at a folder and it will quickly optimize all `.svg` files inside.
* **Thread-Safe GUI:** Responsive interface with progress tracking, storage-saved metrics, and a safe abort button.

## Usage
1. Open `BatchSVGSanitizer.exe`.
2. Browse and select your `SVG Directory`.
3. Click **SANITIZE & OPTIMIZE**.
4. The cleaned SVGs will be exported to a new `Optimized_SVGs/` folder within the target directory.
