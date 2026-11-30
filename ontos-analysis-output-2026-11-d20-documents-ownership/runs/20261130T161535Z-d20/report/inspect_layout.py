import asyncio,json
from pathlib import Path
from playwright.async_api import async_playwright
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch(executable_path='/home/tsnheathen/.cache/ms-playwright/chromium-1228/chrome-linux64/chrome',headless=True)
  page=await b.new_page(viewport={'width':390,'height':844})
  await page.goto('file:///home/tsnheathen/Techsio/ontos-audit-d20-104/ontos-analysis-output-2026-11-d20-documents-ownership/runs/20261130T161535Z-d20/report/index.html')
  values=await page.evaluate("""[...document.querySelectorAll('body *')].map(e=>({tag:e.tagName,id:e.id,cls:e.className,text:e.textContent.slice(0,75),left:e.getBoundingClientRect().left,right:e.getBoundingClientRect().right,width:e.getBoundingClientRect().width})).filter(e=>e.width>0 && (e.right>391||e.left<0)).slice(0,30)""")
  print(json.dumps(values,ensure_ascii=False))
  await b.close()
asyncio.run(main())
