
import re
from urllib.request import Request, urlopen
from html.parser import HTMLParser

class PageTitleParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.title = ""

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "title":
            self.in_title = True

    def handle_endtag(self, tag):
        if tag.lower() == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data

def analyze_website():
    url = input("请输入公司网址: ").strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:
        request = Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urlopen(request, timeout=15) as response:
            html = response.read().decode("utf-8", errors="ignore")

        parser = PageTitleParser()
        parser.feed(html)

        emails = sorted(set(re.findall(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            html
        )))

        phones = sorted(set(re.findall(
            r"\+?\d[\d\s().-]{7,}\d",
            html
        )))

        print("\n====== 网站分析结果 ======")
        print("网址:", url)
        print("网页标题:", parser.title.strip() or "未找到")
        print("\n邮箱:")
        print("\n".join(emails) if emails else "未找到")
        print("\n可能的电话号码:")
        print("\n".join(phones) if phones else "未找到")

    except Exception as error:
        print("访问网站失败:", error)

if __name__ == "__main__":
    analyze_website()
