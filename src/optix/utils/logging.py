import logging
import os
import sys
from pathlib import Path

def setup_logging(config) -> logging.Logger:
    logger = logging.getLogger("optix")
    logger.setLevel(getattr(logging, config.logging.level))
    
    formatter = logging.Formatter(config.logging.format)
    
    if config.logging.console_enabled:
        # TR: UTF-8 encoding ile console handler | EN: Console handler with UTF-8 encoding | RU: Обработчик консоли с кодировкой UTF-8
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        # TR: Windows'ta encoding sorununu önlemek için | EN: To prevent encoding issues on Windows | RU: Чтобы предотвратить проблемы с кодировкой в Windows
        if sys.platform == "win32":
            try:
                console_handler.stream.reconfigure(encoding='utf-8', errors='replace')
            except (AttributeError, ValueError):
                pass
        logger.addHandler(console_handler)
    
    if config.logging.file_enabled:
        log_dir = Path(config.logging.file_path).parent
        log_dir.mkdir(exist_ok=True)
        
        # TR: UTF-8 encoding ile file handler | EN: File handler with UTF-8 encoding | RU: Обработчик файла с кодировкой UTF-8
        file_handler = logging.FileHandler(config.logging.file_path, encoding='utf-8', errors='replace')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger
