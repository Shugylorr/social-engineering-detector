"""
Rule-based prototype of the social engineering detector (pre-defense 1).

It is a first, simple version of the agent pipeline:
  1. extract URLs from the message
  2. detect manipulation tactics with keyword rules (EN / RU / KZ)
  3. compute a risk score 0..100
  4. return advice for each detected tactic in the target JSON format

Later the keyword rules will be replaced by the XLM-RoBERTa classifier and an
LLM tactic detector, and the URL check by Safe Browsing / VirusTotal lookups.

Run:  python demo_agent.py "your message here"
"""
import json
import re
import sys

# Tactic -> keywords (lower case). Based on Cialdini's principles + phishing signals.
TACTICS = {
    "urgency": ["срочно", "немедленно", "в течение часа", "последний день",
                "urgent", "immediately", "right now", "within 24 hours", "тез арада", "шұғыл"],
    "authority": ["служба безопасности", "банк", "полиция", "мвд", "налоговая", "egov",
                  "security service", "bank", "police", "support team", "қауіпсіздік қызметі"],
    "fear": ["заблокирован", "блокировка", "подозрительная операция", "уголовн", "штраф",
             "blocked", "suspended", "suspicious activity", "бұғатталды"],
    "reward": ["выиграли", "приз", "розыгрыш", "бесплатно", "бонус", "кешбэк",
               "you won", "prize", "free", "gift", "ұтып алдыңыз", "сыйлық"],
    "code_request": ["код из sms", "код из смс", "пришлите код", "назовите код", "cvv",
                     "пароль", "verification code", "send the code", "password", "кодты"],
    "money_request": ["переведите", "перевод", "одолжи", "скинь денег", "оплатите",
                      "transfer", "send money", "pay now", "ақша аудар"],
}

ADVICE = {
    "urgency": "Do not act in a hurry: scammers create time pressure on purpose.",
    "authority": "Call the organization yourself using the official number from its website or your card.",
    "fear": "Check your account in the official app instead of following the message.",
    "reward": "Real prizes never require a payment or your personal data.",
    "code_request": "Never share SMS codes, passwords or CVV: no bank or service asks for them.",
    "money_request": "Confirm any money request by a phone call to the person you know.",
    "suspicious_link": "Do not open the link; type the official address manually.",
}

URL_RE = re.compile(r"(https?://\S+|www\.\S+|\b[\w-]+\.(?:top|xyz|click|online|site|info|ru|kz|com)\b\S*)",
                    re.IGNORECASE)
SUSPICIOUS_TLDS = (".top", ".xyz", ".click", ".online", ".site", ".info")

WEIGHTS = {"tactics": 0.7, "url": 0.3}


def detect_tactics(text: str) -> list[str]:
    low = text.lower()
    return [t for t, words in TACTICS.items() if any(w in low for w in words)]


def check_urls(text: str) -> tuple[list[str], str]:
    urls = URL_RE.findall(text)
    if not urls:
        return [], "no_url"
    # Placeholder for Safe Browsing / VirusTotal: flag uncommon top-level domains.
    bad = any(u.lower().rstrip("/.,").endswith(SUSPICIOUS_TLDS) or
              any(tld + "/" in u.lower() for tld in SUSPICIOUS_TLDS) for u in urls)
    return urls, "suspicious" if bad else "unknown"


def risk_score(tactics: list[str], url_status: str) -> int:
    t = min(len(tactics) / 3, 1.0)
    u = {"suspicious": 1.0, "unknown": 0.3, "no_url": 0.0}[url_status]
    return round(100 * (WEIGHTS["tactics"] * t + WEIGHTS["url"] * u))


def analyze(text: str) -> dict:
    tactics = detect_tactics(text)
    urls, url_status = check_urls(text)
    score = risk_score(tactics, url_status)
    level = "high" if score >= 70 else "medium" if score >= 40 else "low"
    label = {"high": "scam", "medium": "suspicious", "low": "safe"}[level]
    advice = [ADVICE[t] for t in tactics]
    if url_status == "suspicious":
        advice.append(ADVICE["suspicious_link"])
    return {"risk_score": score, "level": level, "label": label,
            "tactics": tactics, "urls": urls, "url_check": url_status, "advice": advice}


if __name__ == "__main__":
    msg = " ".join(sys.argv[1:]) or (
        "Здравствуйте! Это служба безопасности банка. По вашей карте подозрительная операция. "
        "Срочно назовите код из SMS или перейдите по ссылке bank-secure-help.top"
    )
    print(json.dumps(analyze(msg), ensure_ascii=False, indent=2))
