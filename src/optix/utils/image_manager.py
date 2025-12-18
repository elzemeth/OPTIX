import os
import cv2 as cv
import numpy as np
from typing import Tuple
from pathlib import Path
import time

class ImageManager:
    def __init__(self, config):
        self.config = config
        self.image_count = 0
        self.save_dir = Path(config.save_directory)
        self.save_dir.mkdir(exist_ok=True)
    
    def save_image(self, img: np.ndarray, image_size: int) -> Tuple[str, str]:
        timestamp = int(time.time())
        filename = f"image_{timestamp:04d}.jpg"
        filepath = str(self.save_dir / filename)
        
        cv.imwrite(filepath, img)
        self.image_count += 1
        
        return filename, filepath
    
    def cleanup_image(self, filepath: str):
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
        except Exception as e:
            print(f"TR: Temizleme başarısız: {filepath}: {e} | EN: Failed to cleanup {filepath}: {e} | RU: Не удалось очистить {filepath}: {e}")
