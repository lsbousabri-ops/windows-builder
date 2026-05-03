import os
import tkinter as tk
from tkinter import filedialog, messagebox
import pyzipper

class AdvancedCompressor:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Secure Compressor Pro")
        self.root.geometry("500x400")
        self.root.configure(bg='#2d2d2d')
        self.selected_files = []
        self.setup_ui()
        self.root.mainloop()
    
    def setup_ui(self):
        tk.Label(self.root, text="Secure File Compressor", fg='white', bg='#2d2d2d', font=('Arial', 16)).pack(pady=10)
        tk.Button(self.root, text="Select Files to Compress", command=self.select_files, bg='#0078d4', fg='white').pack(pady=5)
        tk.Label(self.root, text="Password (optional):", fg='white', bg='#2d2d2d').pack()
        self.pw_entry = tk.Entry(self.root, show="*", width=30)
        self.pw_entry.pack(pady=5)
        tk.Button(self.root, text="Create Encrypted Archive", command=self.create_archive, bg='#107C10', fg='white').pack(pady=10)
        self.status = tk.Label(self.root, text="Ready", fg='gray', bg='#2d2d2d')
        self.status.pack(pady=10)
    
    def select_files(self):
        files = filedialog.askopenfilenames()
        self.selected_files = list(files)
        self.status.config(text=f"{len(files)} files selected")
    
    def create_archive(self):
        if not self.selected_files:
            messagebox.showerror("Error", "No files selected!")
            return
        output_file = filedialog.asksaveasfilename(defaultextension=".encrypted.zip", filetypes=[("Encrypted ZIP", "*.encrypted.zip")])
        if not output_file:
            return
        password = self.pw_entry.get().encode()
        try:
            with pyzipper.AESZipFile(output_file, 'w', compression=pyzipper.ZIP_LZMA, encryption=pyzipper.WZ_AES) as zf:
                zf.setpassword(password)
                for file in self.selected_files:
                    zf.write(file, os.path.basename(file))
            messagebox.showinfo("Success", f"Archive created!\nSaved to: {output_file}")
            self.status.config(text="Archive created successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    AdvancedCompressor()
