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
