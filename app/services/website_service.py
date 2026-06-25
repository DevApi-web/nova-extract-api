import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse


class WebsiteService:

    @staticmethod
    def extract(url: str):

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 Chrome/137.0 Safari/537.36"
            )
        }

        response = requests.get(url, headers=headers, timeout=10)

        soup = BeautifulSoup(response.text, "lxml")

        title = soup.title.get_text(strip=True) if soup.title else ""

        description = ""
        meta = soup.find("meta", attrs={"name": "description"})
        if meta:
            description = meta.get("content", "")

        language = soup.html.get("lang", "") if soup.html else ""

        favicon = ""
        icon = soup.find("link", rel=lambda x: x and "icon" in x.lower())
        if icon:
            favicon = urljoin(url, icon.get("href"))

        # Emails
        email_pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
        emails = sorted(list(set(re.findall(email_pattern, response.text))))

        # Phones (basic international pattern)
        phone_pattern = r"(\+?\d[\d\-\s().]{7,}\d)"
        phones = sorted(list(set(re.findall(phone_pattern, response.text))))

        # Social Media
        social = {
            "facebook": "",
            "instagram": "",
            "linkedin": "",
            "youtube": "",
            "x": ""
        }

        for a in soup.find_all("a", href=True):
            href = a["href"]

            if "facebook.com" in href:
                social["facebook"] = href

            elif "instagram.com" in href:
                social["instagram"] = href

            elif "linkedin.com" in href:
                social["linkedin"] = href

            elif "youtube.com" in href:
                social["youtube"] = href

            elif "x.com" in href or "twitter.com" in href:
                social["x"] = href

        # Canonical
        canonical = ""
        tag = soup.find("link", rel="canonical")
        if tag:
            canonical = tag.get("href", "")

        # Images
        images = []
        for img in soup.find_all("img", src=True):
            images.append(urljoin(url, img["src"]))

        images = list(dict.fromkeys(images))

        # Links
        internal_links = []
        external_links = []

        domain = urlparse(url).netloc

        for link in soup.find_all("a", href=True):

            full = urljoin(url, link["href"])

            parsed = urlparse(full)

            if parsed.netloc == domain:
                internal_links.append(full)
            else:
                external_links.append(full)

        internal_links = list(dict.fromkeys(internal_links))
        external_links = list(dict.fromkeys(external_links))

        return {
            "success": True,
            "status_code": response.status_code,
            "url": url,
            "title": title,
            "description": description,
            "language": language,
            "favicon": favicon,
            "canonical": canonical,
            "emails": emails,
            "phones": phones,
            "social": social,
            "images": images,
            "internal_links": len(internal_links),
            "external_links": len(external_links)
        }