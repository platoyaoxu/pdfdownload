import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from DrissionPage import ChromiumPage

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

script_dir = Path(__file__).parent

# 读取版本号
version_file = script_dir / 'VERSION'
__version__ = version_file.read_text(encoding='utf-8').strip() if version_file.exists() else 'unknown'

print(f'EI_pdf.py v{__version__}\n')

# 1. 读取所有待下载链接
doi_file = script_dir / 'Doi.txt'
urls = [line.strip() for line in doi_file.read_text(encoding='utf-8').splitlines() if line.strip()]
print(f'共 {len(urls)} 篇待下载\n')

# 2. 确定日期目录
today = datetime.now().strftime('%Y%m%d')
date_dir = script_dir / 'downloads' / today
date_dir.mkdir(parents=True, exist_ok=True)

# 3. 逐篇下载
for i, url in enumerate(urls, 1):
    # 为每篇论文创建编号子目录
    download_dir = date_dir / str(i)
    download_dir.mkdir(parents=True, exist_ok=True)
    print(f'[{i}/{len(urls)}] 下载目录: {download_dir}')

    # 打开浏览器
    browser = ChromiumPage()
    tab = browser.new_tab(url)
    tab.wait.doc_loaded()
    print(f'      页面: {tab.title[:60]}...')

    # CDP 设置下载路径
    browser.run_cdp('Browser.setDownloadBehavior', behavior='allow',
                    downloadPath=str(download_dir.absolute()))

    # 启动自动点击程序
    click = subprocess.Popen(
        [sys.executable, str(script_dir / 'AutoClick.py')],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True, encoding='utf-8', errors='replace',
    )

    for line in click.stdout:
        print(f'      {line.rstrip()}')
        if 'DOWNLOAD_DONE' in line:
            click.terminate()
            break
    click.wait()

    # 等待 PDF 下载完成
    print('      等待 PDF 下载完成...')
    while True:
        crdownloads = list(download_dir.glob('*.crdownload'))
        pdfs = list(download_dir.glob('*.pdf'))
        if pdfs and not crdownloads:
            print(f'      ✓ 下载完成: {pdfs[0].name}\n')
            break
        try:
            browser.run_cdp('Browser.getVersion')
        except Exception:
            print(f'      ✗ 浏览器已断开，下载可能失败\n')
            break
        time.sleep(0.5)

    # 下载完成，关闭浏览器
    browser.quit()

print(f'全部完成，共 {len(urls)} 篇，保存在: {date_dir}')
