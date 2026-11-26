import shutil
import tempfile
from pathlib import Path
from collections import OrderedDict

import certifi
from bs4 import BeautifulSoup
from curl_cffi import requests

from data.config import COOKIES, PROXY_URL


def _get_ca_bundle_path() -> str:
    """
    Returns CA bundle path readable by libcurl.
    libcurl on Windows can't open paths with non-ASCII characters,
    so in that case the bundle is copied to the temp directory.
    """
    ca_path = certifi.where()
    if ca_path.isascii():
        return ca_path
    ascii_ca_path = Path(tempfile.gettempdir()) / "curl_cffi_cacert.pem"
    if not str(ascii_ca_path).isascii():
        return ca_path
    shutil.copyfile(ca_path, ascii_ca_path)
    return str(ascii_ca_path)


CA_BUNDLE_PATH = _get_ca_bundle_path()


def parse_dou_vacancies_from_(url: str):
    """Parses vacancies from DOU by the given params and language code."""
    response = requests.get(
        url,
        impersonate="chrome",  # Browser-like TLS fingerprint and headers
        cookies=COOKIES,
        proxies={"http": PROXY_URL, "https": PROXY_URL} if PROXY_URL else None,
        timeout=30,
        verify=CA_BUNDLE_PATH,
    )

    if response.ok:
        return _parse_(response.text)
    raise ValueError(f"Response is not OK: {response.status_code}")


def _parse_(html: str):
    """Parses vacancies from HTML."""
    soup = BeautifulSoup(html, "lxml")

    vacancies = OrderedDict()

    for vacancy in soup.find_all("li", class_="l-vacancy"):
        vacancy_link = vacancy.find("a", class_="vt")
        company_link = vacancy.find("a", class_="company")
        city = vacancy.find("span", class_="cities")
        salary = vacancy.find("span", class_="salary")

        vacancies[vacancy_link.get("href")] = {
            "date": vacancy.find("div", class_="date").text.strip(),
            "title": vacancy_link.text.strip(),
            "company": {
                "title": company_link.text.strip(),
                "link": company_link.get("href"),
            },
            "city": city.text.strip() if city else "",
            "salary": salary.text.strip() if salary else "",
            "description": vacancy.find("div", class_="sh-info").text.strip(),
        }
    return vacancies
