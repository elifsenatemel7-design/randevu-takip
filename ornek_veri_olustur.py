"""21 örnek randevu kaydı üretip randevular.json dosyasına yazar."""

from randevu_takip import (RANDEVU_TURLERI, kaydet, AKTIF, TAMAMLANDI, IPTAL)

ORNEKLER = [
    ("Ayşe Yılmaz",   "02.11.2026", "10:00", "MasajRandevusu",       TAMAMLANDI),
    ("Mehmet Kaya",   "02.11.2026", "11:00", "CiltBakimiRandevusu",  TAMAMLANDI),
    ("Elif Demir",    "03.11.2026", "14:00", "PilatesRandevusu",     TAMAMLANDI),
    ("Can Şahin",     "04.11.2026", "09:00", "SaunaRandevusu",       TAMAMLANDI),
    ("Zeynep Arslan", "05.11.2026", "16:00", "HamamRandevusu",       TAMAMLANDI),
    ("Burak Çelik",   "06.11.2026", "12:00", "MasajRandevusu",       TAMAMLANDI),
    ("Selin Koç",     "09.11.2026", "15:00", "PilatesRandevusu",     TAMAMLANDI),
    ("Emre Aydın",    "10.11.2026", "10:00", "CiltBakimiRandevusu",  TAMAMLANDI),
    ("Deniz Öztürk",  "11.11.2026", "17:00", "SaunaRandevusu",       TAMAMLANDI),
    ("Gamze Polat",   "12.11.2026", "13:00", "HamamRandevusu",       TAMAMLANDI),
    ("Oğuz Kurt",     "13.11.2026", "11:00", "MasajRandevusu",       TAMAMLANDI),
    ("Hande Yıldız",  "16.11.2026", "18:00", "PilatesRandevusu",     IPTAL),
    ("Kerem Aksoy",   "17.11.2026", "09:00", "SaunaRandevusu",       IPTAL),
    ("Pınar Erdem",   "18.11.2026", "14:00", "CiltBakimiRandevusu",  IPTAL),
    ("Murat Tan",     "19.11.2026", "16:00", "MasajRandevusu",       TAMAMLANDI),
    ("Ceren Bulut",   "01.12.2026", "10:00", "MasajRandevusu",       AKTIF),
    ("Tolga Güneş",   "02.12.2026", "11:00", "PilatesRandevusu",     AKTIF),
    ("İrem Acar",     "03.12.2026", "15:00", "HamamRandevusu",       AKTIF),
    ("Barış Özkan",   "07.12.2026", "12:00", "CiltBakimiRandevusu",  AKTIF),
    ("Nehir Çakır",   "10.12.2026", "17:00", "SaunaRandevusu",       AKTIF),
    ("Yusuf Doğan",   "10.12.2026", "18:00", "MasajRandevusu",       AKTIF),
]

if __name__ == "__main__":
    randevular = [
        RANDEVU_TURLERI[tur](i, musteri, tarih, saat, durum)
        for i, (musteri, tarih, saat, tur, durum) in enumerate(ORNEKLER, 1)
    ]
    kaydet(randevular)
    print(f"{len(randevular)} örnek randevu randevular.json dosyasına yazıldı.")
