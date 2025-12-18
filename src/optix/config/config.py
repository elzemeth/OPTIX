import os
from dataclasses import dataclass
from typing import Dict, Any

def load_env_file():
    env_file = ".env"
    if os.path.exists(env_file):
        with open(env_file, 'r') as f:
            for line in f:
                if '=' in line and not line.startswith('#'):
                    try:
                        key, value = line.strip().split('=', 1)
                        os.environ[key] = value
                    except:
                        continue

load_env_file()

@dataclass
class ServerConfig:
    host: str = "0.0.0.0"
    port: int = 5000
    debug: bool = True
    max_connections: int = 5
    buffer_size: int = 1024 * 1024

@dataclass
class OCRConfig:
    language: str = "en" 
    debug: bool = True
    confidence_threshold: float = 0.5
    text_similarity_threshold: float = 0.8
    results_file: str = "ocr_results.jsonl"
    num_threads: int = 4

@dataclass
class ImageConfig:
    save_directory: str = "received_images"
    auto_cleanup: bool = False
    save_processed: bool = False
    max_image_size: int = 20 * 1024 * 1024
    supported_formats: tuple = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.raw', '.cr2', '.nef', '.arw')
    preferred_format: str = "raw"
    raw_format: str = "dng"
    png_compression: int = 6
    camera_width: int = 4608
    camera_height: int = 2592
    camera_fps: int = 5
    jpeg_quality: int = 100
    enable_preprocessing: bool = True
    sharpen_kernel: float = 0.5
    contrast_alpha: float = 1.2
    contrast_beta: int = 10
    denoise_strength: int = 10
    resize_sharpen_strength: float = 0.3
    resize_clahe_clip_limit: float = 2.0
    resize_denoise_strength: int = 5
    ocr_processing_strategy: str = "minimal"

@dataclass
class LoggingConfig:
    level: str = "INFO"
    format: str = "[%(asctime)s] [%(levelname)s] [%(name)s] %(message)s"
    file_enabled: bool = True
    file_path: str = "logs/optix.log"
    console_enabled: bool = True

@dataclass
class DatabaseConfig:
    enabled: bool = False
    url: str = ""
    key: str = ""
    table_name: str = "ocr_results"

@dataclass
class TextProcessingConfig:
    enabled: bool = False
    gemini_api_key: str = ""
    process_character_correction: bool = True
    process_meaning_correction: bool = True

class Config:
    def __init__(self):
        self.server = ServerConfig(
            host=os.getenv("OPTIX_HOST", "0.0.0.0"),
            port=int(os.getenv("OPTIX_PORT", "5000")),
            debug=os.getenv("OPTIX_DEBUG", "true").lower() == "true"
        )
        
        self.ocr = OCRConfig(
            language=os.getenv("OPTIX_OCR_LANG", "en"),
            debug=os.getenv("OPTIX_OCR_DEBUG", "true").lower() == "true",
            text_similarity_threshold=float(os.getenv("OPTIX_TEXT_SIMILARITY_THRESHOLD", "0.8"))
        )
        
        self.image = ImageConfig(
            save_directory=os.getenv("OPTIX_SAVE_DIR", "received_images"),
            auto_cleanup=os.getenv("OPTIX_AUTO_CLEANUP", "false").lower() == "true"
        )
        
        self.logging = LoggingConfig(
            level=os.getenv("OPTIX_LOG_LEVEL", "INFO").upper(),
            file_enabled=os.getenv("OPTIX_LOG_FILE", "true").lower() == "true"
        )
        
        self.database = DatabaseConfig(
            enabled=os.getenv("DATABASE_ENABLED", "false").lower() == "true",
            url=os.getenv("SUPABASE_URL", ""),
            key=os.getenv("SUPABASE_KEY", ""),
            table_name=os.getenv("SUPABASE_TABLE", "ocr_results")
        )
        
        self.text_processing = TextProcessingConfig(
            enabled=os.getenv("TEXT_PROCESSING_ENABLED", "false").lower() == "true",
            gemini_api_key=os.getenv("GEMINI_API_KEY", ""),
            process_character_correction=os.getenv("PROCESS_CHARACTER_CORRECTION", "true").lower() == "true",
            process_meaning_correction=os.getenv("PROCESS_MEANING_CORRECTION", "true").lower() == "true"
        )
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "server": self.server.__dict__,
            "ocr": self.ocr.__dict__,
            "image": self.image.__dict__,
            "logging": self.logging.__dict__,
            "database": self.database.__dict__,
            "text_processing": self.text_processing.__dict__
        }
    
    def validate(self) -> bool:
        try:
            assert 1 <= self.server.port <= 65535, "Port must be between 1-65535"
            assert self.server.buffer_size > 0, "Buffer size must be positive"
            assert 0.0 <= self.ocr.confidence_threshold <= 1.0, "OCR confidence must be 0-1"
            assert 0.0 <= self.ocr.text_similarity_threshold <= 1.0, "Text similarity threshold must be 0-1"
            assert self.image.max_image_size > 0, "Max image size must be positive"
            
            return True
            
        except AssertionError as e:
            print(f"TR: Yapılandırma doğrulama hatası: {e} | EN: Configuration validation error: {e} | RU: Ошибка проверки конфигурации: {e}")
            return False
        except Exception as e:
            print(f"TR: Beklenmeyen doğrulama hatası: {e} | EN: Unexpected validation error: {e} | RU: Неожиданная ошибка проверки: {e}")
            return False

config = Config()