from playwright.sync_api import sync_playwright

SEARCH_URL = "https://www.oesterreich.gv.at/de/search?q=corona"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    # Seite laden; warte bis Netzwerk ruhig ist, weil Ergebnisse via XHR nachgeladen werden
    page.goto(SEARCH_URL, wait_until="networkidle", timeout=120_000)

    # Warte auf irgendeinen Ergebnislink im Hauptbereich
    # (Wenn nötig, kannst du diesen Selektor später mit DevTools verfeinern.)
    page.wait_for_selector("main a[href]", timeout=30_000)

    # Versuch: typischer Ergebnislink (Titel des ersten Eintrags)
    # Fallback: erster sichtbarer Link im main
    first = page.locator(
        "main article a[href], main [data-testid*=result] a[href], main .prose a[href]"
    ).first
    if first.count() == 0:
        first = page.locator("main a[href]").first

    title = first.inner_text().strip()
    href = first.get_attribute("href") or ""
    if href.startswith("/"):
        href = "https://www.oesterreich.gv.at" + href

    print({"title": title, "url": href})
    browser.close()
