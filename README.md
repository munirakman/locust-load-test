# Enuygun.com — Locust Yük Testi

**Locust** + **POM (Page Object Model)** kullanılarak hazırlanmış performans test projesi.  
Enuygun.com uçuş arama modülünün yük altındaki davranışını ölçer.

---

## Proje Yapısı

```
enuygun-locust/
│
├── locustfile.py          # Ana test dosyası — senaryoyu yönetir
│
├── pages/                 # POM: Her sayfa için ayrı class
│   ├── __init__.py
│   ├── home_page.py       # Ana sayfa işlemleri
│   └── search_page.py     # Uçuş arama sayfası işlemleri
│
├── config.py              # Tüm parametreler tek yerde
├── requirements.txt       # Python bağımlılıkları
└── reports/               # Test raporları (otomatik oluşur)
```

---

## Kurulum

### 1. Repoyu Klonla

```bash
git clone https://github.com/KULLANICI_ADIN/enuygun-locust.git
cd enuygun-locust
```

### 2. Virtual Environment Oluştur (Önerilen)

```bash
# Oluştur
python -m venv venv

# Aktifleştir — macOS/Linux:
source venv/bin/activate

# Aktifleştir — Windows:
venv\Scripts\activate
```

### 3. Bağımlılıkları Yükle

```bash
pip install -r requirements.txt
```

---

## Testi Çalıştırma

### Yöntem A: Web Arayüzü ile (Önerilen — Görsel)

```bash
locust -f locustfile.py --host https://www.enuygun.com

Raporların yansıması için:
locust -f locustfile.py --host https://www.enuygun.com --html reports/report.html --csv reports/result
```

Sonra tarayıcıda aç: **http://localhost:8089**

Açılan ekranda:

- **Number of users:** `1` (case gereksinimi)
- **Spawn rate:** `1` (saniyede kaç kullanıcı başlatılsın)
- **Host:** `https://www.enuygun.com`
- **Start swarming** butonuna tıkla

### Yöntem B: Terminal (Headless — Rapor için)

```bash
# reports/ klasörünü oluştur (ilk seferinde)
mkdir -p reports

# Testi çalıştır ve CSV rapor üret
locust -f locustfile.py \
  --host https://www.enuygun.com \
  --headless \
  --users 1 \
  --spawn-rate 1 \
  --run-time 60s \
  --csv reports/result \
  --html reports/report.html
```

---

## Raporlar

Test bittikten sonra `reports/` klasöründe şunlar oluşur:

```
reports/
├── report.html                  # ← Bunu tarayıcıda aç (grafikler var)
├── result_stats.csv             # Özet istatistikler
├── result_stats_history.csv     # Zaman serisi verisi
└── result_failures.csv          # Hata detayları
```

### HTML Raporunu Açma

```bash
# macOS
open reports/report.html

# Linux
xdg-open reports/report.html

# Windows
start reports/report.html
```

---

## Konfigürasyon (config.py)

Tüm test parametrelerini `config.py` dosyasından yönetebilirsin:

```python
# Bekleme süreleri (saniye)
THINK_TIME_HOMEPAGE = (1.0, 3.0)   # Ana sayfada 1-3 sn bekle
THINK_TIME_SEARCH   = (2.0, 5.0)   # Sonuçlarda 2-5 sn bekle
THINK_TIME_BETWEEN  = (0.5, 1.5)   # Görevler arası 0.5-1.5 sn

# Yeni rota eklemek:
FLIGHT_ROUTES = [
    {"from": "IST", "to": "ESB", "date": "2025-08-01", "label": "Istanbul → Ankara"},
    # buraya ekle...
]


## Test Senaryosu

```

[Kullanıcı Başlar]
↓
[1] Ana Sayfayı Aç (GET /)
↓
1-3 sn bekle
↓
[2] Rastgele Rota Seç
↓
[2] Uçuş Ara (GET /ucak-bileti/ist-esb/?gidis=...&yetiskin=1&sinif=ekonomi)
↓
2-5 sn bekle
↓
[Sonraki iterasyon]

```

### Ölçülen Metrikler

| Metrik                              | Açıklama                    |
| ----------------------------------- | --------------------------- |
| **Response Time (avg/p50/p95/p99)** | İsteklerin ne kadar sürdüğü |
| **Requests/sec (RPS)**              | Saniyedeki istek sayısı     |
| **Failure Rate (%)**                | Hata oranı                  |
| **Min / Max**                       | En hızlı ve en yavaş yanıt  |

### Başarısızlık Kriterleri

- Ana sayfa HTTP 200 dönmezse → **failure**
- Ana sayfa 5 saniyeden yavaşsa → **failure**
- Arama HTTP 5xx dönerse → **failure**
- Arama 10 saniyeden yavaşsa → **failure**

---

## Kullanılan Teknolojiler

- **[Locust](https://locust.io/)** — Python tabanlı yük testi aracı
- **POM (Page Object Model)** — Test tasarım deseni
- Python 3.8+

---

## Notlar

- Case gereksinimlerine göre **1 sanal kullanıcı** varsayılan ayardır
- Web arayüzünden (localhost:8089) kullanıcı sayısını artırabilirsin
- `--headless` modu CI/CD pipeline'ları için uygundur
```
