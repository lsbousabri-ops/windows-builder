import os
import shutil
import tempfile
import subprocess

class SystemCleaner:
    def __init__(self):
        self.cleaned_size = 0
    
    def clean_temp_files(self):
        temp_paths = [tempfile.gettempdir(), os.path.expanduser("~") + r"\AppData\Local\Temp", os.path.expanduser("~") + r"\AppData\Local\Microsoft\Windows\INetCache"]
        for path in temp_paths:
            if os.path.exists(path):
                for root, dirs, files in os.walk(path):
                    for file in files:
                        try:
                            fp = os.path.join(root, file)
                            self.cleaned_size += os.path.getsize(fp)
                            os.remove(fp)
                        except: pass
        print(f"Cleaned {self.cleaned_size / 1024 / 1024:.2f} MB of temp files")
    
    def clean_recycle_bin(self):
        try:
            subprocess.run('Clear-RecycleBin -Force', shell=True, capture_output=True)
            print("Recycle Bin emptied!")
        except:
            import ctypes
            ctypes.windll.shell32.SHEmptyRecycleBinW(None, None, 1)
    
    def clean_browser_cache(self):
        browsers = {
            "Chrome": os.path.expanduser("~") + r"\AppData\Local\Google\Chrome\User Data\Default\Cache",
            "Firefox": os.path.expanduser("~") + r"\AppData\Local\Mozilla\Firefox\Profiles"
        }
        for browser, path in browsers.items():
            if os.path.exists(path):
                try:
                    shutil.rmtree(path)
                    print(f"{browser} cache cleaned!")
                except: pass
    
    def run(self):
        print("="*50)
        print("System Cleaner Pro v1.0")
        print("="*50)
        self.clean_temp_files()
        self.clean_browser_cache()
        self.clean_recycle_bin()
        print(f"\nTotal cleaned: {self.cleaned_size / 1024 / 1024:.2f} MB")

if __name__ == "__main__":
    sc = SystemCleaner()
    sc.run()
    input("\nPress Enter to exit...")
