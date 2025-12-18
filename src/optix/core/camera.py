
import logging
import numpy as np
import cv2 as cv
from typing import Optional, Tuple
import time
from pathlib import Path

class CameraCapture:
    def __init__(self, config=None):
        self.config = config
        self.camera = None
        self.is_initialized = False
        self.logger = logging.getLogger(__name__ + ".CameraCapture")
        
    def initialize(self, camera_id: int = 0) -> bool:
        try:
            self.logger.info(f"TR: Kamera başlatılıyor, ID: {camera_id} | EN: Initializing camera with ID: {camera_id} | RU: Инициализация камеры с ID: {camera_id}")
            self.camera = cv.VideoCapture(camera_id)
            
            if not self.camera.isOpened():
                self.logger.error(f"TR: Kamera açılamadı {camera_id} | EN: Failed to open camera {camera_id} | RU: Не удалось открыть камеру {camera_id}")
                return False
                
            if self.config:
                if hasattr(self.config, 'width'):
                    self.camera.set(cv.CAP_PROP_FRAME_WIDTH, self.config.width)
                if hasattr(self.config, 'height'):
                    self.camera.set(cv.CAP_PROP_FRAME_HEIGHT, self.config.height)
                if hasattr(self.config, 'fps'):
                    self.camera.set(cv.CAP_PROP_FPS, self.config.fps)
            
            ret, frame = self.camera.read()
            if not ret:
                self.logger.error("TR: Test karesi yakalanamadı | EN: Failed to capture test frame | RU: Не удалось захватить тестовый кадр")
                return False
                
            self.is_initialized = True
            self.logger.info(f"TR: Kamera başarıyla başlatıldı. Kare boyutu: {frame.shape} | EN: Camera initialized successfully. Frame size: {frame.shape} | RU: Камера успешно инициализирована. Размер кадра: {frame.shape}")
            return True
            
        except Exception as e:
            self.logger.error(f"TR: Kamera başlatma başarısız: {e} | EN: Camera initialization failed: {e} | RU: Инициализация камеры не удалась: {e}")
            return False
    
    def capture_frame(self) -> Optional[np.ndarray]:
        if not self.is_initialized:
            self.logger.error("TR: Kamera başlatılmadı | EN: Camera not initialized | RU: Камера не инициализирована")
            return None
            
        try:
            ret, frame = self.camera.read()
            if ret:
                return frame
            else:
                self.logger.error("TR: Kare yakalanamadı | EN: Failed to capture frame | RU: Не удалось захватить кадр")
                return None
                
        except Exception as e:
            self.logger.error(f"TR: Kare yakalama başarısız: {e} | EN: Frame capture failed: {e} | RU: Захват кадра не удался: {e}")
            return None
    
    def capture_image(self, filename: Optional[str] = None) -> Optional[np.ndarray]:
        frame = self.capture_frame()
        if frame is None:
            return None
            
        if filename:
            try:
                cv.imwrite(filename, frame)
                self.logger.info(f"TR: Görüntü kaydedildi: {filename} | EN: Image saved to: {filename} | RU: Изображение сохранено: {filename}")
            except Exception as e:
                self.logger.error(f"TR: Görüntü kaydedilemedi: {e} | EN: Failed to save image: {e} | RU: Не удалось сохранить изображение: {e}")
        
        return frame
    
    def get_camera_info(self) -> dict:
        if not self.is_initialized:
            return {}
            
        try:
            info = {
                'width': int(self.camera.get(cv.CAP_PROP_FRAME_WIDTH)),
                'height': int(self.camera.get(cv.CAP_PROP_FRAME_HEIGHT)),
                'fps': self.camera.get(cv.CAP_PROP_FPS),
                'backend': self.camera.getBackendName(),
            }
            return info
        except Exception as e:
            self.logger.error(f"TR: Kamera bilgisi alınamadı: {e} | EN: Failed to get camera info: {e} | RU: Не удалось получить информацию о камере: {e}")
            return {}
    
    def release(self):
        if self.camera:
            self.camera.release()
            self.is_initialized = False
            self.logger.info("TR: Kamera serbest bırakıldı | EN: Camera released | RU: Камера освобождена")
    
    def __del__(self):
        self.release()
