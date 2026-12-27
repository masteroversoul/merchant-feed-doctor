from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH","/usr/bin/chromium"),args=["--no-sandbox"])
    page=browser.new_page(viewport={"width":1366,"height":900},accept_downloads=True)
    errors=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.goto((root/"index.html").as_uri())
    page.get_by_role("button",name="Try sample feed").click()
    assert page.locator("#total").inner_text()=="4"
    assert page.locator("#errors").inner_text()=="2"
    assert page.locator("#passed").inner_text()=="2"
    assert "Duplicate ID" in page.locator("#issues").inner_text()
    page.locator("#severity").select_option("error")
    assert "warning" not in page.locator("#issues .badge").all_text_contents()
    with page.expect_download() as download:
        page.get_by_role("button",name="Download findings CSV").click()
    path=download.value.path()
    assert "Duplicate ID" in Path(path).read_text(encoding="utf-8-sig")
    page.locator("#file").set_input_files(str(root/"examples/sample.xml"))
    page.get_by_role("button",name="Run audit").click()
    assert page.locator("#total").inner_text()=="2"
    assert page.locator("#errors").inner_text()=="1"
    assert page.evaluate("validGTIN('036000291452')") is True
    assert page.evaluate("validGTIN('123456789012')") is True
    assert page.evaluate("validGTIN('123456789013')") is False
    assert page.evaluate("parseDelimited('id,title\\n1,\"a,b\"',',')[0].title")=="a,b"
    assert page.evaluate("parseDelimited('id\\ttitle\\n1\\tExample','\\t')[0].title")=="Example"
    assert page.evaluate("csvEscape('=2+2')").startswith('"\'')
    page.locator("#file").set_input_files({"name":"broken.xml","mimeType":"application/xml","buffer":b"<rss><item>"})
    page.get_by_role("button",name="Run audit").click()
    assert "Invalid XML" in page.locator("#status").inner_text()
    page.get_by_role("button",name="Try sample feed").click()
    page.locator("#severity").select_option("all")
    page.screenshot(path="/tmp/merchant-feed-doctor-desktop.png",full_page=True)
    page.set_viewport_size({"width":390,"height":844})
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
    page.get_by_role("button",name="Clear").click()
    assert page.locator("#output").is_hidden()
    assert not errors,errors
    print("PASS: CSV & XML imports, GTIN checks, TSV and quoted CSV parser, filtering, CSV export, invalid XML, reset, mobile layout, no browser errors")
    browser.close()
