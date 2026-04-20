import logging
from urllib.parse import quote_plus
from bs4 import BeautifulSoup
from comparador.adapters.sources.crawler.sites.base import BaseScraper
from comparador.domain.models import ListingSnapshot

log = logging.getLogger(__name__)

class BelezaNaWebScraper(BaseScraper):
    name = "belezanaweb"
    domain = "belezanaweb.com.br"
    SEARCH_URL = "https://www.belezanaweb.com.br/busca?q={q}"

    async def search(self, query: str, max_results: int = 5) -> list[ListingSnapshot]:
        url = self.SEARCH_URL.format(q=quote_plus(query))
        html = await self.fetcher.fetch_html(url, self.domain)
        return self._parse(html, max_results)

    def _parse(self, html: str, max_results: int) -> list[ListingSnapshot]:
        soup = BeautifulSoup(html, "html.parser")
        items = soup.select(".showcase-item, .product-card")
        results: list[ListingSnapshot] = []

        for item in items:
            if len(results) >= max_results:
                break
            a = item.select_one("a.showcase-item-image, a")
            if not a:
                continue
            href = a.get("href", "")
            title_el = item.select_one(".name, .product-name")
            title = title_el.get_text(strip=True) if title_el else a.get("title", "")
            if not title or not href:
                continue

            site_id = href.split("/")[-1] or href
            
            results.append(
                ListingSnapshot(
                    site=self.name,
                    site_id=site_id,
                    title=title,
                    url=href if href.startswith("http") else f"https://www.belezanaweb.com.br{href}",
                    price=self._extract_price(item),
                    original_price=self._extract_original_price(item),
                    seller="Beleza na Web",
                    image_url=self._extract_image(item),
                )
            )
        return results

    @staticmethod
    def _extract_image(item) -> str | None:
        img = item.select_one("img")
        if not img: return None
        return img.get("data-src") or img.get("src")

    @staticmethod
    def _extract_price(item) -> float | None:
        el = item.select_one(".price, .price-value")
        if not el: return None
        text = el.get_text(strip=True).replace("R$", "").replace(".", "").replace(",", ".")
        try:
            return float(text)
        except ValueError:
            return None

    @staticmethod
    def _extract_original_price(item) -> float | None:
        el = item.select_one(".old-price, .price-old")
        if not el: return None
        text = el.get_text(strip=True).replace("R$", "").replace(".", "").replace(",", ".")
        try:
            return float(text)
        except ValueError:
            return None
