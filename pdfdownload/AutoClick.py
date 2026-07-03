import sys
import os

# 修复 Windows 终端中文乱码
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

import time
import pyautogui
from pathlib import Path
import subprocess
import platform
from datetime import datetime
from threading import Thread
from rich.console import Console

console = Console()


def print_log(tag, message):
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f'[{current_time}] {tag}: {message}')


class AutoClickService:

    def __init__(self):
        self._running = False
        self._thread = None
        self.img_paths = []

    def get_images_dir(self) -> Path:
        return Path(__file__).parent / 'images'

    def get_base_path(self) -> Path:
        if getattr(sys, 'frozen', False):
            return Path(sys._MEIPASS)
        return Path(__file__).parent

    def click_by_image(self, image_path):
        try:
            location = pyautogui.locateOnScreen(image_path, confidence=0.8)
            if location:
                center = pyautogui.center(location)
                pyautogui.click(center)
                return f'已点击: {Path(image_path).name} {center}'
        except Exception:
            pass
        return None

    def get_all_png_images(self):
        images_dir = self.get_images_dir()

        if not images_dir.exists():
            images_dir.mkdir(parents=True, exist_ok=True)
            self._copy_default_image(images_dir)
            print_log('提示', f'已创建文件夹: {images_dir}')
            return []

        png_files = list(images_dir.glob('*.png'))

        if not png_files:
            print_log('警告', f'未找到 PNG 图片: {images_dir}')
            return []

        return [str(p) for p in png_files]

    def start(self):
        if self._running:
            return False

        self.img_paths = self.get_all_png_images()

        if not self.img_paths:
            print_log('错误', '没有找到图片文件，请将截图放入 images 文件夹后重启程序')
            return False

        self._running = True
        print_log('系统', f'已加载 {len(self.img_paths)} 张图片，开始监控屏幕...')

        def worker():
            with console.status('[bold green]运行中 — 正在识别屏幕 (Ctrl+C 停止)...[/bold green]',
                                spinner='dots'):
                while self._running and self.img_paths:
                    for img_path in self.img_paths:
                        if not self._running:
                            break
                        result = self.click_by_image(img_path)
                        if result:
                            console.print(f'\n[bold cyan]✓ 点击成功[/bold cyan] {result}')
                            name_lower = Path(img_path).name.lower()
                            if 'download' in name_lower:
                                # download 按钮被点击，立即退出整个程序
                                console.print('[bold yellow]  download 已点击，正在退出...[/bold yellow]')
                                print('DOWNLOAD_DONE', flush=True)
                                self._running = False
                                break
                    time.sleep(1)
            self.img_paths.clear()

        self._thread = Thread(target=worker, daemon=True)
        self._thread.start()
        return True

    def stop(self):
        if not self._running:
            return
        self._running = False
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=2)
        self._thread = None

    def is_running(self):
        return self._running

    def open_images_folder(self):
        images_dir = self.get_images_dir()

        if not images_dir.exists():
            images_dir.mkdir(parents=True, exist_ok=True)
            self._copy_default_image(images_dir)
            print_log('提示', f'已创建文件夹: {images_dir}')

        try:
            system = platform.system()
            if system == 'Windows':
                os.startfile(str(images_dir))
            elif system == 'Darwin':
                subprocess.run(['open', str(images_dir)])
            else:
                subprocess.run(['xdg-open', str(images_dir)])
            print_log('操作', f'已打开文件夹: {images_dir}')
        except Exception as e:
            print_log('错误', f'无法打开文件夹: {e}')

    def _copy_default_image(self, target_dir: Path):
        source_file = self.get_base_path() / 'images' / 'checkbox.png'
        target_file = target_dir / 'checkbox.png'

        if source_file.exists() and not target_file.exists():
            import shutil
            shutil.copy2(source_file, target_file)


def main():
    print('============================================================')
    print('CloudFlare自动点击服务 v2.0'.center(60))
    print('============================================================')
    print_log('系统', '程序启动，开始扫描图片...')

    service = AutoClickService()

    if not service.start():
        sys.exit(1)

    try:
        while service.is_running():
            time.sleep(0.5)
    except KeyboardInterrupt:
        print()
        print_log('系统', '程序被用户中断')
    finally:
        service.stop()
        print_log('系统', '程序已退出')


if __name__ == '__main__':
    main()
