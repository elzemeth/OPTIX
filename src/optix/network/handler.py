
import socket
import struct
from typing import Optional


class NetworkHandler:
    def __init__(self, config):
        self.config = config
    
    def receive_image_data(self, conn: socket.socket) -> Optional[bytes]:
        try:
            # TR: Socket timeout ayarla (30 saniye) | EN: Set socket timeout (30 seconds) | RU: Установить таймаут сокета (30 секунд)
            conn.settimeout(30.0)
            
            # TR: Görüntü boyutu verisini al (4 byte) | EN: Receive image size data (4 bytes) | RU: Получить данные о размере изображения (4 байта)
            size_data = b''
            while len(size_data) < 4:
                chunk = conn.recv(4 - len(size_data))
                if not chunk:
                    print("TR: Bağlantı kapandı - boyut verisi alınamadı | EN: Connection closed - could not receive size data | RU: Соединение закрыто - не удалось получить данные о размере")
                    return None
                size_data += chunk
            
            if len(size_data) != 4:
                print(f"TR: Geçersiz boyut verisi: {len(size_data)} byte (beklenen: 4) | EN: Invalid size data: {len(size_data)} bytes (expected: 4) | RU: Неверные данные о размере: {len(size_data)} байт (ожидается: 4)")
                return None
            
            size = struct.unpack('!I', size_data)[0]
            
            if size == 0:
                print("TR: Sıfır boyutlu görüntü alındı | EN: Received zero-sized image | RU: Получено изображение нулевого размера")
                return None
            
            if size > self.config.image.max_image_size:
                print(f"TR: Görüntü çok büyük: {size} bayt (maksimum: {self.config.image.max_image_size}) | EN: Image too large: {size} bytes (max: {self.config.image.max_image_size}) | RU: Изображение слишком большое: {size} байт (максимум: {self.config.image.max_image_size})")
                return None
            
            # TR: Görüntü verisini al | EN: Receive image data | RU: Получить данные изображения
            image_data = b''
            bytes_received = 0
            
            while len(image_data) < size:
                remaining = size - len(image_data)
                chunk_size = min(remaining, 64 * 1024)  # TR: 64KB chunk | EN: 64KB chunk | RU: Чанк 64KB
                chunk = conn.recv(chunk_size)
                
                if not chunk:
                    print(f"TR: Bağlantı kapandı - {len(image_data)}/{size} byte alındı | EN: Connection closed - received {len(image_data)}/{size} bytes | RU: Соединение закрыто - получено {len(image_data)}/{size} байт")
                    return None
                
                image_data += chunk
                bytes_received += len(chunk)
            
            if len(image_data) == size:
                print(f"TR: Görüntü verisi alındı: {size} bayt | EN: Image data received: {size} bytes | RU: Данные изображения получены: {size} байт")
                return image_data
            else:
                print(f"TR: Eksik veri: {len(image_data)}/{size} bayt | EN: Incomplete data: {len(image_data)}/{size} bytes | RU: Неполные данные: {len(image_data)}/{size} байт")
                return None
            
        except socket.timeout:
            print("TR: Zaman aşımı - görüntü verisi alınamadı | EN: Timeout - could not receive image data | RU: Таймаут - не удалось получить данные изображения")
            return None
        except socket.error as e:
            print(f"TR: Socket hatası: {e} | EN: Socket error: {e} | RU: Ошибка сокета: {e}")
            return None
        except Exception as e:
            print(f"TR: Görüntü verisi alınırken hata: {e} | EN: Error receiving image data: {e} | RU: Ошибка при получении данных изображения: {e}")
            return None
