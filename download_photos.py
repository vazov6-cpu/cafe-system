"""Завантажує реальні фото страв з Wikimedia Commons (вільні ліцензії).

Запуск на комп’ютері з інтернетом:  python download_photos.py
Фото зберігаються у static/img/photos/<image>.jpg, а автори та ліцензії – у credits.txt.
Якщо фото для страви немає, сайт показує намальовану ілюстрацію.
Погані фото просто видаліть, а потрібні покладіть у ту саму папку під тією ж назвою.
"""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from app import MENU

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "img", "photos")
API = "https://commons.wikimedia.org/w/api.php"
HEADERS = {"User-Agent": "CafeCourseworkBot/1.0 (student project; educational use)"}
QUERIES = {  # пошукові запити англійською дають найкращі результати
    "borsch": "borscht soup", "broth": "chicken noodle soup", "gribnyi": "cream of mushroom soup",
    "vareniki": "vareniki dumplings", "kotleta": "chicken kiev", "holubtsi": "stuffed cabbage rolls",
    "salmon": "grilled salmon fillet asparagus", "carbonara": "spaghetti carbonara",
    "pizza": "pizza margherita", "burger": "hamburger cheeseburger", "bruschetta": "bruschetta tomato",
    "deruny": "potato pancakes sour cream", "salat": "greek salad", "caesar": "caesar salad chicken",
    "syrnyky": "syrniki", "tiramisu": "tiramisu dessert", "uzvar": "dried fruit compote uzvar",
    "coffee": "americano coffee cup", "cappuccino": "cappuccino latte art", "lemonade": "lemonade glass",
}
ALLOWED = ("cc0", "cc by", "cc-by", "public domain", "pd")


def get(url, tries=4):
    """Запит із повторами: Wikimedia іноді повертає 429 (забагато запитів)."""
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and n < tries - 1:
                time.sleep(5 * (n + 1))
                continue
            raise


def pick(pages):
    """Вибирає перше JPEG-зображення з дозволеною ліцензією."""
    for page in sorted(pages, key=lambda p: p.get("index", 0)):
        info = (page.get("imageinfo") or [{}])[0]
        meta = info.get("extmetadata", {})
        lic = meta.get("LicenseShortName", {}).get("value", "").lower()
        if info.get("mime") == "image/jpeg" and info.get("thumburl") and any(a in lic for a in ALLOWED):
            artist = re.sub(r"<[^>]+>", "", meta.get("Artist", {}).get("value", "невідомий автор"))
            return info["thumburl"], f'{artist.strip()} | {meta["LicenseShortName"]["value"]} | {info.get("descriptionurl", "")}'
    return None


def search(query):
    """Повертає список сторінок Commons; при тимчасовій помилці API чекає й повторює."""
    params = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": 10,
              "gsrsearch": query + " filetype:bitmap", "prop": "imageinfo",
              "iiprop": "url|mime|extmetadata", "iiurlwidth": 800}
    for n in range(4):
        data = json.loads(get(API + "?" + urllib.parse.urlencode(params)))
        if "error" in data:  # наприклад, ratelimited
            print("   API:", data["error"].get("code"), "- чекаю")
            time.sleep(8 * (n + 1))
            continue
        return list(data.get("query", {}).get("pages", {}).values())  # порожньо, якщо нічого не знайдено
    return []


def main():
    os.makedirs(OUT, exist_ok=True)
    credits = []
    for dish in MENU:
        name, image = dish[0], dish[5]
        target = os.path.join(OUT, image + ".jpg")
        if os.path.exists(target):
            print("є  ", name)
            continue
        try:
            found = pick(search(QUERIES[image]))
            if not found:
                print("нема", name, "(поклади фото вручну:", image + ".jpg)")
                continue
            time.sleep(2)
            open(target, "wb").write(get(found[0]))
            credits.append(f"{image}.jpg: {found[1]}")
            print("ok  ", name)
        except Exception as e:  # мережа, ліміти тощо: пропускаємо страву
            print("збій", name, "->", type(e).__name__, e)
        time.sleep(4)
    with open(os.path.join(OUT, "credits.txt"), "a", encoding="utf-8") as f:
        f.write("\n".join(credits) + ("\n" if credits else ""))


if __name__ == "__main__":
    main()
