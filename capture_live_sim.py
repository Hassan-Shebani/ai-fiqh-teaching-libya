from pathlib import Path
from playwright.sync_api import sync_playwright
src=Path('/home/ubuntu/upload/pasted_file_tCLh6c_محاكاةحيّة_البيعبالتقسيطوالبيعالحاضر(1).html').resolve()
out=Path('/home/ubuntu/live_sim_frames'); out.mkdir(exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium')
    page=browser.new_page(viewport={'width':1920,'height':1080}, device_scale_factor=1)
    page.goto('file://'+str(src)); page.wait_for_timeout(500)
    page.evaluate("document.documentElement.setAttribute('data-theme','light')")
    # Reveal and capture each of the six live teaching stages.
    for k in range(6):
        if k>0:
            page.locator('#bn').click()
            page.wait_for_timeout(250)
        page.locator('#bm').click()
        page.wait_for_timeout(500)
        page.screenshot(path=str(out/f'live_{k:02d}.png'))
        page.locator('#bm').click()
    browser.close()
print('captured', len(list(out.glob('*.png'))))
