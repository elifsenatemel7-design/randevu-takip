# Python ile Randevu Takip Sistemi

İleri Yazılım Teknikleri dersi ödevi. Bir sağlıklı yaşam kompleksi için terminal üzerinden çalışan randevu ve gelir/kâr takip programıdır.

## Özellikler

| Menü | İşlem |
|------|-------|
| 1 | Randevu ekle (müşteri adı, tarih, saat, hizmet) |
| 2 | Randevuları tarihe göre sıralı listele |
| 3 | Müşteri adına göre randevu ara (büyük/küçük harf ve Türkçe karakter duyarlı) |
| 4 | Aktif bir randevuyu iptal et |
| 5 | Aktif bir randevuyu tamamlandı olarak işaretle |
| 6 | Toplam gelir, kâr, kâr yüzdesi, ortalama ücret ve hizmet bazlı rapor |

**Kurallar:** Her randevu 1 saat sürer (09:00–19:00 arası tam saatler). Aynı gün ve saatte iki **aktif** randevu oluşturulamaz (iptal edilmiş randevu saati tekrar boşa çıkar). Geçmiş tarihe randevu verilemez.

## Hizmetler ve Ücretler

| Hizmet | Ücret | Maliyet |
|--------|------:|--------:|
| Masaj | 800 TL | 300 TL |
| Cilt Bakımı | 1200 TL | 500 TL |
| Sauna | 400 TL | 100 TL |
| Pilates | 600 TL | 250 TL |
| Hamam | 700 TL | 280 TL |

Kâr = Ücret − Maliyet. Kâr yüzdesi = Toplam Kâr / Toplam Gelir × 100.

## Kullanılan Konular

- **Fonksiyonlar:** Her işlem ayrı fonksiyondur (`randevu_ekle`, `randevu_ara`, `gelir_kar_hesapla` vb.).
- **OOP ve kalıtım:** `Randevu` temel sınıfından `MasajRandevusu`, `CiltBakimiRandevusu`, `SaunaRandevusu`, `PilatesRandevusu`, `HamamRandevusu` türetilmiştir. Hizmet adı, ücret ve maliyet alt sınıflarda tanımlanır.
- **Hata kontrolü:** Hatalı tarih, saat, menü seçimi veya ID girildiğinde program uyarı verir ve kapanmaz. Bozuk JSON dosyası ve `Ctrl+C` da yönetilir.
- **JSON:** Randevular `randevular.json` dosyasına kaydedilir, program açılırken okunur.
- **NumPy:** Tamamlanan hizmetlerin ortalama ücreti (`np.mean`) ve toplamlar.
- **Pandas:** Hizmet türüne göre tamamlanan sayısı, gelir ve kâr (`groupby` + `agg`).

## Kurulum ve Çalıştırma

```bash
pip install -r requirements.txt
python randevu_takip.py
```

Örnek verileri (21 kayıt) sıfırlamak için:

```bash
python ornek_veri_olustur.py
```

## Dosyalar

- `randevu_takip.py` — ana program
- `ornek_veri_olustur.py` — 21 örnek kayıt üretir
- `randevular.json` — randevu kayıtları
- `requirements.txt` — gerekli kütüphaneler
 ## Gelistirici
 
Elif Sena Temel - İleri Yazılım Teknikleri Ödevi

## Ornek Kullanim

Programi baslattiktan sonra menuden 1-6 arasi bir islem secin.
Randevular randevular.json dosyasina otomatik kaydedilir.
