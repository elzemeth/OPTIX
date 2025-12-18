import logging
import os
from pathlib import Path

def setup_logging(config) -> logging.Logger:
    logger = logging.getLogger("optix")
    logger.setLevel(getattr(logging, config.logging.level))
    
    formatter = logging.Formatter(config.logging.format)
    
    if config.logging.console_enabled:
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    
    if config.logging.file_enabled:
        log_dir = Path(config.logging.file_path).parent
        log_dir.mkdir(exist_ok=True)
        
        file_handler = logging.FileHandler(config.logging.file_path)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger
