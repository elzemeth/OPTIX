
import socket
import struct
from typing import Optional


class NetworkHandler:
    def __init__(self, config):
        self.config = config
    
    def receive_image_data(self, conn: socket.socket) -> Optional[bytes]:
        try:
            size_data = conn.recv(4)
            if not size_data:
                return None
            
            size = struct.unpack('!I', size_data)[0]
            image_data = b''
            
            while len(image_data) < size:
                chunk = conn.recv(min(size - len(image_data), 4096))
                if not chunk:
                    break
                image_data += chunk
            
            return image_data if len(image_data) == size else None
            
        except Exception as e:
            print(f"TR: Görüntü verisi alınırken hata: {e} | EN: Error receiving image data: {e} | RU: Ошибка при получении данных изображения: {e}")
            return None
