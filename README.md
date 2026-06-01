# Sporcu Analiz Sistemi

Boy, kilo, yaş, cinsiyet ve mevsim bilgilerine göre size en uygun sporları öneren bir Flask web uygulamasıdır. Hiyerarşik makine öğrenmesi modeli (grup + spor sınıflandırıcıları) kullanır.

## Özellikler

- Web arayüzü üzerinden hızlı analiz
- Önce spor **grubu**, ardından en uygun **5 spor** önerisi
- Her öneri için güven / olasılık yüzdesi
- Karanlık tema, mobil uyumlu arayüz

## Gereksinimler

- Python 3.10+
- `sport_model.pkl` dosyası (~2,2 GB) — depoda **yer almaz** (GitHub boyut sınırı). Kendi eğittiğiniz veya size verilen dosyayı `model/` klasörüne koyun.

## Kurulum

```bash
git clone https://github.com/azraksk/sporcuanalizsistemi.git
cd sporcuanalizsistemi

python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

Model dosyasını indirip proje kökünde şu konuma yerleştirin:

```
model/sport_model.pkl
```

## Çalıştırma

```bash
source venv/bin/activate
python app.py
```

Tarayıcıda: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Kullanım

1. Boy (cm), kilo (kg) ve yaş girin.
2. Cinsiyet ve mevsim tercihini seçin.
3. **Analiz Et** ile sonuçları görün.

## Proje yapısı

```
sporcuanalizsistemi/
├── app.py              # Flask uygulaması ve tahmin mantığı
├── model/
│   └── sport_model.pkl # Eğitilmiş model (siz ekleyeceksiniz)
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── requirements.txt
```

## Model notu

Model `scikit-learn 1.6.1` ile kaydedilmiş olabilir; farklı sürümlerde uyarı görülebilir. Tahminler beklenmedik görünürse:

```bash
pip install scikit-learn==1.6.1
```

## Lisans

Bu proje eğitim / kişisel kullanım içindir. Model ve veri seti hakları size aittir; paylaşmadan önce lisans koşullarını kontrol edin.
