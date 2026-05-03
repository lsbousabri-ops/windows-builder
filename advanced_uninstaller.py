import os
import subprocess
import sys
import winreg

def get_installed_software():
    software_list = []
    uninstall_keys = [
        r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall",
        r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"
    ]
    for key_path in uninstall_keys:
        try:
            key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path, 0, winreg.KEY_READ)
            i = 0
            while True:
                try:
                    subkey_name = winreg.EnumKey(key, i)
                    subkey = winreg.OpenKey(key, subkey_name)
                    try:
                        display_name = winreg.QueryValueEx(subkey, "DisplayName")[0]
                        uninstall_string = winreg.QueryValueEx(subkey, "UninstallString")[0]
                        if display_name and "Microsoft" not in display_name:
                            software_list.append({"name": display_name, "uninstall": uninstall_string})
                    except: pass
                    winreg.CloseKey(subkey)
                    i += 1
                except WindowsError: break
            winreg.CloseKey(key)
        except: pass
    return software_list

def full_uninstall(uninstall_cmd):
    try:
        subprocess.run(uninstall_cmd, shell=True, check=True)
        return True
    except: return False

def clean_leftovers(program_name):
    folders = [
        f"C:\\Program Files\\{program_name}",
        f"C:\\Program Files (x86)\\{program_name}",
        os.path.expanduser(f"~\\AppData\\Local\\{program_name}"),
        os.path.expanduser(f"~\\AppData\\Roaming\\{program_name}")
    ]
    for folder in folders:
        if os.path.exists(folder):
            subprocess.run(f'rmdir /s /q "{folder}"', shell=True)
    subprocess.run(f'reg delete "HKCU\\Software\\{program_name}" /f', shell=True)
    subprocess.run(f'reg delete "HKLM\\Software\\{program_name}" /f', shell=True)
    return True

if __name__ == "__main__":
    print("="*50)
    print("Advanced Uninstaller Pro v1.0")
    print("="*50)
    apps = get_installed_software()
    print(f"\nFound {len(apps)} installed applications:\n")
    for i, app in enumerate(apps):
        print(f"{i+1}. {app['name']}")
    choice = input("\nSelect program to uninstall (number): ")
    try:
        idx = int(choice)-1
        app = apps[idx]
        print(f"\nUninstalling {app['name']}...")
        if full_uninstall(app['uninstall']):
            print("Uninstall completed!")
            clean_leftovers(app['name'].split()[0])
            print("Leftover files cleaned!")
        else:
            print("Uninstall failed or cancelled")
    except:
        print("Invalid selection")
    input("\nPress Enter to exit...")
