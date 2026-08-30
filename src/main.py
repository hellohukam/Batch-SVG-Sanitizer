import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import threading
import queue
import os
import re
from pathlib import Path
import sys

if getattr(sys, 'frozen', False):
    ROOT_DIR = Path(sys.executable).parent
else:
    ROOT_DIR = Path(__file__).resolve().parent.parent

class SVGSanitizerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Batch SVG Sanitizer Pro")
        self.geometry("600x450")
        self.configure(bg="#2c3e50")

        self.ui_queue = queue.Queue()
        self.cancel_event = threading.Event()
        self.running = False

        self._setup_ui()
        self._pump_ui_queue()

    def _setup_ui(self):
        main_frame = tk.Frame(self, bg="#2c3e50", padx=20, pady=20)
        main_frame.pack(fill="both", expand=True)

        lbl_title = tk.Label(main_frame, text="Batch SVG Sanitizer", font=("Segoe UI", 16, "bold"), bg="#2c3e50", fg="white")
        lbl_title.pack(pady=(0, 20))

        # Target Folder
        frame_in = tk.Frame(main_frame, bg="#2c3e50")
        frame_in.pack(fill="x", pady=10)
        lbl_in = tk.Label(frame_in, text="SVG Directory:", bg="#2c3e50", fg="white", font=("Segoe UI", 10))
        lbl_in.pack(side="left")
        self.str_in = tk.StringVar(value="")
        entry_in = tk.Entry(frame_in, textvariable=self.str_in, font=("Segoe UI", 10), state="readonly", width=38)
        entry_in.pack(side="left", padx=10)
        btn_browse_in = tk.Button(frame_in, text="Browse", command=self.browse_in)
        btn_browse_in.pack(side="left")

        # Controls
        frame_ctrl = tk.Frame(main_frame, bg="#2c3e50")
        frame_ctrl.pack(fill="x", pady=15)

        self.btn_start = tk.Button(frame_ctrl, text="✨ SANITIZE & OPTIMIZE", font=("Segoe UI", 11, "bold"), bg="#27ae60", fg="white", command=self.start_sanitizing)
        self.btn_start.pack(side="left", fill="x", expand=True, padx=(0, 5))

        self.btn_cancel = tk.Button(frame_ctrl, text="■ STOP", font=("Segoe UI", 11, "bold"), bg="#c0392b", fg="white", state="disabled", command=self.stop_sanitizing)
        self.btn_cancel.pack(side="left", fill="x", expand=True, padx=(5, 0))

        # Progress and Log
        self.progress = ttk.Progressbar(main_frame, orient="horizontal", mode="determinate")
        self.progress.pack(fill="x", pady=(10, 5))

        self.log_box = tk.Text(main_frame, height=8, font=("Consolas", 9), bg="#1e272e", fg="#d2dae2")
        self.log_box.pack(fill="both", expand=True)

    def browse_in(self):
        folder = filedialog.askdirectory()
        if folder:
            self.str_in.set(folder)

    def log(self, message):
        self.ui_queue.put(("log", message))

    def _pump_ui_queue(self):
        try:
            while True:
                msg_type, data = self.ui_queue.get_nowait()
                if msg_type == "log":
                    self.log_box.insert(tk.END, data + "\n")
                    self.log_box.see(tk.END)
                elif msg_type == "progress":
                    self.progress["value"] = data
                elif msg_type == "progress_max":
                    self.progress["maximum"] = data
                elif msg_type == "finish":
                    self.btn_start.config(state="normal", text="✨ SANITIZE & OPTIMIZE", bg="#27ae60")
                    self.btn_cancel.config(state="disabled")
                    self.running = False
        except queue.Empty:
            pass
        finally:
            self.after(100, self._pump_ui_queue)

    def start_sanitizing(self):
        target_dir = self.str_in.get()
        if not target_dir or not os.path.isdir(target_dir):
            messagebox.showwarning("Warning", "Please select a valid directory.")
            return

        self.running = True
        self.cancel_event.clear()
        self.btn_start.config(state="disabled", text="Sanitizing...", bg="#7f8c8d")
        self.btn_cancel.config(state="normal")
        self.log_box.delete("1.0", tk.END)
        self.progress["value"] = 0

        threading.Thread(target=self._sanitize_thread, args=(Path(target_dir),), daemon=True).start()

    def stop_sanitizing(self):
        if self.running:
            self.cancel_event.set()
            self.log("[!] Stop requested...")
            self.btn_cancel.config(state="disabled", text="Stopping...")

    def _sanitize_svg(self, svg_content):
        # 1. Remove XML declaration if exists
        svg_content = re.sub(r'<\?xml.*?\?>', '', svg_content, flags=re.IGNORECASE)
        # 2. Remove DOCTYPE
        svg_content = re.sub(r'<!DOCTYPE.*?>', '', svg_content, flags=re.IGNORECASE | re.DOTALL)
        # 3. Remove metadata, title, desc
        svg_content = re.sub(r'<metadata.*?>.*?</metadata>', '', svg_content, flags=re.IGNORECASE | re.DOTALL)
        svg_content = re.sub(r'<title.*?>.*?</title>', '', svg_content, flags=re.IGNORECASE | re.DOTALL)
        svg_content = re.sub(r'<desc.*?>.*?</desc>', '', svg_content, flags=re.IGNORECASE | re.DOTALL)
        # 4. Remove comments
        svg_content = re.sub(r'<!--.*?-->', '', svg_content, flags=re.DOTALL)
        # 5. Remove unnecessary namespaces (like sodipodi, inkscape, sketch)
        svg_content = re.sub(r'xmlns:(sodipodi|inkscape|sketch)="[^"]*"', '', svg_content)
        svg_content = re.sub(r'(sodipodi|inkscape|sketch):[a-zA-Z0-9\-]+="[^"]*"', '', svg_content)
        # 6. Remove blank spaces between tags
        svg_content = re.sub(r'>\s+<', '><', svg_content)
        
        # 7. Add path closure to unclosed path directives 'Z' or 'z' if needed (basic)
        # This is a bit complex for regex, so we'll just fix unclosed attributes
        return svg_content.strip()

    def _sanitize_thread(self, target_dir):
        try:
            files = []
            for p in target_dir.rglob("*.svg"):
                if not p.name.endswith("_optimized.svg"):
                    files.append(p)
            
            if not files:
                self.log("[-] No raw SVG files found in directory.")
                return

            self.ui_queue.put(("progress_max", len(files)))
            self.log(f"[*] Found {len(files)} SVGs. Starting optimization...")

            success_count = 0
            bytes_saved = 0

            out_dir = target_dir / "Optimized_SVGs"
            out_dir.mkdir(exist_ok=True)

            for idx, f in enumerate(files, 1):
                if self.cancel_event.is_set():
                    self.log("[!] Aborted.")
                    break
                
                try:
                    with open(f, "r", encoding="utf-8") as fr:
                        content = fr.read()
                    
                    orig_size = len(content.encode('utf-8'))
                    new_content = self._sanitize_svg(content)
                    new_size = len(new_content.encode('utf-8'))
                    
                    if new_size < orig_size:
                        bytes_saved += (orig_size - new_size)
                    
                    dest_file = out_dir / f.name
                    with open(dest_file, "w", encoding="utf-8") as fw:
                        fw.write(new_content)
                    
                    success_count += 1
                except Exception as e:
                    self.log(f"[-] Failed to sanitize {f.name}: {e}")

                if idx % 5 == 0:
                    self.ui_queue.put(("progress", idx))

            self.ui_queue.put(("progress", len(files)))
            self.log(f"\n[+] Optimized {success_count}/{len(files)} SVGs!")
            self.log(f"[+] Total bytes saved: {bytes_saved / 1024:.2f} KB")
        except Exception as e:
            self.log(f"[-] Pipeline stopped: {e}")
        finally:
            self.ui_queue.put(("finish", None))
            self.log("[*] Task Completed.")

if __name__ == "__main__":
    app = SVGSanitizerApp()
    app.mainloop()
