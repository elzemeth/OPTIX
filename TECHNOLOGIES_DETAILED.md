# OPTIX Projesi - Kullanılan Tüm Teknolojiler ve Yöntemler

## İçindekiler
1. [Programlama Dili ve Çerçeveler](#programlama-dili-ve-çerçeveler)
2. [OCR Teknolojileri](#ocr-teknolojileri)
3. [Görüntü İşleme Teknolojileri](#görüntü-işleme-teknolojileri)
4. [AI ve Makine Öğrenmesi](#ai-ve-makine-öğrenmesi)
5. [Veritabanı Teknolojileri](#veritabanı-teknolojileri)
6. [Ağ ve İletişim Teknolojileri](#ağ-ve-iletişim-teknolojileri)
7. [Client-Side Teknolojiler](#client-side-teknolojiler)
8. [Geliştirme Araçları](#geliştirme-araçları)
9. [Algoritmalar ve Yöntemler](#algoritmalar-ve-yöntemler)
10. [Güvenlik ve Kimlik Doğrulama](#güvenlik-ve-kimlik-doğrulama)

---

## 1. Programlama Dili ve Çerçeveler

### Python
- **Versiyon:** Python 3.9
- **Kullanım Alanları:**
  - Ana programlama dili
  - Server-side işlemler
  - Client-side işlemler (Raspberry Pi)
  - Scripting ve otomasyon

### Python Standart Kütüphaneleri
- **`socket`**: TCP/IP ağ iletişimi
- **`threading`**: Çoklu thread yönetimi
- **`subprocess`**: Sistem komutlarını çalıştırma
- **`json`**: JSON veri formatı işleme
- **`logging`**: Loglama sistemi
- **`time`**: Zaman işlemleri ve bekleme
- **`os`**: İşletim sistemi arayüzü
- **`pathlib`**: Dosya yolu işlemleri
- **`tempfile`**: Geçici dosya oluşturma
- **`hashlib`**: Hash fonksiyonları (SHA-256)
- **`uuid`**: UUID oluşturma
- **`struct`**: Binary veri paketleme
- **`dataclasses`**: Veri sınıfları
- **`typing`**: Tip ipuçları
- **`difflib.SequenceMatcher`**: Metin benzerlik karşılaştırması
- **`signal`**: Process sinyalleri (SIGTERM)

---

## 2. OCR Teknolojileri

### PaddleOCR
- **Versiyon:** 3.0+
- **Dil Desteği:** 80+ dil
  - İngilizce (en)
  - Türkçe (tr)
  - Çince (ch)
  - Arapça (ar)
  - Fransızca (fr)
  - Almanca (de)
  - İspanyolca (es)
  - Japonca (ja)
  - Korece (ko)
  - Rusça (ru)
  - Ve 70+ dil daha
- **Özellikler:**
  - GPU hızlandırma desteği (CUDA)
  - CPU fallback desteği
  - Çoklu dil desteği
  - Yüksek doğruluk oranı
  - Gerçek zamanlı işleme
  - Bounding box koordinatları
  - Güven skorları (confidence scores)

### PaddlePaddle
- **Versiyon:** 3.0+
- **GPU Versiyonu:** paddlepaddle-gpu>=3.0.0
- **CPU Versiyonu:** paddlepaddle>=3.0.0 (macOS için)
- **Özellikler:**
  - CUDA desteği (NVIDIA GPU)
  - Otomatik GPU/CPU algılama
  - Derin öğrenme framework'ü
  - Model optimizasyonu
  - Batch processing

### OCR İşleme Stratejileri
1. **Minimal Strategy:**
   - Max side limit: 6000px
   - INTER_AREA interpolation
   - Hızlı işleme

2. **Enhanced Strategy:**
   - Max side limit: 4000px
   - Yüksek kaliteli resize
   - CLAHE (Contrast Limited Adaptive Histogram Equalization)
   - Sharpening
   - Denoising

3. **Original Strategy:**
   - Orijinal boyutta işleme
   - Hiçbir ön işleme yok

### OCR Sonuç Formatları
- **Eski Format:** `[[[x1, y1], [x2, y2], [x3, y3], [x4, y4]], (text, confidence)]`
- **Yeni Format:** Dictionary formatı
  - `rec_texts`: Tanınan metinler
  - `rec_scores`: Güven skorları
  - `rec_polys`: Poligon koordinatları
  - `dt_polys`: Tespit poligonları

---

## 3. Görüntü İşleme Teknolojileri

### OpenCV (cv2)
- **Versiyon:** 4.8+
- **Kullanım Alanları:**
  - Görüntü okuma/yazma
  - Görüntü yeniden boyutlandırma
  - Görüntü ön işleme
  - Renk uzayı dönüşümleri
  - Görüntü filtreleme

### OpenCV Özellikleri
- **Interpolation Metodları:**
  - `cv.INTER_AREA`: Yüksek kaliteli küçültme
  - `cv.INTER_LINEAR`: Doğrusal interpolasyon
  - `cv.INTER_CUBIC`: Kübik interpolasyon

- **Görüntü Ön İşleme:**
  - **Denoising:**
    - `cv.fastNlMeansDenoising()`: Hızlı non-local means denoising
    - Güç: 10 (varsayılan)
    - Resize sonrası: 5 (varsayılan)
  
  - **Sharpening:**
    - Kernel convolution
    - Kernel gücü: 0.5 (varsayılan)
    - Resize sonrası: 0.3 (varsayılan)
  
  - **Contrast Enhancement:**
    - `cv.convertScaleAbs()`: Alpha=1.2, Beta=10
    - CLAHE (Contrast Limited Adaptive Histogram Equalization)
    - Clip limit: 2.0 (varsayılan)
  
  - **Resize:**
    - Max side limit: 4000px (enhanced), 6000px (minimal)
    - Aspect ratio korunur
    - Bounding box koordinatları otomatik ölçeklenir

### NumPy
- **Versiyon:** 1.24+
- **Kullanım Alanları:**
  - Görüntü array işlemleri
  - Matematiksel hesaplamalar
  - Array manipülasyonu
  - Veri dönüşümleri

### Desteklenen Görüntü Formatları
- **JPEG/JPG:** `.jpg`, `.jpeg`
- **PNG:** `.png` (compression level: 6)
- **BMP:** `.bmp`
- **TIFF:** `.tiff`
- **RAW Formatlar:**
  - `.raw`
  - `.cr2` (Canon)
  - `.nef` (Nikon)
  - `.arw` (Sony)
- **DNG:** Digital Negative (varsayılan RAW format)

### Kamera Ayarları
- **Çözünürlük:** 4608x2592 (varsayılan)
- **FPS:** 5 (varsayılan)
- **JPEG Kalitesi:** 100 (varsayılan)
- **Maksimum Görüntü Boyutu:** 20 MB

---

## 4. AI ve Makine Öğrenmesi

### Google Gemini API
- **Paket:** google-genai>=1.0.0
- **Model:** gemini-2.5-flash
- **Fallback Modeller:**
  - gemini-2.0-flash-exp
  - gemini-1.5-flash
- **API Özellikleri:**
  - `GenerateContentConfig` kullanımı
  - Temperature: 0.1 (düşük, tutarlı sonuçlar için)
  - Top-k: 1
  - Top-p: 1
  - Max output tokens: 1024

### Metin İşleme Yöntemleri
1. **Karakter Düzeltme (Character Correction):**
   - Türkçe karakter düzeltme (ç, ğ, ı, ö, ş, ü)
   - OCR hatalarını düzeltme
   - Örnek: "merhaba dunya" → "merhaba dünya"

2. **Anlam Düzeltme (Meaning Correction):**
   - Bağlam farkındalıklı düzeltme
   - OCR hatalarını anlamsal olarak düzeltme
   - Metin okunabilirliğini artırma

3. **3 Versiyonlu Depolama:**
   - Raw text (ham OCR sonucu)
   - Character corrected (karakter düzeltilmiş)
   - Meaning corrected (anlam düzeltilmiş)

---

## 5. Veritabanı Teknolojileri

### Supabase
- **Versiyon:** 2.0+
- **Tür:** PostgreSQL (cloud-based)
- **Özellikler:**
  - REST API
  - Row-Level Security (RLS)
  - Otomatik API oluşturma
  - Real-time subscriptions
  - Authentication

### Supabase Client
- **Paket:** supabase>=2.0.0
- **Kullanım:**
  - `create_client()`: Client oluşturma
  - `table().insert()`: Batch insert
  - `table().select()`: Query işlemleri

### Veritabanı Şeması
- **Tablo:** `results`
- **Alanlar:**
  - `id`: BIGSERIAL PRIMARY KEY
  - `file`: TEXT (dosya adı)
  - `ts`: TEXT (timestamp)
  - `text_index`: INTEGER (metin indeksi)
  - `text_type`: TEXT CHECK (raw, character_corrected, meaning_corrected)
  - `text`: TEXT (metin içeriği)
  - `confidence`: DECIMAL(5,4) (0.0-1.0)
  - `box`: JSONB (bounding box koordinatları)
  - `created_by`: TEXT (kullanıcı UUID)
  - `created_at`: TIMESTAMP WITH TIME ZONE

### İndeksler
- `idx_results_file`: Dosya adına göre
- `idx_results_ts`: Timestamp'e göre
- `idx_results_text_type`: Metin tipine göre
- `idx_results_created_by`: Kullanıcıya göre
- `idx_results_created_at`: Tarihe göre

### Row-Level Security (RLS)
- **Read Policy:** Tüm kullanıcılar okuyabilir
- **Insert Policy:** Tüm kullanıcılar ekleyebilir
- **Update Policy:** Sadece kayıt sahibi güncelleyebilir

### Batch İşlemler
- Toplu insert işlemleri
- Her metin için 3 kayıt (raw, character_corrected, meaning_corrected)
- Tek bir database çağrısı ile tüm kayıtlar

---

## 6. Ağ ve İletişim Teknolojileri

### TCP/IP Sockets
- **Protokol:** TCP (Transmission Control Protocol)
- **Port:** 5000 (varsayılan, OPTIX_PORT environment variable ile değiştirilebilir)
- **Host:** 0.0.0.0 (tüm arayüzler, OPTIX_HOST environment variable ile değiştirilebilir)
- **Socket Tipi:** `socket.AF_INET` (IPv4), `socket.SOCK_STREAM` (TCP)
- **SO_REUSEADDR:** Aktif (port yeniden kullanımı için)

### İletim Protokolü ve Süreleri

#### Görüntü İletim Protokolü
- **Protokol:** TCP/IP (Binary Stream)
- **İletim Sıklığı:** 
  - **Client → Server:** Her 4 saniyede bir görüntü (CAMERA_INTERVAL_SEC = 4)
  - **Minimum Capture Aralığı:** 1.5 saniye (kamera serbest bırakılması için)
  - **Probe Sıklığı:** Her 5. capture'da bir (performans için)

#### Veri Transfer Detayları
1. **Bağlantı Kurulumu:**
   - **Client Connection Timeout:** 10 saniye
   - **Server Socket Timeout:** 30 saniye (görüntü alma için)
   - **Connection Retry:**
     - Max attempts: 10
     - Retry delay: 5 saniye
     - Exponential backoff yok (sabit delay)

2. **Veri Paketleme:**
   - **Boyut Header:** 4 byte (big-endian unsigned integer)
   - **Format:** `struct.pack('!I', size)` / `struct.unpack('!I', data)`
   - **Byte Order:** Big-endian (network byte order)

3. **Chunked Transfer:**
   - **Chunk Boyutu:** 64 KB (65,536 byte)
   - **Buffer Boyutu:** 1 MB (1,048,576 byte) - varsayılan
   - **Transfer Metodu:**
     - Client: `socket.sendall()` - garantili gönderim
     - Server: `socket.recv(chunk_size)` - chunked okuma
   - **Maksimum Görüntü Boyutu:** 20 MB (20,971,520 byte)

4. **Veri Akışı:**
   ```
   Client → Server:
   1. [4 byte: görüntü boyutu]
   2. [N byte: görüntü verisi (chunked)]
   
   Server → Client:
   (Şu an için yok - tek yönlü iletişim)
   ```

### Socket İşlemleri
- **Server:**
  - `socket.socket(socket.AF_INET, socket.SOCK_STREAM)`
  - `socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)`
  - `socket.bind((host, port))`
  - `socket.listen(max_connections)` - varsayılan: 5
  - Threading ile çoklu bağlantı desteği
  - Her bağlantı için ayrı thread (daemon thread)

- **Client:**
  - `socket.socket(socket.AF_INET, socket.SOCK_STREAM)`
  - `socket.settimeout(10.0)` - bağlantı timeout
  - `socket.connect((host, port))`
  - `socket.sendall()`: Tüm veriyi gönderme (garantili)
  - `socket.send()`: Chunked gönderim (64 KB chunks)
  - `socket.recv()`: Chunked veri alma (64 KB chunks)

### Veri Transfer Protokolü
1. **Boyut Gönderme:**
   - 4 byte big-endian unsigned integer
   - `size.to_bytes(4, byteorder='big')`
   - Format: `!I` (network byte order, unsigned int)

2. **Veri Gönderme:**
   - Chunked transfer (64 KB chunks)
   - `sendall()` ile garantili gönderim
   - Toplam gönderim kontrolü
   - Hata durumunda retry mekanizması

3. **Veri Alma:**
   - Boyut okuma (4 byte)
   - Chunked okuma (64 KB chunks)
   - Buffer size: 1 MB (varsayılan)
   - Timeout: 30 saniye

### İletim Zamanlaması ve Süreleri

#### Client-Side Zamanlamalar
- **Kamera Capture Aralığı:** 4 saniye (CAMERA_INTERVAL_SEC)
- **Minimum Capture Aralığı:** 1.5 saniye (kamera serbest bırakılması için)
- **Probe Çalıştırma:** Her 5. capture'da bir (20 saniyede bir)
- **Process Temizleme:** Her capture öncesi ve sonrası
- **Kamera Serbest Bırakma Bekleme:** 0.5 saniye (capture sonrası)
- **Retry Arası Bekleme:** 2 saniye (capture retry'leri arasında)

#### Server-Side Zamanlamalar
- **Socket Timeout:** 30 saniye (görüntü alma için)
- **Connection Timeout:** 10 saniye (client bağlantısı için)
- **Image Processing:** Gerçek zamanlı (görüntü geldiğinde)

#### Reconnection Mantığı
- **Max Reconnect Attempts:** 10
- **Reconnect Delay:** 5 saniye (sabit)
- **Connection Timeout:** 10 saniye
- **Başarılı Bağlantı Sonrası:** reconnect_attempts sıfırlanır

### Network Buffer Yönetimi
- **Server Buffer Size:** 1 MB (1,048,576 byte) - varsayılan
- **Client Chunk Size:** 64 KB (65,536 byte)
- **Max Image Size:** 20 MB (20,971,520 byte)
- **Buffer Overflow Koruması:** Maksimum boyut kontrolü

### Threading ve Concurrency
- **Server Threading:**
  - Ana thread: Bağlantı kabul etme
  - Client thread: Her bağlantı için ayrı thread
  - Daemon threads: Ana program kapanınca otomatik kapanır
  - Max concurrent connections: 5 (varsayılan)

- **Client Threading:**
  - Ana thread: BLE ve WiFi yönetimi
  - Streaming thread: Kamera akışı
  - Daemon thread: Streaming thread

### Error Handling ve Recovery
- **Socket Errors:**
  - Connection refused
  - Connection timeout
  - Broken pipe
  - Timeout exceptions

- **Recovery Mekanizmaları:**
  - Automatic reconnection
  - Retry logic
  - Graceful degradation
  - Error logging

### İletim Protokolü Özeti

#### Client → Server İletişimi
```
Protokol: TCP/IP (IPv4)
Port: 5000
Host: 0.0.0.0 (server), 192.168.1.122 (client default)

İletim Sıklığı:
├── Görüntü Gönderimi: Her 4 saniyede bir
├── Probe Çalıştırma: Her 20 saniyede bir (her 5. capture)
└── Minimum Aralık: 1.5 saniye (kamera serbest bırakılması için)

Veri Formatı:
├── [4 byte: görüntü boyutu (big-endian)]
└── [N byte: görüntü verisi (chunked, 64 KB chunks)]

Timeout Değerleri:
├── Connection: 10 saniye
├── Socket Read: 30 saniye
└── Capture: 12 saniye (3 retry ile)

Reconnection:
├── Max Attempts: 10
├── Delay: 5 saniye (sabit)
└── Reset: Başarılı bağlantı sonrası
```

#### Server → Client İletişimi
- **Şu an için yok:** Tek yönlü iletişim (client → server)
- **Gelecek:** Status mesajları, komutlar için kullanılabilir

### Threading
- **Threading Modülü:** `threading`
- **Kullanım:**
  - Her client bağlantısı için ayrı thread
  - Daemon threads
  - Thread-safe işlemler
  - Max concurrent: 5 bağlantı

### HTTP İstemcisi
- **Paket:** requests>=2.25.0
- **Kullanım:**
  - Supabase REST API çağrıları
  - GET, POST istekleri
  - Header yönetimi
  - JSON veri gönderme/alma

---

## 7. Client-Side Teknolojiler

### Raspberry Pi Kamera Araçları
- **rpicam-still:**
  - Modern libcamera tabanlı
  - Yüksek çözünürlük desteği
  - Autofocus desteği
  - Exposure kontrolü
  - Denoise desteği

- **raspistill:**
  - Eski kamera aracı (fallback)
  - Temel özellikler

- **rpicam-hello:**
  - Metadata okuma
  - Exposure time, gain, FPS bilgisi

### Kamera Profilleri
1. **Quality Profile:**
   - Çözünürlük: 4608x2592
   - Kalite: 100
   - Exposure: sport
   - Autofocus: continuous, normal range, fast speed

2. **Lowlight Profile:**
   - Çözünürlük: 3072x1728
   - Kalite: 92
   - Shutter: 8000µs
   - Denoise: cdn_fast

3. **Motion Profile:**
   - Çözünürlük: 3072x1728
   - Kalite: 90
   - Shutter: 4000µs
   - Autofocus: full range

### Bluetooth Low Energy (BLE)
- **BlueZ:** Linux Bluetooth stack
- **D-Bus:** Sistem mesajlaşma
- **GATT (Generic Attribute Profile):**
  - Services
  - Characteristics
  - Descriptors

### BLE Servisleri
- **WiFi Service UUID:** 12345678-1234-5678-9abc-123456789abc
- **Characteristics:**
  - Credential Characteristic (write)
  - Status Characteristic (read, notify)
  - Command Characteristic (write)

### D-Bus
- **Paket:** python-dbus (sistem paketi)
- **Kullanım:**
  - BlueZ entegrasyonu
  - GATT servis kaydı
  - LE Advertising
  - System bus kullanımı

### GLib
- **Paket:** python-gi (sistem paketi)
- **Kullanım:**
  - Main loop
  - Event handling
  - D-Bus main loop

### Watchdog
- **Paket:** watchdog (opsiyonel)
- **Kullanım:**
  - Dosya sistemi izleme
  - WiFi credentials dosya değişiklikleri
  - Observer pattern

### WiFi Yönetimi
- **wpa_supplicant:** WiFi yapılandırması
- **iwgetid:** WiFi bağlantı kontrolü
- **iwlist:** WiFi ağ tarama
- **dhcpcd:** DHCP client

### Process Yönetimi
- **pgrep:** Process bulma
- **signal.SIGTERM:** Process sonlandırma
- **subprocess:** Sistem komutları

---

## 8. Geliştirme Araçları

### Paket Yönetimi
- **setuptools:** 61.0+
- **wheel:** Paket oluşturma
- **pip:** Paket yükleme

### Kod Formatlama
- **Black:**
  - Line length: 88 karakter
  - Target version: Python 3.8+
  - Auto-formatting

### Import Sıralama
- **isort:**
  - Profile: black
  - Line length: 88
  - Multi-line output: 3

### Tip Kontrolü
- **mypy:**
  - Python version: 3.8
  - Warn return any: true
  - Disallow untyped defs: true
  - Ignore missing imports: true

### Test Framework
- **pytest:**
  - Min version: 7.0
  - Coverage: pytest-cov
  - Test paths: tests/

### Coverage
- **coverage:**
  - Source: src/optix
  - Omit: tests, venv
  - Exclude lines: pragma, __repr__, AssertionError

---

## 9. Algoritmalar ve Yöntemler

### Metin Benzerlik Algoritması
- **SequenceMatcher (difflib):**
  - Ratio hesaplama: 0.0-1.0
  - Normalized karşılaştırma
  - Case-insensitive
  - Whitespace normalization
  - Varsayılan threshold: 0.8

### Değişiklik Tespiti
- **Diff Algoritması:**
  - Added text tespiti
  - Removed text tespiti
  - Metin karşılaştırması
  - Benzerlik skoru

### Bounding Box Ölçekleme
- **Koordinat Dönüşümü:**
  - Scale factor hesaplama
  - X ve Y eksenleri ayrı ölçekleme
  - Poligon noktaları ölçekleme
  - Orijinal koordinatlara dönüşüm

### Güven Filtreleme
- **Threshold Filtering:**
  - Varsayılan threshold: 0.5
  - Configurable threshold
  - Confidence score karşılaştırması
  - Filtrelenmiş sonuçlar

### Retry Mekanizması
- **Exponential Backoff:**
  - Max retries: 3
  - Retry delay: 2 saniye
  - Process temizleme
  - Error handling

### Hysteresis Algoritması
- **Profile Switching:**
  - Hysteresis hits: 2
  - Kararlılık kontrolü
  - Profil değişikliği gecikmesi
  - Gürültü azaltma

### Process Yönetimi
- **Kill Camera Processes:**
  - pgrep ile process bulma
  - SIGTERM ile sonlandırma
  - Process temizleme
  - Bekleme süreleri

---

## 10. Güvenlik ve Kimlik Doğrulama

### Hash Fonksiyonları
- **SHA-256:**
  - Serial number hashing
  - Password hashing
  - Device ID oluşturma

### UUID
- **UUID v4:** Rastgele UUID
- **UUID v5:** Deterministik UUID (NAMESPACE_DNS)
- **Kullanım:**
  - Device identification
  - User identification
  - Created_by field

### API Key Yönetimi
- **Environment Variables:**
  - GEMINI_API_KEY
  - SUPABASE_KEY
  - SUPABASE_URL
- **Güvenlik:**
  - API key'ler loglardan gizlenir
  - .gitignore ile korunur
  - Environment variable kullanımı

### Kimlik Doğrulama
- **Supabase Authentication:**
  - Username/password hash
  - User lookup
  - Active user kontrolü
  - Session yönetimi

### Veri Güvenliği
- **Row-Level Security (RLS):**
  - Kullanıcı bazlı erişim
  - Foreign key constraints
  - Data isolation

---

## 11. Loglama ve İzleme

### Python Logging
- **Logging Modülü:** `logging`
- **Seviyeler:**
  - DEBUG
  - INFO
  - WARNING
  - ERROR
  - CRITICAL

### Log Formatı
- **Format:** `[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s`
- **Çıktılar:**
  - Console (stdout/stderr)
  - File (logs/optix.log)
  - UTF-8 encoding

### Çoklu Dil Desteği
- **TR/EN/RU Format:**
  - Tüm log mesajları 3 dilde
  - Format: "TR: ... | EN: ... | RU: ..."
  - Unicode desteği

### JSONL Logging
- **Format:** JSON Lines
- **Dosya:** ocr_results.jsonl
- **İçerik:**
  - Timestamp
  - Filename
  - Texts
  - Confidences
  - Boxes
  - Similarity scores

---

## 12. Yapılandırma Yönetimi

### Environment Variables
- **OPTIX_HOST:** Server host (varsayılan: 0.0.0.0)
- **OPTIX_PORT:** Server port (varsayılan: 5000)
- **OPTIX_DEBUG:** Debug mode (varsayılan: true)
- **OPTIX_OCR_LANG:** OCR dili (varsayılan: en)
- **OPTIX_TEXT_SIMILARITY_THRESHOLD:** Benzerlik eşiği (varsayılan: 0.8)
- **OPTIX_SAVE_DIR:** Görüntü kayıt dizini
- **OPTIX_AUTO_CLEANUP:** Otomatik temizlik
- **OPTIX_LOG_LEVEL:** Log seviyesi
- **OPTIX_LOG_FILE:** Dosyaya log yazma
- **DATABASE_ENABLED:** Veritabanı etkinleştirme
- **SUPABASE_URL:** Supabase URL
- **SUPABASE_KEY:** Supabase API key
- **SUPABASE_TABLE:** Tablo adı
- **TEXT_PROCESSING_ENABLED:** Metin işleme etkinleştirme
- **GEMINI_API_KEY:** Gemini API key
- **PROCESS_CHARACTER_CORRECTION:** Karakter düzeltme
- **PROCESS_MEANING_CORRECTION:** Anlam düzeltme
- **OPTIX_CREATED_BY:** Created_by değeri

### Config Dosyası
- **.env:** Environment variables
- **env.example:** Örnek yapılandırma
- **Otomatik yükleme:** Config sınıfı otomatik yükler

### Dataclass Yapılandırması
- **ServerConfig:** Sunucu ayarları
- **OCRConfig:** OCR ayarları
- **ImageConfig:** Görüntü ayarları
- **LoggingConfig:** Loglama ayarları
- **DatabaseConfig:** Veritabanı ayarları
- **TextProcessingConfig:** Metin işleme ayarları

---

## 13. Hata Yönetimi ve İyileştirmeler

### Exception Handling
- **Try-Except Blokları:**
  - Graceful degradation
  - Fallback mekanizmaları
  - Error logging

### Timeout Yönetimi

#### Socket Timeouts
- **Client Connection Timeout:** 10 saniye
  - `socket.settimeout(10.0)` - bağlantı kurma için
- **Server Socket Timeout:** 30 saniye
  - `conn.settimeout(30.0)` - görüntü verisi alma için
- **Socket Read Timeout:** 30 saniye (görüntü transferi sırasında)
- **Socket Write Timeout:** Yok (blocking mode)

#### Process Timeouts
- **OCR Initialization Timeout:** 15 saniye
  - Thread-based timeout kontrolü
  - 0.5 saniye aralıklarla kontrol
  - Timeout sonrası mock OCR'a geçiş
- **Capture Timeout:** 12 saniye
  - `subprocess.run(timeout=12)` - rpicam-still için
  - Retry mekanizması ile 3 deneme
- **Probe Timeout:** 3 saniye
  - `subprocess.run(timeout=3)` - rpicam-hello için
  - 800ms internal timeout
- **Camera Tool Timeout:** 800ms
  - rpicam-still `--timeout 800` parametresi
  - rpicam-hello `--timeout 800ms` parametresi

#### Subprocess Timeouts
- **Bluetooth Commands:** 3-5 saniye
  - `bluetoothctl show`: 3 saniye
  - `bluetoothctl discoverable/pairable`: 5 saniye
  - `bluetoothctl system-alias`: 5 saniye
- **WiFi Commands:** 5 saniye
  - `iwgetid`: Anında
  - `iwlist scan`: Anında
  - `systemctl restart dhcpcd`: 5 saniye bekleme

### Connection Management
- **Max Connections:** 5 (varsayılan, OPTIX_MAX_CONNECTIONS ile değiştirilebilir)
- **Connection Queue:** `socket.listen(max_connections)`
- **Connection Handling:**
  - Her bağlantı için ayrı thread
  - Daemon threads (ana program kapanınca otomatik kapanır)
  - Sequential connection processing

#### Reconnection Logic
- **Max Reconnect Attempts:** 10
- **Reconnect Delay:** 5 saniye (sabit, exponential backoff yok)
- **Reconnect Reset:** Başarılı bağlantı sonrası attempt sayacı sıfırlanır
- **Connection States:**
  - Connecting: 10 saniye timeout
  - Connected: Aktif bağlantı
  - Disconnected: Yeniden bağlanma denemesi
  - Failed: Max attempts sonrası durdurma

#### Connection Lifecycle
1. **Initial Connection:**
   - Timeout: 10 saniye
   - Retry: Yok (ilk deneme)
   
2. **Active Connection:**
   - Socket timeout: 30 saniye (veri alma için)
   - Keep-alive: Yok (TCP default)
   
3. **Disconnection:**
   - Automatic detection
   - Reconnection attempt: 5 saniye sonra
   - Max attempts: 10
   
4. **Cleanup:**
   - Socket close
   - Thread termination
   - Resource cleanup

### Resource Cleanup
- **Image Cleanup:**
  - Otomatik temizlik
  - Manuel temizlik
  - Temp file yönetimi

- **Process Cleanup:**
  - Camera process temizleme
  - Thread cleanup
  - Socket cleanup

---

## 14. Performans Optimizasyonları

### GPU Hızlandırma
- **CUDA:** NVIDIA GPU desteği
- **Otomatik Algılama:** GPU varsa kullanır
- **CPU Fallback:** GPU yoksa CPU kullanır

### Threading
- **Multi-threading:**
  - Her connection için thread
  - Daemon threads
  - Thread-safe operations

### Batch Processing
- **Database Batch Inserts:**
  - Tek seferde çoklu kayıt
  - Performans artışı
  - Transaction yönetimi

### Image Optimization
- **Resize Strategies:**
  - Minimal: 6000px limit
  - Enhanced: 4000px limit
  - Original: Orijinal boyut

### Memory Management
- **Chunked Transfer:**
  - 64 KB chunks
  - Memory efficient
  - Large image support

---

## 15. Platform Desteği

### İşletim Sistemleri
- **Windows:**
  - Full support
  - GPU acceleration
  - UTF-8 encoding fixes

- **Linux:**
  - Full support
  - GPU acceleration
  - BLE support (Raspberry Pi)

- **macOS:**
  - CPU-only support
  - PaddlePaddle limitation
  - No GPU acceleration

### Donanım Gereksinimleri
- **RAM:** 4GB+ önerilir
- **GPU:** NVIDIA GPU (opsiyonel)
- **CPU:** Multi-core önerilir
- **Disk:** Model dosyaları için alan

---

## 16. Özel Özellikler

### Çoklu Dil Loglama
- **TR/EN/RU:** Tüm mesajlar 3 dilde
- **Unicode Desteği:** UTF-8 encoding
- **Windows Fix:** cp1254 → UTF-8

### Mock OCR
- **Fallback Mode:**
  - PaddleOCR yoksa mock kullanır
  - Development için
  - Test için

### Profil Bazlı Kamera Ayarları
- **Adaptive Profiles:**
  - Quality
  - Lowlight
  - Motion
  - Otomatik seçim

### Metin Versiyonlama
- **3 Versiyon:**
  - Raw
  - Character corrected
  - Meaning corrected
  - Karşılaştırma için

---

## Özet İstatistikler

### Teknoloji Sayıları
- **Toplam Python Paketi:** 9
- **Desteklenen OCR Dilleri:** 80+
- **Desteklenen Görüntü Formatları:** 9
- **Kamera Profilleri:** 3
- **OCR İşleme Stratejileri:** 3
- **Metin Versiyonları:** 3
- **Platform Desteği:** 3 (Windows, Linux, macOS)
- **Timeout Türleri:** 8+ farklı timeout
- **Retry Mekanizmaları:** 3 (capture, connection, API)

### Performans Metrikleri
- **Görüntü İletim Sıklığı:** Her 4 saniyede bir
- **Minimum Capture Aralığı:** 1.5 saniye
- **Probe Sıklığı:** Her 20 saniyede bir (her 5. capture)
- **Chunk Boyutu:** 64 KB
- **Buffer Boyutu:** 1 MB
- **Max Görüntü Boyutu:** 20 MB
- **Max Concurrent Connections:** 5
- **Max Reconnect Attempts:** 10
- **Reconnect Delay:** 5 saniye

### Protokol Detayları
- **Ağ Protokolü:** TCP/IP (IPv4)
- **Port:** 5000 (varsayılan)
- **Byte Order:** Big-endian (network byte order)
- **Header Boyutu:** 4 byte
- **Transfer Metodu:** Chunked (64 KB)
- **Connection Timeout:** 10 saniye
- **Socket Timeout:** 30 saniye
- **Bluetooth:** BLE (GATT)
- **HTTP:** REST API (Supabase, Gemini)

### Sistem Özellikleri
- **Threading:** Multi-threaded (daemon threads)
- **GPU Desteği:** CUDA (NVIDIA)
- **Veritabanı:** PostgreSQL (Supabase)
- **AI Model:** Gemini 2.5 Flash
- **Hash Algorithm:** SHA-256
- **UUID Versiyonu:** v4 (random), v5 (deterministic)

### Zamanlama Detayları
- **Capture Interval:** 4 saniye
- **Min Capture Interval:** 1.5 saniye
- **Probe Interval:** 20 saniye (her 5. capture)
- **Process Cleanup Delay:** 1 saniye
- **Camera Release Delay:** 0.5 saniye
- **Retry Delay:** 2 saniye
- **Reconnect Delay:** 5 saniye
- **BLE Advertising Check:** 15 saniye
- **WiFi Check Interval:** 15 saniye

### Timeout Değerleri
- **Client Connection:** 10 saniye
- **Server Socket:** 30 saniye
- **OCR Initialization:** 15 saniye
- **Capture Process:** 12 saniye
- **Probe Process:** 3 saniye
- **Camera Tool:** 800ms
- **Bluetooth Commands:** 3-5 saniye
- **WiFi Commands:** 5 saniye

---

**Son Güncelleme:** 2025-12-22
**Proje Versiyonu:** 1.0.0
**Python Versiyonu:** 3.8+

