"""
Sticky Notepad - A Windows notepad that stays on top of other windows
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox


class StickyNotepad:
    def __init__(self, root):
        self.root = root
        self.root.title("📌 Sticky Notepad")
        self.root.geometry("400x350")
        self.root.configure(bg="#2b2b2b")
        
        # Start with always-on-top enabled
        self.is_sticky = True
        self.root.attributes("-topmost", True)
        
        # Current file path
        self.current_file = None
        
        self._create_ui()
        
    def _create_ui(self):
        # Top control bar
        control_frame = tk.Frame(self.root, bg="#1e1e1e", pady=5, padx=5)
        control_frame.pack(fill=tk.X)
        
        # Sticky toggle button
        self.sticky_btn = tk.Button(
            control_frame,
            text="📌 Sticky: ON",
            command=self.toggle_sticky,
            bg="#4a9f4a",
            fg="white",
            activebackground="#3d8b3d",
            activeforeground="white",
            relief=tk.FLAT,
            padx=10,
            pady=3,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2"
        )
        self.sticky_btn.pack(side=tk.LEFT)
        
        # Opacity slider
        opacity_label = tk.Label(
            control_frame,
            text="Opacity:",
            bg="#1e1e1e",
            fg="#aaaaaa",
            font=("Segoe UI", 9)
        )
        opacity_label.pack(side=tk.LEFT, padx=(15, 5))
        
        self.opacity_slider = ttk.Scale(
            control_frame,
            from_=0.3,
            to=1.0,
            value=1.0,
            orient=tk.HORIZONTAL,
            length=80,
            command=self.change_opacity
        )
        self.opacity_slider.pack(side=tk.LEFT)
        
        # File buttons
        btn_frame = tk.Frame(control_frame, bg="#1e1e1e")
        btn_frame.pack(side=tk.RIGHT)
        
        save_btn = tk.Button(
            btn_frame,
            text="💾",
            command=self.save_file,
            bg="#3a3a3a",
            fg="white",
            relief=tk.FLAT,
            padx=8,
            font=("Segoe UI", 10),
            cursor="hand2"
        )
        save_btn.pack(side=tk.LEFT, padx=2)
        
        open_btn = tk.Button(
            btn_frame,
            text="📂",
            command=self.open_file,
            bg="#3a3a3a",
            fg="white",
            relief=tk.FLAT,
            padx=8,
            font=("Segoe UI", 10),
            cursor="hand2"
        )
        open_btn.pack(side=tk.LEFT, padx=2)
        
        new_btn = tk.Button(
            btn_frame,
            text="📄",
            command=self.new_file,
            bg="#3a3a3a",
            fg="white",
            relief=tk.FLAT,
            padx=8,
            font=("Segoe UI", 10),
            cursor="hand2"
        )
        new_btn.pack(side=tk.LEFT, padx=2)
        
        # Text area with scrollbar
        text_frame = tk.Frame(self.root, bg="#2b2b2b")
        text_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        scrollbar = ttk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text_area = tk.Text(
            text_frame,
            wrap=tk.WORD,
            bg="#1e1e1e",
            fg="#e0e0e0",
            insertbackground="#ffffff",
            selectbackground="#4a6fa5",
            selectforeground="#ffffff",
            font=("Consolas", 11),
            relief=tk.FLAT,
            padx=10,
            pady=10,
            undo=True
        )
        self.text_area.pack(fill=tk.BOTH, expand=True)
        
        scrollbar.config(command=self.text_area.yview)
        self.text_area.config(yscrollcommand=scrollbar.set)
        
        # Status bar
        self.status_bar = tk.Label(
            self.root,
            text="Ready | Press Ctrl+S to save",
            bg="#1e1e1e",
            fg="#666666",
            anchor=tk.W,
            padx=10,
            font=("Segoe UI", 8)
        )
        self.status_bar.pack(fill=tk.X)
        
        # Keyboard shortcuts
        self.root.bind("<Control-s>", lambda e: self.save_file())
        self.root.bind("<Control-o>", lambda e: self.open_file())
        self.root.bind("<Control-n>", lambda e: self.new_file())
        self.root.bind("<Control-t>", lambda e: self.toggle_sticky())
        
    def toggle_sticky(self):
        """Toggle the always-on-top behavior"""
        self.is_sticky = not self.is_sticky
        self.root.attributes("-topmost", self.is_sticky)
        
        if self.is_sticky:
            self.sticky_btn.config(text="📌 Sticky: ON", bg="#4a9f4a")
            self.status_bar.config(text="Sticky mode enabled - Window stays on top")
        else:
            self.sticky_btn.config(text="📌 Sticky: OFF", bg="#666666")
            self.status_bar.config(text="Sticky mode disabled - Normal window behavior")
            
    def change_opacity(self, value):
        """Change window transparency"""
        self.root.attributes("-alpha", float(value))
        
    def new_file(self):
        """Create a new empty note"""
        if self.text_area.get("1.0", tk.END).strip():
            if not messagebox.askyesno("New File", "Clear current content?"):
                return
        self.text_area.delete("1.0", tk.END)
        self.current_file = None
        self.root.title("📌 Sticky Notepad")
        self.status_bar.config(text="New file created")
        
    def open_file(self):
        """Open a text file"""
        file_path = filedialog.askopenfilename(
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                self.text_area.delete("1.0", tk.END)
                self.text_area.insert("1.0", content)
                self.current_file = file_path
                self.root.title(f"📌 {file_path.split('/')[-1]}")
                self.status_bar.config(text=f"Opened: {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to open file: {e}")
                
    def save_file(self):
        """Save the current note"""
        if self.current_file:
            file_path = self.current_file
        else:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
            )
        
        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(self.text_area.get("1.0", tk.END))
                self.current_file = file_path
                self.root.title(f"📌 {file_path.split('/')[-1]}")
                self.status_bar.config(text=f"Saved: {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {e}")


def main():
    root = tk.Tk()
    
    # Set window icon (optional - uses default if not found)
    try:
        root.iconbitmap(default="")
    except:
        pass
    
    app = StickyNotepad(root)
    root.mainloop()


if __name__ == "__main__":
    main()
