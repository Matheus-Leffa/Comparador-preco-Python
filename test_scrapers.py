import asyncio
from comparador.adapters.sources.crawler.fetcher import RateLimitedFetcher

async def main():
    async with RateLimitedFetcher(headless=True, min_delay=1, max_delay=2) as fetcher:
        # Beleza na Web
        url_blz = "https://www.belezanaweb.com.br/busca?q=perfume"
        print("Fetching Beleza na Web...")
        try:
            html_blz = await fetcher.fetch_html(url_blz, "belezanaweb.com.br", wait_selector="body")
            with open("blz.html", "w", encoding="utf-8") as f:
                f.write(html_blz)
        except Exception as e:
            print("Beleza na web error", e)
            
        # Epoca
        url_epoca = "https://www.epocacosmeticos.com.br/perfume"
        print("Fetching Epoca...")
        try:
            html_epoca = await fetcher.fetch_html(url_epoca, "epocacosmeticos.com.br", wait_selector="body")
            with open("epoca.html", "w", encoding="utf-8") as f:
                f.write(html_epoca)
        except Exception as e:
            print("Epoca error", e)

if __name__ == "__main__":
    asyncio.run(main())
