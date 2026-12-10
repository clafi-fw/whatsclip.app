"""Refresh the static field-test pages from the two main pages. Requires beautifulsoup4."""

from pathlib import Path

from bs4 import BeautifulSoup


ROOT = Path(__file__).resolve().parents[1]


def element(page, name, class_name=None):
    tag = page.new_tag(name)
    if class_name:
        tag["class"] = [class_name]
    return tag


def home(page, layout):
    browser = page.select_one(".fb")
    features = element(page, "div", "features")
    categories = element(page, "nav", "categories")
    strip = browser.select_one(".fb-strip")
    for attr in ("aria-label", "data-i18n-label"):
        categories[attr] = strip[attr]

    for item in strip.find_all(recursive=False):
        if item.name == "div":
            group = element(page, "section", "feature-group")
            group["id"] = "group-" + item["data-i18n"].lower()
            heading = element(page, "h2")
            heading["data-i18n"] = item["data-i18n"]
            heading.string = item.get_text()
            link = element(page, "a")
            link["href"] = "#" + group["id"]
            link["data-i18n"] = item["data-i18n"]
            link.string = item.get_text()
            categories.append(link)
            group.append(heading)
            items = element(page, "div", "feature-list")
            group.append(items)
            features.append(group)
            continue

        panel = browser.find(id=item["href"][1:])
        title = panel.select_one("h2")
        title.name = "h3"
        header = panel.select_one(".panel-head")
        del panel["role"]
        if layout == "gallery":
            panel["class"] = ["feature-card"]
            scene = panel.select_one(".scene")
            if scene:
                panel.insert(0, scene.extract())
            items.append(panel.extract())
        else:
            panel.name = "details"
            panel["class"] = ["feature-detail"]
            if not features.select_one("details"):
                panel["open"] = ""
            summary = element(page, "summary")
            summary.append(title.extract())
            # Keep each subtitle in the disclosure, alongside its description and screenshot.
            if not header.find("span"):
                header.decompose()
            panel.insert(0, summary)
            description = panel.find("p", recursive=False)
            if description:
                panel.select_one(".scene").insert_before(description.extract())
            items.append(panel.extract())

    if layout == "gallery":
        browser.insert_before(categories)
        browser.replace_with(features)
    else:
        columns = element(page, "div", "outline-columns")
        browser.replace_with(columns)
        columns.append(page.select_one(".hero").extract())
        columns.append(features)


def render(layout, filename):
    page = BeautifulSoup((ROOT / filename).read_text(encoding="utf-8"), "html.parser")
    page.html["class"] = [layout]
    # Internal page and fragment links stay relative to this layout's directory.
    for tag in page.select("[src], [href]"):
        for attr in ("src", "href"):
            value = tag.get(attr, "")
            if value.startswith(("assets/", "img/", "shots/")) or value == "favicon.ico":
                tag[attr] = "../" + value
    page.head.append(page.new_tag("link", rel="stylesheet", href="../assets/field-layouts.css"))
    page.head.append(page.new_tag("meta", attrs={"name": "robots", "content": "noindex"}))
    if filename == "index.html":
        page.select_one('meta[property="og:url"]')["content"] = f"https://whatsclip.app/{layout}/"
        home(page, layout)
        if layout == "outline":
            page.body.append(page.new_tag("script", src="../assets/outline.js"))
    destination = ROOT / layout
    destination.mkdir(exist_ok=True)
    (destination / filename).write_text(str(page), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    for layout_name in ("gallery", "outline"):
        for page_name in ("index.html", "install.html"):
            render(layout_name, page_name)
