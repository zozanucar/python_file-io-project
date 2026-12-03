# ⚽ Futbolcuları Takımlarına Ayırma (Python Dosya İşlemleri)

Bir metin dosyasındaki futbolcu listesini okuyup her takım için ayrı bir dosya oluşturan Python programı. Dosya okuma/yazma ve metin işleme pratiği için yazıldı.

## Ne yapıyor?

1. `futbolcular.txt` dosyasını satır satır okur.
2. Her satırı oyuncu adı ve takım olarak ikiye ayırır.
3. Oyuncuları takımlarına göre üç dosyaya yazar:
   - `gs.txt`: Galatasaray
   - `fb.txt`: Fenerbahçe
   - `bjk.txt`: Beşiktaş

## Girdi dosyası formatı

`futbolcular.txt` içinde her satır `İsim,(Takım)` şeklinde olmalı:

```
Mauro Icardi,(Galatasaray)
Edin Dzeko,(Fenerbahçe)
Ciro Immobile,(Beşiktaş)
```

## Hata yönetimi

- **Boş satırlar** atlanır.
- **Formatı bozuk satırlar** ekrana uyarı yazılarak atlanır, program durmaz.
- **`futbolcular.txt` bulunamazsa** program anlaşılır bir hata mesajı verip kapanır.

## Öğrendiklerim

- `with open(...)` ile güvenli dosya açma ve `encoding="utf-8"` ile Türkçe karakter desteği
- `strip()`, `split()`, `replace()` ile metin işleme
- `try / except FileNotFoundError` ile hata yakalama
- Bir fonksiyondan birden fazla değer döndürme (`return isim, takım`)

## Çalıştırma

`futbolcular.txt` dosyasını kodla aynı klasöre koyup çalıştır:

```bash
python "dosya işlemlerii2.py"
```
