import json, os
parts = []
parts.append("<!DOCTYPE html>\n<html lang='ru'>\n<head>\n<meta charset='UTF-8'>\n<meta name='viewport' content='width=device-width,initial-scale=1.0'>\n<title>Виктория и Юрий — Свадьба</title>\n<style>\n")
parts.append("@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400;1,500&family=Great+Vibes&family=Montserrat:wght@300;400;500;600&display=swap');\n\n")
out = r"C:\Users\YuOparyshev\Desktop\svadba\_index_parts.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(parts, f, ensure_ascii=False)
print("j1 ok", len(parts))
