# Her öğrenci bir sözlük, sınıf bu sözlüklerin listesi
sinif = [
    {"ad": "Ayşe", "puan": 85, "devamsizlik": 0},
    {"ad": "Berk", "puan": 48, "devamsizlik": 4},
    {"ad": "Can", "puan": 78, "devamsizlik": 2},
    {"ad": "Deniz", "puan": 92, "devamsizlik": 1},
    {"ad": "Elif", "puan": 61, "devamsizlik": 9},
]

toplam = 0.0
for no, ogrenci in enumerate(sinif, start=1):
    print(f"{no}. {ogrenci['ad']}: {ogrenci['puan']}")
    toplam += ogrenci["puan"]

ortalama = toplam / len(sinif)
print(f"Ortalama: {ortalama:.1f}")

puanlar = [o["puan"] for o in sinif]
print(f"En yüksek: {max(puanlar)}, en düşük: {min(puanlar)}")

gecenler = [o["ad"] for o in sinif if o["puan"] >= 50]
print(f"Geçen {len(gecenler)} kişi: " + ", ".join(gecenler))