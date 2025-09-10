# CSV Birleştirici (CSV Merger)

Bir klasördeki birden fazla CSV dosyasını birleştirip, belirlediğiniz sütunlara göre (ör. profil adı + yorum) tekrar eden kayıtları tespit ederek temizleyen basit ve esnek bir Python aracı.

## Özellikler
- `input/` klasöründeki tüm CSV dosyalarını birleştirir.
- `config.json` içindeki `columns_to_compare` ile satır tekrar edip edilmeyen metinleri tespit eder (hash tabanlı karşılaştırma).
- Birleştirilmiş ve temizlenmiş veriyi `output/` klasörüne tek bir dosya olarak yazar.
- Kod basit ve modülerdir: yapılandırma, dosya işlemleri, birleştirme ve tekrar edilen tespiti ayrı modüllerdedir.
- UTF-8, ayırıcı, dosya uzantısı gibi parametreler yapılandırılabilir.

## Mimari
- `main.py`: Uygulamanın giriş noktası; akışı başlatır.
- `config.py`: `config.json` dosyasını yükler, eksik alanlar için varsayılanları tamamlar.
- `file_handler.py`: CSV dosyalarını listeler/okur/yazar ve klasörleri hazırlar.
- `duplicate_detector.py`: Belirtilen sütunların birleşiminden hash üretip dup kayıtları kaldırır.
- `csv_merger.py`: Okuma, birleştirme, dup temizleme ve çıktı alma iş akışını yürütür.

## Gereksinimler
- Python 3.8+
- Pip ile kurulacak paketler:
  - pandas

Kurulum için aşağıdaki adımları izleyin.

## Kurulum
1. Depoyu klonlayın veya projeyi indirin.
2. (Önerilir) Sanal ortam oluşturun ve etkinleştirin.
3. Bağımlılıkları kurun:

```bash
pip install -r requirements.txt
```

## Yapılandırma (`config.json`)
Ayarlar proje kökündeki `config.json` üzerinden yapılır. Örnek içerik:

```json
{
  "columns_to_compare": ["profile_name", "comment"],
  "input_folder": "input",
  "output_folder": "output",
  "output_filename": "AntalyaAirport.csv",
  "encoding": "utf-8",
  "separator": ",",
  "file_extension": ".csv"
}
```

Alanlar:
- `columns_to_compare`: Tekrar eden tespitinde kullanılacak sütun adları listesi. Satırın bu sütunlarındaki değerler birleştirilip hash alınır; aynı hash’e sahip ilk kayıt dışındakiler kaldırılır.
- `input_folder`: Girdi CSV dosyalarının bulunduğu klasör. Yoksa otomatik oluşturulur.
- `output_folder`: Birleştirilmiş dosyanın yazılacağı klasör. Yoksa otomatik oluşturulur.
- `output_filename`: Çıktı CSV dosyasının adı.
- `encoding`: Okuma/yazma karakter kodlaması (örn. `utf-8`, `utf-8-sig`).
- `separator`: CSV ayırıcı karakteri (örn. `,` veya `;`).
- `file_extension`: Girdi dosyalarının uzantısı (varsayılan `.csv`).

Notlar:
- `columns_to_compare` içinde yer alan sütunlar CSV dosyalarında yoksa uyarı logu düşer ve o sütunlar karşılaştırmaya dahil edilmez.
- Boş (`NaN`) değerler hash üretiminde atlanır.

## Kullanım
1. Birleştirmek istediğiniz CSV dosyalarını `input/` klasörüne kopyalayın.
2. Gerekirse `config.json` ayarlarını düzenleyin.
3. Uygulamayı çalıştırın:

```bash
python main.py
```

Çalışma sonunda özet istatistikler konsola yazdırılır ve çıktı dosyası `output/` klasörüne kaydedilir.

Örnek çıktı istatistikleri:
- İşlenen dosya sayısı
- Birleştirme sonrası toplam satır
- Kaldırılan tekrar sayısı
- Son satır sayısı
- Çıktı dosya yolu

## Klasör Yapısı
```
config.json
config.py
csv_merger.py
duplicate_detector.py
file_handler.py
main.py
input/
output/
```

- `input/`: Girdi CSV’lerinizi buraya koyun
- `output/`: Birleştirilmiş sonuç CSV burada oluşur

## Loglama
Uygulama `logging` ile bilgi ve uyarıları konsola yazar. Hata durumunda ayrıntı konsolda görülebilir. Gerekirse log seviyesi `main.py` içinde `logging.basicConfig(...)` satırı üzerinden değiştirilebilir.

## SSS 
- “Input klasöründe CSV dosyası bulunamadı!”: `input/` klasöründe uzantısı `file_extension` ile eşleşen en az bir dosya olduğundan emin olun.
- Türkçe karakterler bozuk görünüyor: `encoding` değerini `utf-8-sig` yapmayı deneyin.
- Ayırıcı (separator) farklı: Dosyalarınız `;` ile ayrıldıysa `separator` alanını `;` yapın.
- Sütun adları uyuşmuyor: Tüm dosyalarda `columns_to_compare` sütunlarının bulunduğundan emin olun, yoksa eşleşme eksik kalabilir.

## Geliştirme ve Katkı
- İyileştirme ve yeni özellik PR’larına açıktır.
- Birim testleri eklemek, farklı dosya biçimleri veya büyük veri setleri için performans geliştirmeleri sağlamak iyi katkı alanlarıdır.

## Lisans

Bu proje [MIT Lisansı](LICENSE) ile lisanslanmıştır.

---
Sorularınız veya önerileriniz için katkı vermekten çekinmeyin. İyi birleştirmeler!
