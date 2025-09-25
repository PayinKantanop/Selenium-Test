import asyncio
from pyppeteer import launch

async def main():
    print("Attempting to launch Pyppeteer...")
    # การเรียก launch() ครั้งแรกจะทำการดาวน์โหลด Chromium ถ้ายังไม่มี
    browser = await launch()
    print("Browser launched successfully! Chromium is installed.")
    await browser.close()

print("Running setup script...")
asyncio.run(main())
print("Setup complete.")