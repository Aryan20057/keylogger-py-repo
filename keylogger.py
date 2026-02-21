import tkinter as tk
from tkinter import scrolledtext, messagebox
import pynput.keyboard
import threading
import os
from datetime import datetime

class ProfessionalActivityLogger:
    def __init__(self, root):
        self.root = root
        self.root.title("Input Monitor Pro")
        self.root.geometry("600x500")
        self.root.configure(bg="#2c3e50") # Dark theme
        
        # Internal State
        self.log_file = "activity_data.txt"
        self.is_logging = False
        self.listener = None
        self.buffer = ""
        self.interval = 5 

        self._setup_ui()
        
    def _setup_ui(self):
        """Creates a professional-looking dark mode interface."""
        # Header
        tk.Label(self.root, text="SYSTEM INPUT MONITOR", bg="#2c3e50", fg="#ecf0f1", 
                 font=("Helvetica", 16, "bold")).pack(pady=15)

        # Status Light and Label
        self.status_frame = tk.Frame(self.root, bg="#2c3e50")
        self.status_frame.pack()
        
        self.status_light = tk.Label(self.status_frame, text="●", fg="red", bg="#2c3e50", font=("Arial", 12))
        self.status_light.grid(row=0, column=0)
        
        self.status_label = tk.Label(self.status_frame, text="SYSTEM IDLE", fg="#bdc3c7", 
                                     bg="#2c3e50", font=("Helvetica", 10, "bold"))
        self.status_label.grid(row=0, column=1, padx=5)

        # Scrolled Text Section
        self.display = scrolledtext.ScrolledText(self.root, width=65, height=15, 
                                                 bg="#34495e", fg="#ffffff", insertbackground="white",
                                                 font=("Consolas", 10), state='disabled')
        self.display.pack(pady=15, padx=20)

        # Control Buttons Frame
        btn_frame = tk.Frame(self.root, bg="#2c3e50")
        btn_frame.pack(pady=10)

        self.start_btn = tk.Button(btn_frame, text="▶ START", command=self.start_logging, 
                                   bg="#27ae60", fg="white", width=12, font=("Helvetica", 10, "bold"))
        self.start_btn.grid(row=0, column=0, padx=10)

        self.stop_btn = tk.Button(btn_frame, text="■ STOP", command=self.stop_logging, 
                                  bg="#c0392b", fg="white", width=12, font=("Helvetica", 10, "bold"), state='disabled')
        self.stop_btn.grid(row=0, column=1, padx=10)

        self.clear_btn = tk.Button(btn_frame, text="🗑 CLEAR LOGS", command=self.clear_logs, 
                                   bg="#f39c12", fg="white", width=12, font=("Helvetica", 10, "bold"))
        self.clear_btn.grid(row=0, column=2, padx=10)

    def _format_key(self, key):
        """Standardizes key output."""
        try:
            return str(key.char)
        except AttributeError:
            key_map = {
                pynput.keyboard.Key.space: " ",
                pynput.keyboard.Key.enter: "\n[ENT]\n",
                pynput.keyboard.Key.backspace: " [DEL] ",
                pynput.keyboard.Key.shift: " [SHFT] ",
                pynput.keyboard.Key.tab: " [TAB] "
            }
            return key_map.get(key, f" [{str(key).replace('Key.', '')}] ")

    def on_press(self, key):
        if self.is_logging:
            formatted = self._format_key(key)
            self.buffer += formatted
            self.root.after(0, self._append_text, formatted)

    def _append_text(self, text):
        self.display.config(state='normal')
        self.display.insert(tk.END, text)
        self.display.see(tk.END)
        self.display.config(state='disabled')

    def start_logging(self):
        self.is_logging = True
        self.status_label.config(text="ACTIVE MONITORING", fg="#2ecc71")
        self.status_light.config(fg="#2ecc71")
        self.start_btn.config(state='disabled')
        self.stop_btn.config(state='normal')
        
        self.listener = pynput.keyboard.Listener(on_press=self.on_press)
        self.listener.daemon = True
        self.listener.start()
        
        # Start the 5-second auto-save loop
        self.save_to_file()

    def save_to_file(self):
        if self.is_logging:
            if self.buffer:
                with open(self.log_file, "a", encoding="utf-8") as f:
                    f.write(self.buffer)
                self.buffer = ""
            threading.Timer(self.interval, self.save_to_file).start()

    def stop_logging(self):
        self.is_logging = False
        self.status_label.config(text="SYSTEM IDLE", fg="#bdc3c7")
        self.status_light.config(fg="red")
        self.start_btn.config(state='normal')
        self.stop_btn.config(state='disabled')
        if self.listener:
            self.listener.stop()

    def clear_logs(self):
        """Clears the GUI text area and wipes the .txt file."""
        if messagebox.askyesno("Confirm Clear", "This will delete all captured data. Continue?"):
            # 1. Clear the GUI display
            self.display.config(state='normal')
            self.display.delete('1.0', tk.END)
            self.display.config(state='disabled')
            
            # 2. Wipe the local file
            with open(self.log_file, "w") as f:
                f.write(f"--- Log Cleared at {datetime.now()} ---\n")
            
            # 3. Reset internal buffer
            self.buffer = ""
            messagebox.showinfo("Cleared", "Logs have been successfully wiped.")

if __name__ == "__main__":
    root = tk.Tk()
    app = ProfessionalActivityLogger(root)
    root.mainloop()
    