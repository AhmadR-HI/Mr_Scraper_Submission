from zendriver import Browser, Config

async def scrape_web(url: str) -> str:
    config = Config(headless=True)
    browser = await Browser.create(config=config)
    try:
        page = await browser.get(url)
        html = await page.get_content()  # Zendriver Tab method to get HTML
        return html
    finally:
        await browser.stop()
