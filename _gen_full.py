import os
out = os.path.join(r"C:\Users\YuOparyshev\Desktop\svadba", "index.html")

with open(out, "w", encoding="utf-8") as f:
    f.write("<!DOCTYPE html>\n<html lang='ru'>\n<head>\n<meta charset='UTF-8'>\n<meta name='viewport' content='width=device-width,initial-scale=1.0'>\n<title>Виктория и Юрий — Свадьба</title>\n<style>\n")
print("Header written")
