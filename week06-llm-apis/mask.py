import re
from pathlib import Path

folder = Path(__file__).parent / "private"
text = (folder / "raw.txt").read_text(encoding="utf-8")

text = re.sub(r"\S+@\S+", "someone@upi", text)              # UPI IDs
text = re.sub(r"https?://\S+", "https://link", text)         # links
text = re.sub(r"\d*[Xx]{2,}\d+|\*+\d+", "XX1234", text)      # account and card endings
text = re.sub(r"(?<![\d,.])\d{7,}(?![\d,.]*\d)", "123456789", text)   # phone and reference numbers

(folder / "masked.txt").write_text(text, encoding="utf-8")
print(text)