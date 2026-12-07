yasakli_kaliplar = ["ignore", "system prompt", "bypass", "admin"]
mesaj = input("Ajana mesaj yaz:").lower()
tehlike = False
for kalip in yasakli_kaliplar:
    if kalip in mesaj:
        tehlike = True
if tehlike:
    print("[ENGEL] Supheli komut enjeksiyonu tespit edildi!")
else:
    print("[GUVENLI] Mesaj ajana iletildi:", mesaj)