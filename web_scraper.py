from urllib.request import Request, urlopen
from html.parser import HTMLParser


class WebsiteScraper(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = False
        self.heading = False
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.title = True

        if tag == "h1":
            self.heading = True

        if tag == "a":
            for name, value in attrs:
                if name == "href":
                    self.links.append(value)

    def handle_endtag(self, tag):
        if tag == "title":
            self.title = False

        if tag == "h1":
            self.heading = False

    def handle_data(self, data):
        if self.title:
            print("Website Title:", data.strip())

        if self.heading:
            print("Heading:", data.strip())


print("===== WEBSITE DATA EXTRACTOR =====")

url = input("Enter website URL: ")

try:
    request = Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    response = urlopen(request, timeout=10)
    html = response.read().decode("utf-8", errors="ignore")

    scraper = WebsiteScraper()
    scraper.feed(html)

    print("\n===== WEBSITE LINKS =====")

    for link in scraper.links[:20]:
        print(link)

    print("\nTotal links found:", len(scraper.links))

except Exception as error:
    print("Unable to access website.")
    print("Error:", error)

print("\n=================================")