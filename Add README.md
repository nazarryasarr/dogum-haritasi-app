# Doğum Haritası Uygulaması ("doğum-haritasi-app)

Kullanıcının doğum tarihi, saati ve konum bilgilerini kullanarak astronomik gezegen konumlarını hesaplayan ve görsel natel doğum haritası oluşturan Python tabanlı web uygulamasıdır.

**Canlı API & Swagger Docs::** [dogum-haritasi-app.onrender.com/docs](https://dogum-haritasi-app.onrender.com/docs)

## KULLANILAN TEKNOLOJİLER
- **Python 3.10+**
- **PyEphem (`ephem`):** Astronomik gezegen ve ev hesaplamaları
- **Matplotlib:** Doğum haritası grafiği çizimi
- **Fast API/ Streamlit:** WEB arayüzü ve API katmanı
- **Pydantic:** API veri modelleri ve doğrulama
- **Geopy:** Şehir/konum bilgisinden enlem ve boylam (koordinat) tespiti

-----

### Temel Özellikler (Features)
- **Astrolojik Konum Hesaplama:** Güneş. Ay, yükselen ve diğer gezegenlerin burç ve ev yerleşimlerini hassas bir şekilde hesaplar.
- **Otomatik Koordinat Tespiti:** Girilen şehir/ilçe bilgisinden enlem ve boylam verilerini otomatik olarak çeker.
- **Görsel Natal Harita Çizimi:** Hesaplanan gezegen yerleşimlerini Zodyak çemberi üzerinde yüksek çözünürlüklü grafik olarak görselleştirir.

-----

## Proje Klasör Yapısı (Project Structure)
```text
dogum-haritasi-app/
|__main.py            #Uygulamanın ana giriş noktası ve arayüz katmanı
|__script.py          #Astrolojik hesaplama ve harita çizim fonksiyonları
|__requirements.txt   #Gerekli Python kütüphaneleri
|__.gitignore         #Git tarafından hariç tutulan dosya kuralları
|__README.md          #Proje dokümantasyonu
```
-----

## Ön Gereksinimler (Prerequisites)
Projeyi bilgisayarınızda çalıştırmadan önce aşağıdaki araçların kurulu olduğundan emin olun!
- **Python 3.10** veya üzeri
- **pip** Python paket yöneticisi
- **Git**

-----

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
streamlit run main.py
```

> Eğer proje FastAPI üzerinden çalıştırılıyorsa `uvicorn app.main:app --reload` komutunu kullanın.

## Code Formatting & Linting

Bu projede kod standartlarını korumak için **Ruff** ve **pre-commit** kullanılır. Yapılandırma ayarları `pyproject.toml` dosyasındadır.

### Kurulum
```bash
pip install ruff pre-commit
pre-commit install

pip install ruff pre-commit
pre-commit install
```

### Contributors
Nazar Yaşar (@nazarryasarr)
Onur Arıcı (@aricionur)
```

