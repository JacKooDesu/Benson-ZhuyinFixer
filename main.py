# Decompiled with PyLingual (https://pylingual.io)
# Internal filename: 'ZhuyinFixer.py'
# Bytecode version: 3.13.0rc3 (3571)
# Source timestamp: 1970-01-01 00:00:00 UTC (0)

import os
import sys
import requests
import time
import pyperclip
import keyboard
import threading
import subprocess
import winsound
import ctypes
import winreg
from tkinter import Tk, simpledialog, messagebox
from pystray import Icon, Menu, MenuItem
from PIL import Image
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except:
    pass
def get_asset_path(relative_path):
    # irreducible cflow, using cdg fallback
    """取得內部資源路徑"""
    # ***<module>.get_asset_path: Failure: Compilation Error
    base_path = sys._MEIPASS
        return os.path.join(base_path, relative_path)
        except Exception:
            base_path = os.path.dirname(os.path.abspath(__file__))
def get_data_path(relative_path):
    """取得外部資料路徑 (只剩下序號，沒有記帳本了)"""
    # ***<module>.get_data_path: Failure: Different bytecode
    base_path = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)
PROXY_URL = 'https://bensonsoftwarestudio-58277340304.asia-east1.run.app'
class ZhuyinFixerApp:
    # ***<module>.ZhuyinFixerApp: Failure detected at line number 115 and instruction offset 90: Different bytecode
    def __init__(self):
        self.license_file = get_data_path('license.txt')
        self.sound_file = get_asset_path('click.wav')
        self.logo_file = get_asset_path('logo.ico')
        self.hw_id = self.get_hw_id()
        self.license_key = self.load_license()
        self.session = requests.Session()
        self.app_name = '注音救星'
        self.is_pro = False
        self.remain_quota = 50
        self.has_custom_sound = os.path.exists(self.sound_file)
        self.reg_path = 'Software\\Microsoft\\Windows\\CurrentVersion\\Run'
        self.reg_name = 'ZhuyinFixerApp'
        threading.Thread(target=self._check_status_silently, daemon=True).start()
    def load_license(self):
        # irreducible cflow, using cdg fallback
        # ***<module>.ZhuyinFixerApp.load_license: Failure: Compilation Error
        if os.path.exists(self.license_file):
            pass
        with open(self.license_file, 'r', encoding='utf-8') as f:
            content = f.read().strip()
            return content if content else None
                    return '未登錄'
                            return '未登錄'
    def get_hw_id(self):
        # irreducible cflow, using cdg fallback
        # ***<module>.ZhuyinFixerApp.get_hw_id: Failure: Compilation Error
        return subprocess.check_output('wmic csproduct get uuid').decode().split('\n')[1].strip()
                return 'unknown_device'
    def _check_status_silently(self):
        # irreducible cflow, using cdg fallback
        # ***<module>.ZhuyinFixerApp._check_status_silently: Failure: Compilation Error
        max_retries = 3
        for attempt in range(max_retries):
            pass
        payload = {'text': ' ', 'hw_id': self.hw_id, 'license_key': self.license_key}
        resp = self.session.post(f'{PROXY_URL}/translate', json=payload, timeout=5)
        data = resp.json()
        if resp.status_code == 200:
            self.is_pro = data.get('is_pro', self.license_key!= '未登錄')
            self.app_name = '注音救星 Pro' if self.is_pro else '注音救星'
            if 'remain_quota' in data:
                self.remain_quota = data['remain_quota']
        else:
            if resp.status_code == 401:
                self.license_key = '未登錄'
                if os.path.exists(self.license_file):
                    os.remove(self.license_file)
                self.is_pro = False
                self.app_name = '注音救星'
        self.update_tray()
        break
        except Exception as e:
            pass
        time.sleep(5) if attempt < max_retries - 1 else None
    def on_fix(self):
        threading.Thread(target=self._logic, daemon=True).start()
    def _logic(self):
        # irreducible cflow, using cdg fallback
        # ***<module>.ZhuyinFixerApp._logic: Failure: Compilation Error
        text = pyperclip.copy('')
        if not text:
            return None
        payload = {'text': text, 'hw_id': self.hw_id, 'license_key': self.license_key}
        response = self.session.post(f'{PROXY_URL}/translate', json=payload, timeout=10)
        data = response.json()
        if response.status_code == 200:
            fixed_text = data.get('fixed_text')
            pyperclip.copy(fixed_text) if fixed_text else None
                time.sleep(0.01)
                keyboard.press_and_release('ctrl+v')
                winsound.PlaySound(self.sound_file, winsound.SND_FILENAME | winsound.SND_ASYNC) if self.has_custom_sound else winsound.Beep(1000, 100)
                if 'remain_quota' in data:
                    self.remain_quota = max(0, data['remain_quota'])
                if self.license_key!= '未登錄' and (not self.is_pro):
                        self.is_pro = True
                        self.app_name = '注音救星 Pro'
                self.update_tray()
                threading.Thread(target=self.switch_to_chinese_ime).start()
            if response.status_code == 400:
                self.show_error_dialog(data.get('error_msg', '請求格式錯誤'))
                if response.status_code == 401:
                    self.show_error_dialog(data.get('error_msg', '序號驗證失敗'))
                    self.license_key = '未登錄'
                    self.is_pro = False
                    self.app_name = '注音救星'
                    self.update_tray()
                    os.remove(self.license_file) if os.path.exists(self.license_file) else None
                    if response.status_code == 403:
                        self.remain_quota = 0
                        self.update_tray()
                        self.show_upgrade_dialog()
                        self.show_error_dialog(data.get('error_msg', '伺服器發生未知錯誤')) if response.status_code == 500 else None
                except Exception as e:
                        self.show_error_dialog(f'連線失敗：{e}')
    def switch_to_chinese_ime(self):
        try:
            hwnd = ctypes.windll.user32.GetForegroundWindow()
            hkl = ctypes.windll.user32.LoadKeyboardLayoutW('00000404', 1)
            ctypes.windll.user32.PostMessageW(hwnd, 80, 0, hkl)
            time.sleep(0.05)
            keyboard.press_and_release('shift')
        except:
            return None
    def show_error_dialog(self, error_msg):
        def _show():
            # ***<module>.ZhuyinFixerApp.show_error_dialog._show: Failure: Different bytecode
            root = Tk()
            root.attributes('-topmost', True)
            messagebox.showerror(self.app_name, error_msg, parent=root)
            root.destroy()
        threading.Thread(target=_show, daemon=True).start()
    def show_upgrade_dialog(self):
        def _show():
            # ***<module>.ZhuyinFixerApp.show_upgrade_dialog._show: Failure: Different control flow
            root = Tk()
            root.attributes('-topmost', True)
            friendly_text = '您的體驗額度已經用完囉！\n\n🎁 升級 Pro 版可享 100,000 字超大額度！\n是否現在輸入您的授權碼？'
            if messagebox.askyesno('注音救星 - 額度用盡', friendly_text, parent=root):
                new_key = simpledialog.askstring('授權', '請輸入 Pro 序號：', parent=root)
                if new_key:
                    new_key = new_key.strip()
                    try:
                        payload = {'text': ' ', 'hw_id': self.hw_id, 'license_key': new_key}
                        resp = self.session.post(f'{PROXY_URL}/translate', json=payload, timeout=5)
                        if resp.status_code == 200:
                            data = resp.json()
                            with open(self.license_file, 'w', encoding='utf-8') as f, f.write(new_key):
                                pass
                            self.license_key = new_key
                            self.is_pro = True
                            self.app_name = '注音救星 Pro'
                            if 'remain_quota' in data:
                                self.remain_quota = data['remain_quota']
                            self.update_tray()
                            messagebox.showinfo('成功', '🎉 授權碼驗證成功！', parent=root)
                        else:
                            messagebox.showerror('失敗', '序號無效或驗證錯誤。', parent=root)
                    except Exception as e:
                        messagebox.showerror('連線錯誤', f'無法連線伺服器：{e}', parent=root)
            root.destroy()
        threading.Thread(target=_show, daemon=True).start()
    def is_autostart_enabled(self):
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, self.reg_path, 0, winreg.KEY_READ)
            winreg.QueryValueEx(key, self.reg_name)
            winreg.CloseKey(key)
        except:
            return False
        return True
    def toggle_autostart(self, icon, item):
        # ***<module>.ZhuyinFixerApp.toggle_autostart: Failure: Compilation Error
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, self.reg_path, 0, winreg.KEY_SET_VALUE)
            exe_path = winreg.DeleteValue(key, self.reg_name) if self.is_autostart_enabled() else f'\"{sys.executable}\"' if getattr(sys, 'frozen', False) else f'\"{os.path.abspath(__file__)}\"'
                winreg.SetValueEx(key, self.reg_name, 0, winreg.REG_SZ, exe_path)
            winreg.CloseKey(key)
        except Exception as e:
            self.show_error_dialog(f'設定失敗：{e}')
    def update_tray(self):
        if hasattr(self, 'icon') and self.icon:
                self.icon.title = self.app_name
                self.icon.update_menu()
    def run_tray(self):
        # irreducible cflow, using cdg fallback
        # ***<module>.ZhuyinFixerApp.run_tray: Failure: Compilation Error
        img = Image.open(self.logo_file)
            self.icon = Icon('ZhuyinFixer', img, self.app_name, Menu(MenuItem(lambda item: f'✨ {self.app_name} (Alt+Z)', lambda item: None, enabled=False), MenuItem(lambda item: f'{('💎 Pro 剩餘額度' if self.is_pro else '🆓 剩餘體驗')}: {self.remain_quota:,} 字', enabled=False), Menu.SEPARATOR(MenuItem, '開機自動啟動', self.toggle_autostart, checked=lambda item: self.is_autostart_enabled()), menu=Menu.SEPARATOR(MenuItem, '退出', lambda icon: icon.stop())))
            self.icon.run()
            img = Image.new('RGB', (64, 64), color=(41, 128, 185))
if __name__ == '__main__':
    app = ZhuyinFixerApp()
    keyboard.add_hotkey('alt+z', app.on_fix, suppress=True)
    app.run_tray()
