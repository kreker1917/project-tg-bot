import requests
from bs4 import BeautifulSoup


def get_horoscope(sign: str) -> str:
    url = f"https://1001goroskop.ru/?znak={sign}"

    print(f"[HOROSCOPE] request url = {url}", flush=True)

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept-Language": "ru-RU,ru;q=0.9,en;q=0.8",
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        print(f"[HOROSCOPE] status = {response.status_code}", flush=True)
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"[HOROSCOPE ERROR] request failed: {error}", flush=True)
        return "Не удалось получить гороскоп. Попробуй позже."

    soup = BeautifulSoup(response.text, "lxml")

    text = soup.get_text("\n", strip=True)
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    print(f"[HOROSCOPE] lines count = {len(lines)}", flush=True)

    useful_lines = []

    for line in lines:
        if (
            "Сегодня" in line
            or "Льву" in line
            or "Лев" in line
            or "гороскоп" in line.lower()
        ):
            useful_lines.append(line)

    result = "\n".join(useful_lines[:8])

    if not result:
        print("[HOROSCOPE ERROR] useful text not found", flush=True)
        print(text[:1500], flush=True)
        return "Не удалось извлечь текст гороскопа."

    print("[HOROSCOPE] parsed successfully", flush=True)

    return result