import json, asyncio
from pathlib import Path
from playwright.async_api import async_playwright, expect
ROOT=Path(__file__).resolve().parent
async def main():
    checks={"product_test":False,"purpose":"offline report layout/accessibility/filters only","viewports":[],"errors":[],"network_requests":[]}
    async with async_playwright() as p:
        browser=await p.chromium.launch(executable_path='/home/tsnheathen/.cache/ms-playwright/chromium-1228/chrome-linux64/chrome',headless=True,args=['--allow-file-access-from-files'])
        context=await browser.new_context(viewport={"width":1440,"height":1000},permissions=["clipboard-read","clipboard-write"])
        page=await context.new_page()
        page.on('pageerror',lambda e:checks['errors'].append(str(e)))
        page.on('request',lambda r:checks['network_requests'].append(r.url) if r.url.startswith(('http:','https:')) else None)
        await page.goto((ROOT/'index.html').as_uri())
        await page.screenshot(path=str(ROOT/'desktop-1440x1000.png'),full_page=False)
        checks['viewports'].append(await page.evaluate('({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,overflow:document.documentElement.scrollWidth>innerWidth})'))
        await page.locator('#search').fill('D20-Q04')
        checks['filter_text_visible']=await page.locator('tr.searchable:visible').count()
        checks['filter_text_contains']=await page.locator('tr.searchable:visible').evaluate_all("els=>els.map(e=>e.textContent.includes('D20-Q04'))")
        await page.locator('#reset').click()
        await page.locator('#status').select_option('NOT_RUN')
        checks['status_filter_correct']=await page.locator('tr.searchable:visible').evaluate_all("els=>els.every(e=>e.dataset.status==='NOT_RUN')")
        await page.locator('#reset').click()
        await page.locator('#search').focus()
        await page.keyboard.press('Tab')
        checks['keyboard_focus']=await page.evaluate('document.activeElement.id')
        await page.locator('#copy').click()
        await expect(page.locator('#copy-result')).not_to_have_text('')
        checks['clipboard_matches_run']=await page.evaluate("navigator.clipboard.readText().then(t=>t===document.getElementById('run-id').textContent)")
        checks['copy_feedback']=await page.locator('#copy-result').inner_text()
        await page.set_viewport_size({"width":390,"height":844})
        await page.evaluate("window.scrollTo({top:0, behavior:'instant'})")
        await page.screenshot(path=str(ROOT/'mobile-390x844.png'),full_page=False)
        checks['viewports'].append(await page.evaluate('({width:innerWidth,scrollWidth:document.documentElement.scrollWidth,overflow:document.documentElement.scrollWidth>innerWidth})'))
        await page.locator('#questions').scroll_into_view_if_needed()
        await page.screenshot(path=str(ROOT/'questions-mobile-390x844.png'),full_page=False)
        await page.emulate_media(media='print')
        await page.pdf(path=str(ROOT/'report-print.pdf'),format='A4',print_background=True)
        checks['print_pdf_created']=(ROOT/'report-print.pdf').stat().st_size>1000
        checks['external_resources']=await page.locator('script[src],link[rel=stylesheet],img[src^="http"]').count()
        checks['model_counts']= {k:len(json.loads((ROOT/'report-model.json').read_text())[k]) for k in ['product_verdicts','work_items','questions','acceptance_matrix']}
        checks['result']='PASS' if not checks['errors'] and not checks['network_requests'] and all(not v['overflow'] for v in checks['viewports']) and checks['status_filter_correct'] and checks['keyboard_focus']=='status' and checks['filter_text_visible']>0 and checks['print_pdf_created'] and checks.get('clipboard_matches_run') else 'FAIL'
        await browser.close()
    (ROOT/'validation.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(checks,ensure_ascii=False)[:2500])
asyncio.run(main())
