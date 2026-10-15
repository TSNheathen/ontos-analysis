import json
from pathlib import Path
from playwright.sync_api import sync_playwright
OUT=Path(__file__).resolve().parent.parent
with sync_playwright() as p:
    browser=p.chromium.launch()
    page=browser.new_page(viewport={"width":1280,"height":900})
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.goto((OUT/"index.html").as_uri())
    all_count=page.locator(".finding").count()
    page.locator("#q").fill("ONT-AUD-0053")
    search_count=page.locator(".finding:visible").count()
    page.locator("#q").fill("")
    page.locator("#kind").select_option("documented_ambiguity")
    category_count=page.locator(".finding:visible").count()
    page.locator("#kind").select_option("")
    page.goto((OUT/"index.html").as_uri()+"#ONT-AUD-0057")
    hash_open=page.locator("#ONT-AUD-0057 details").first.get_attribute("open") is not None
    page.goto((OUT/"index.html").as_uri()+"#ONT-AUD-0058")
    hash0058_open=page.locator("#ONT-AUD-0058 details").first.get_attribute("open") is not None
    page.goto((OUT/"index.html").as_uri()+"#ONT-AUD-0059")
    hash0059_open=page.locator("#ONT-AUD-0059 details").first.get_attribute("open") is not None
    page.goto((OUT/"index.html").as_uri()+"#ONT-AUD-0060")
    hash0060_open=page.locator("#ONT-AUD-0060 details").first.get_attribute("open") is not None
    coverage_rows=page.locator("tbody tr").count()
    page.locator("#collapse").click()
    collapse_count=page.locator(".finding details[open]").count()
    page.set_viewport_size({"width":390,"height":844})
    page.goto((OUT/"index.html").as_uri()+"#continuation10")
    page.screenshot(path=str(OUT/"continuation-10/report-mobile-preview.png"))
    result={"kind":"audit HTML QA, not product test", "all_cards":all_count,"search0053_visible":search_count,"ambiguity_visible":category_count,"hash0057_open":hash_open,"hash0058_open":hash0058_open,"hash0059_open":hash0059_open,"hash0060_open":hash0060_open,"coverage_rows":coverage_rows,"collapse_open":collapse_count,"js_errors":errors,"external_cdn":page.locator("script[src],link[rel=stylesheet][href^=http]").count()}
    (OUT/"continuation-10/report-browser-validation.json").write_text(json.dumps(result,indent=2))
    print(json.dumps(result))
    browser.close()
