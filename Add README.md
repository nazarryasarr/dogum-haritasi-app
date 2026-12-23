# Doğum Haritası Uygulaması (dogum-haritasi-app)

Kullanıcının doğum tarihi, saati ve konum bilgilerini kullanarak astronomik gezegen konumlarını hesaplayan ve görsel natal doğum haritası oluşturan Python tabanlı web uygulamasıdır.

**Canlı API & Swagger Docs:** [dogum-haritasi-app.onrender.com/docs](https://dogum-haritasi-app.onrender.com/docs)

## Kullanılan Teknolojiler
- **Python 3.10+**
- **PyEphem (`ephem`):** Astronomik gezegen ve ev hesaplamaları
- **Matplotlib:** Doğum haritası grafiği çizimi
- **FastAPI / Streamlit:** Web arayüzü ve API katmanı
- **Pydantic:** API veri modelleri ve doğrulama
- **Geopy:** Şehir/konum bilgisinden enlem ve boylam (koordinat) tespiti

---

### Temel Özellikler (Features)
- **Astrolojik Konum Hesaplama:** Güneş, Ay, yükselen ve diğer gezegenlerin burç ve ev yerleşimlerini hassas bir şekilde hesaplar.
- **Otomatik Koordinat Tespiti:** Girilen şehir/ilçe bilgisinden enlem ve boylam verilerini otomatik olarak çeker.
- **Görsel Natal Harita Çizimi:** Hesaplanan gezegen yerleşimlerini Zodyak çemberi üzerinde yüksek çözünürlüklü grafik olarak görselleştirir.

---

## Proje Klasör Yapısı (Project Structure)
```text
dogum-haritasi-app/
├── app/
│   ├── main.py                # FastAPI uygulamasının giriş noktası
│   ├── constants.py           # Burç ve yorum sabitleri
│   ├── models.py              # Pydantic veri modelleri
│   ├── services.py            # Doğum haritası hesaplama servisleri
│   └── routes/
│       └── birth_chart.py     # Doğum haritası API endpoint'leri
├── tests/
│   └── test_birth_chart.py    # Birim testleri (pytest)
├── script.py                  # Astrolojik hesaplama ve harita çizim fonksiyonları
├── pyproject.toml             # Ruff formatter ve linter ayarları
├── .pre-commit-config.yaml    # Commit öncesi otomatik kontrol ayarları
├── requirements.txt           # Gerekli Python kütüphaneleri
├── .gitignore                 # Git tarafından hariç tutulan dosya kuralları
└── README.md                  # Proje dokümantasyonu
```

---

## Ön Gereksinimler (Prerequisites)
Projeyi bilgisayarınızda çalıştırmadan önce aşağıdaki araçların kurulu olduğundan emin olun!
- **Python 3.10** veya üzeri
- **pip** Python paket yöneticisi
- **Git**

---

## Başlangıç / Kurulum Adımları (Getting Started)

### Local Development

1. Depoyu bilgisayarınıza klonlayın:
```bash
git clone https://github.com/nazarryasarr/dogum-haritasi-app.git
cd dogum-haritasi-app
```

2. Sanal ortam (`venv`) oluşturun ve aktif edin:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

3. Gerekli kütüphaneleri yükleyin:
```bash
pip install -r requirements.txt
```

### Build and Test

Uygulamayı sunucunuzda başlatın:
```bash
uvicorn app.main:app --reload
```

> Eğer proje Streamlit üzerinden çalıştırılıyorsa ilgili giriş dosyasıyla `streamlit run <dosya_adi>.py` komutunu kullanabilirsiniz.

---

## Code Formatting & Linting

Bu projede kod standartlarını korumak için **Ruff** ve **pre-commit** kullanılır. Yapılandırma ayarları `pyproject.toml` dosyasındadır.

### Kurulum
```bash
pip install ruff pre-commit
pre-commit install
```

### Tüm Dosyaları Manuel Kontrol Etme
```bash
pre-commit run --all-files
```

### VS Code ile Kaydederken Otomatik Formatlama
1. VS Code'da Sol Menü → **Extensions** (Eklentiler) kısmından **Ruff** (Astral Software) eklentisini yükleyin.
2. VS Code ayarlarınıza (`settings.json`) aşağıdaki bloğu ekleyin:
```json
{
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.formatOnSave": true
  }
}
```
## API Documentation

API dokümantasyonuna tarayıcı üzerinden aşağıdaki bağlantılardan ulaşabilirsiniz:

- **Swagger UI (Interactive Docs):** https://dogum-haritasi-app.onrender.com/docs
- **ReDoc:** https://dogum-haritasi-app.onrender.com/redoc
- **OpenAPI Schema:** https://dogum-haritasi-app.onrender.com/openapi.json

### Local
Uygulamayı yerelde çalıştırdıktan sonra (`uvicorn app.main:app --reload`):
- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/redoc`

### Contributors
- Nazar Yaşar (@nazarryasarr)
- Onur Arıcı (@aricionur)
