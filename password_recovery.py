import os
import sqlite3
import json
import csv
import win32crypt

class PasswordRecovery:
    def __init__(self):
        self.results = []
    
    def get_chrome_passwords(self):
        chrome_path = os.path.expanduser("~") + r"\AppData\Local\Google\Chrome\User Data\Default\Login Data"
        if os.path.exists(chrome_path):
            conn = sqlite3.connect(chrome_path)
            cursor = conn.cursor()
            cursor.execute("SELECT origin_url, username_value, password_value FROM logins")
            for row in cursor.fetchall():
                url, username, encrypted_pw = row
                try:
                    decrypted = win32crypt.CryptUnprotectData(encrypted_pw)[1].decode()
                    self.results.append({"browser": "Chrome", "url": url, "username": username, "password": decrypted})
                except: pass
            conn.close()
    
    def get_firefox_passwords(self):
        firefox_path = os.path.expanduser("~") + r"\AppData\Roaming\Mozilla\Firefox\Profiles"
        if os.path.exists(firefox_path):
            for profile in os.listdir(firefox_path):
                if ".default" in profile:
                    logins_path = os.path.join(firefox_path, profile, "logins.json")
                    if os.path.exists(logins_path):
                        with open(logins_path, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                            for entry in data.get("logins", []):
                                self.results.append({"browser": "Firefox", "url": entry.get("hostname"), "username": entry.get("encryptedUsername"), "password": entry.get("encryptedPassword")})
    
    def export_to_csv(self):
        filename = "recovered_passwords.csv"
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=["browser", "url", "username", "password"])
            writer.writeheader()
            writer.writerows(self.results)
        return filename
    
    def run(self):
        print("="*50)
        print("Password Recovery Pro v1.0")
        print("="*50)
        print("\nRecovering passwords from browsers...\n")
        self.get_chrome_passwords()
        self.get_firefox_passwords()
        print(f"Found {len(self.results)} passwords!")
        csv_file = self.export_to_csv()
        print(f"\nPasswords saved to: {csv_file}")
        for r in self.results:
            print(f"\n[{r['browser']}] {r['url']}\n  Username: {r['username']}\n  Password: {r['password']}")

if __name__ == "__main__":
    pr = PasswordRecovery()
    pr.run()
    input("\nPress Enter to exit...")
