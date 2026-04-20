from pathlib import Path
import re

def sanitize_text(text: str) -> str:
    text = re.sub(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", "REDACTED_IP", text)
    text = re.sub(r"DESKTOP-[A-Z0-9]+", "WINDOWS-ENDPOINT", text)
    text = re.sub(r"youraccount@gmail\.com", "redacted@example.com", text, flags=re.IGNORECASE)
    return text

if __name__ == "__main__":
    sample = Path("sample.txt")
    if sample.exists():
        sample.write_text(sanitize_text(sample.read_text(encoding="utf-8")), encoding="utf-8")
        print("sample.txt sanitized")
    else:
        print("Create sample.txt next to this script to test sanitization.")
