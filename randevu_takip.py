"""Sağlıklı Yaşam Kompleksi - Randevu ve Gelir Takip Sistemi.

Terminal üzerinden çalışır. Randevular randevular.json dosyasında saklanır.
"""

import json
import os
from datetime import datetime

import numpy as np
import pandas as pd

DOSYA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "randevular.json")
TARIH_FORMATI = "%d.%m.%Y"
# Her randevu 1 saat sürer; son randevu 19:00'da başlar, 20:00'de biter.
SAATLER = [f"{s:02d}:00" for s in range(9, 20)]

AKTIF, TAMAMLANDI, IPTAL = "Aktif", "Tamamlandı", "İptal"


# ----------------------------------------------------------------------
# SINIFLAR (OOP + Kalıtım)
# ----------------------------------------------------------------------
class Randevu:
    """Tüm randevu türleri için temel sınıf."""

    HIZMET = "Genel Hizmet"
    UCRET = 500.0     # müşteriden alınan ücret (TL)
    MALIYET = 200.0   # kompleksin hizmet başına maliyeti (TL)

    def __init__(self, randevu_id, musteri, tarih, saat, durum=AKTIF,
                 ucret=None, maliyet=None):
        self.randevu_id = randevu_id
        self.musteri = musteri
        self.tarih = tarih      # "GG.AA.YYYY"
        self.saat = saat        # "SS:00"
        self.durum = durum
        self.ucret = self.UCRET if ucret is None else float(ucret)
        self.maliyet = self.MALIYET if maliyet is None else float(maliyet)

    @property
    def hizmet(self):
        return self.HIZMET

    @property
    def kar(self):
        return self.ucret - self.maliyet

    def aktif_mi(self):
        return self.durum == AKTIF

    def tamamla(self):
        self.durum = TAMAMLANDI

    def iptal_et(self):
        self.durum = IPTAL

    def to_dict(self):
        return {
            "id": self.randevu_id,
            "tur": type(self).__name__,
            "musteri": self.musteri,
            "tarih": self.tarih,
            "saat": self.saat,
            "hizmet": self.hizmet,
            "ucret": self.ucret,
            "maliyet": self.maliyet,
            "durum": self.durum,
        }

    @classmethod
    def from_dict(cls, veri):
        sinif = RANDEVU_TURLERI.get(veri.get("tur"), Randevu)
        return sinif(veri["id"], veri["musteri"], veri["tarih"], veri["saat"],
                     veri.get("durum", AKTIF), veri.get("ucret"), veri.get("maliyet"))

    def __str__(self):
        return (f"#{self.randevu_id:<3} {self.musteri:<18} {self.tarih} {self.saat}  "
                f"{self.hizmet:<12} {self.ucret:>8.2f} TL  [{self.durum}]")


class MasajRandevusu(Randevu):
    HIZMET = "Masaj"
    UCRET = 800.0
    MALIYET = 300.0


class CiltBakimiRandevusu(Randevu):
    HIZMET = "Cilt Bakımı"
    UCRET = 1200.0
    MALIYET = 500.0


class SaunaRandevusu(Randevu):
    HIZMET = "Sauna"
    UCRET = 400.0
    MALIYET = 100.0


class PilatesRandevusu(Randevu):
    HIZMET = "Pilates"
    UCRET = 600.0
    MALIYET = 250.0


class HamamRandevusu(Randevu):
    HIZMET = "Hamam"
    UCRET = 700.0
    MALIYET = 280.0


# Menüdeki sıra -> sınıf
HIZMET_SINIFLARI = [MasajRandevusu, CiltBakimiRandevusu, SaunaRandevusu,
                    PilatesRandevusu, HamamRandevusu]
RANDEVU_TURLERI = {s.__name__: s for s in HIZMET_SINIFLARI}


# ----------------------------------------------------------------------
# YARDIMCI FONKSİYONLAR
# ----------------------------------------------------------------------
def tr_kucuk(metin):
    """Türkçe harflere duyarlı küçük harfe çevirme (İ/I sorunu için)."""
    return metin.replace("İ", "i").replace("I", "ı").lower()


def yukle():
    """JSON dosyasından randevuları okur. Dosya yoksa/bozuksa boş liste döner."""
    if not os.path.exists(DOSYA):
        return []
    try:
        with open(DOSYA, "r", encoding="utf-8") as f:
            return [Randevu.from_dict(v) for v in json.load(f)]
    except (json.JSONDecodeError, KeyError, TypeError, OSError) as hata:
        print(f"UYARI: Kayıt dosyası okunamadı ({hata}). Boş liste ile başlanıyor.")
        return []


def kaydet(randevular):
    """Randevuları JSON dosyasına yazar."""
    try:
        with open(DOSYA, "w", encoding="utf-8") as f:
            json.dump([r.to_dict() for r in randevular], f,
                      ensure_ascii=False, indent=2)
    except OSError as hata:
        print(f"UYARI: Dosyaya kaydedilemedi: {hata}")


def sonraki_id(randevular):
    return max((r.randevu_id for r in randevular), default=0) + 1


def tarih_oku():
    """Geçerli ve geçmiş olmayan bir tarih alır (GG.AA.YYYY)."""
    while True:
        metin = input("Tarih (GG.AA.YYYY): ").strip()
        try:
            tarih = datetime.strptime(metin, TARIH_FORMATI)
        except ValueError:
            print("Hatalı tarih! Örnek: 15.12.2026")
            continue
        if tarih.date() < datetime.now().date():
            print("Geçmiş bir tarihe randevu verilemez.")
            continue
        return tarih.strftime(TARIH_FORMATI)


def saat_oku(tarih):
    """Çalışma saatleri içinde geçerli bir saat alır (09:00 - 19:00)."""
    while True:
        metin = input(f"Saat ({SAATLER[0]} - {SAATLER[-1]}, tam saat): ").strip()
        try:
            saat = datetime.strptime(metin, "%H:%M").strftime("%H:%M")
        except ValueError:
            print("Hatalı saat! Örnek: 14:00")
            continue
        if saat not in SAATLER:
            print(f"Randevular {SAATLER[0]} ile {SAATLER[-1]} arasında, tam saatlerde verilir.")
            continue
        zaman = datetime.strptime(f"{tarih} {saat}", f"{TARIH_FORMATI} %H:%M")
        if zaman <= datetime.now():
            print("Geçmiş bir saate randevu verilemez.")
            continue
        return saat


def hizmet_sec():
    print("\nHizmetler:")
    for i, s in enumerate(HIZMET_SINIFLARI, 1):
        print(f"  {i}. {s.HIZMET:<12} {s.UCRET:>7.0f} TL")
    while True:
        try:
            secim = int(input("Hizmet no: "))
            if 1 <= secim <= len(HIZMET_SINIFLARI):
                return HIZMET_SINIFLARI[secim - 1]
        except ValueError:
            pass
        print(f"Lütfen 1 ile {len(HIZMET_SINIFLARI)} arasında bir sayı girin.")

# Ayni tarih ve saatte AKTIF randevu varsa True doner (iptal/tamamlananlar sayilmaz)
def cakisma_var_mi(randevular, tarih, saat):
    """Aynı gün ve saatte AKTİF bir randevu var mı?"""
    return any(r.aktif_mi() and r.tarih == tarih and r.saat == saat
               for r in randevular)


def id_ile_bul(randevular, metin):
    try:
        hedef = int(metin)
    except ValueError:
        return None
    return next((r for r in randevular if r.randevu_id == hedef), None)


# ----------------------------------------------------------------------
# ANA İŞLEM FONKSİYONLARI
# ----------------------------------------------------------------------
def randevu_ekle(randevular):
    musteri = input("Müşteri adı: ").strip()
    if not musteri:
        print("Müşteri adı boş olamaz.")
        return
    tarih = tarih_oku()
    saat = saat_oku(tarih)
    if cakisma_var_mi(randevular, tarih, saat):
        print(f"Bu tarih ve saatte ({tarih} {saat}) zaten aktif bir randevu var!")
        return
    sinif = hizmet_sec()
    yeni = sinif(sonraki_id(randevular), musteri, tarih, saat)
    randevular.append(yeni)
    kaydet(randevular)
    print("Randevu eklendi:", yeni)


def randevulari_listele(randevular):
    if not randevular:
        print("Kayıtlı randevu yok.")
        return
    def anahtar(r):
        return datetime.strptime(f"{r.tarih} {r.saat}", f"{TARIH_FORMATI} %H:%M")
    print(f"\n{'ID':<4} {'Müşteri':<18} {'Tarih':<10} {'Saat':<5}  {'Hizmet':<12} {'Ücret':>11}  Durum")
    print("-" * 80)
    for r in sorted(randevular, key=anahtar):
        print(r)
    print(f"\nToplam {len(randevular)} randevu.")


def randevu_ara(randevular):
    aranan = tr_kucuk(input("Aranacak müşteri adı: ").strip())
    if not aranan:
        print("Arama metni boş olamaz.")
        return
    bulunanlar = [r for r in randevular if aranan in tr_kucuk(r.musteri)]
    if not bulunanlar:
        print("Eşleşen randevu bulunamadı.")
        return
    for r in bulunanlar:
        print(r)


def _aktif_secimi_yap(randevular, islem):
    aktifler = [r for r in randevular if r.aktif_mi()]
    if not aktifler:
        print("İşlem yapılabilecek aktif randevu yok.")
        return None
    for r in aktifler:
        print(r)
    secilen = id_ile_bul(aktifler, input(f"{islem} edilecek randevu ID: ").strip())
    if secilen is None:
        print("Geçersiz ID veya randevu aktif değil.")
    return secilen


def randevu_iptal_et(randevular):
    r = _aktif_secimi_yap(randevular, "İptal")
    if r:
        r.iptal_et()
        kaydet(randevular)
        print("Randevu iptal edildi:", r)


def randevu_tamamla(randevular):
    r = _aktif_secimi_yap(randevular, "Tamamlanan")
    if r:
        r.tamamla()
        kaydet(randevular)
        print("Randevu tamamlandı olarak işaretlendi:", r)

# Tamamlanan randevulardan toplam gelir, kar ve kar yuzdesini hesaplar (NumPy)
def gelir_kar_hesapla(randevular):
    tamamlananlar = [r for r in randevular if r.durum == TAMAMLANDI]
    if not tamamlananlar:
        print("Henüz tamamlanan hizmet yok.")
        return
    ucretler = np.array([r.ucret for r in tamamlananlar])
    maliyetler = np.array([r.maliyet for r in tamamlananlar])

    gelir = ucretler.sum()
    kar = gelir - maliyetler.sum()
    kar_yuzdesi = kar / gelir * 100

    print(f"\nTamamlanan hizmet sayısı : {len(tamamlananlar)}")
    print(f"Toplam gelir             : {gelir:,.2f} TL")
    print(f"Toplam kâr               : {kar:,.2f} TL")
    print(f"Kâr yüzdesi              : %{kar_yuzdesi:.2f}")
    print(f"Ortalama hizmet ücreti   : {np.mean(ucretler):,.2f} TL  (NumPy)")

    hizmet_raporu(tamamlananlar)


def hizmet_raporu(tamamlananlar):
    """Pandas ile hizmet türüne göre özet tablo."""
    df = pd.DataFrame({
        "Hizmet": [r.hizmet for r in tamamlananlar],
        "Ücret": [r.ucret for r in tamamlananlar],
        "Kâr": [r.kar for r in tamamlananlar],
    })
    ozet = df.groupby("Hizmet").agg(
        Tamamlanan=("Ücret", "count"),
        Gelir=("Ücret", "sum"),
        Kâr=("Kâr", "sum"),
    )
    ozet["Kâr %"] = (ozet["Kâr"] / ozet["Gelir"] * 100).round(2)
    print("\nHizmet türüne göre rapor (Pandas):")
    print(ozet.sort_values("Gelir", ascending=False).to_string())


# ----------------------------------------------------------------------
# MENÜ
# ----------------------------------------------------------------------
MENU = """
===== RANDEVU TAKİP SİSTEMİ =====
1. Randevu Ekle
2. Randevuları Listele
3. Randevu Ara
4. Randevu İptal Et
5. Randevu Tamamla
6. Gelir / Kâr Hesapla
0. Çıkış
"""


def main():
    randevular = yukle()
    islemler = {
        "1": randevu_ekle,
        "2": randevulari_listele,
        "3": randevu_ara,
        "4": randevu_iptal_et,
        "5": randevu_tamamla,
        "6": gelir_kar_hesapla,
    }
    while True:
        try:
            print(MENU)
            secim = input("Seçiminiz: ").strip()
            if secim == "0":
                print("Görüşmek üzere!")
                break
            islem = islemler.get(secim)
            if islem is None:
                print("Geçersiz seçim, lütfen 0-6 arasında bir sayı girin.")
                continue
            islem(randevular)
        except (KeyboardInterrupt, EOFError):
            print("\nÇıkılıyor...")
            break
        except Exception as hata:  # program beklenmedik hatada kapanmasın
            print(f"Beklenmeyen bir hata oluştu: {hata}")


if __name__ == "__main__":
    main()
