import os
import json
import logging
from typing import Dict, Any, Optional
from dataclasses import dataclass

try:
    import supabase
    from supabase import create_client, Client
    SUPABASE_AVAILABLE = True
except ImportError:
    SUPABASE_AVAILABLE = False
    supabase = None
    Client = None

@dataclass
class DatabaseConfig:
    url: str = ""
    key: str = ""
    table_name: str = "ocr_results"
    enabled: bool = False

class Database:
    def __init__(self, config: Optional[DatabaseConfig] = None):
        self.logger = logging.getLogger(__name__ + ".Database")
        
        if config is None:
            config = self._load_config_from_env()
        
        self.config = config
        self.client: Optional[Client] = None

        if self.config.enabled and SUPABASE_AVAILABLE:
            self._initialize_client()
        elif self.config.enabled and not SUPABASE_AVAILABLE:
            self.logger.warning("TR: Supabase yüklü değil ancak veritabanı etkin | EN: Supabase not installed but database is enabled | RU: Supabase не установлен, но база данных включена")
        elif not self.config.enabled:
            self.logger.info("TR: Veritabanı depolama devre dışı | EN: Database storage disabled | RU: Хранилище базы данных отключено")

    def _load_config_from_env(self) -> DatabaseConfig:
        api_key = os.getenv("SUPABASE_SERVICE_KEY") or os.getenv("SUPABASE_KEY", "")
        
        return DatabaseConfig(
            url=os.getenv("SUPABASE_URL", ""),
            key=api_key,
            table_name=os.getenv("SUPABASE_TABLE", "ocr_results"),
            enabled=os.getenv("DATABASE_ENABLED", "false").lower() == "true"
        )
    
    def _initialize_client(self):
        try:
            if not self.config.url or not self.config.key:
                self.logger.error("TR: Veritabanı URL veya anahtarı sağlanmadı | EN: Database URL or key not provided | RU: URL базы данных или ключ не предоставлены")
                return
            
            self.client = create_client(self.config.url, self.config.key)
            self.logger.info("TR: Veritabanı istemcisi başarıyla başlatıldı | EN: Database client initialized successfully | RU: Клиент базы данных успешно инициализирован")
            
        except Exception as e:
            self.logger.error(f"TR: Veritabanı istemcisi başlatılamadı: {e} | EN: Failed to initialize database client: {e} | RU: Не удалось инициализировать клиент базы данных: {e}")
            self.client = None

    def is_available(self) -> bool:
        return self.client is not None

    def insert_result(self, result: Dict[str, Any]) -> bool:
        if not self.is_available():
            self.logger.debug("TR: Veritabanı kullanılamıyor, ekleme atlandı | EN: Database not available, skipping insert | RU: База данных недоступна, вставка пропущена")
            return False
        
        try:
            created_by_input = result.get("created_by") or os.getenv("OPTIX_CREATED_BY")
            
            if created_by_input:
                import uuid
                try:
                    uuid.UUID(created_by_input)
                    created_by = created_by_input
                except ValueError:
                    created_by = str(uuid.uuid5(uuid.NAMESPACE_DNS, created_by_input))
            else:
                import uuid
                created_by = str(uuid.uuid5(uuid.NAMESPACE_DNS, "optix-system"))
            
            # TR: Her metin için 3 versiyon kaydet | EN: Save 3 versions for each text | RU: Сохранить 3 версии для каждого текста
            texts = result.get("texts", [])
            processed_texts = result.get("processed_texts", [])
            confs = result.get("confs", [])
            boxes = result.get("boxes", [])
            
            records_to_insert = []
            
            for i, text in enumerate(texts):
                base_data = {
                    "file": str(result.get("file", "")),
                    "ts": str(result.get("ts", "")),
                    "text_index": i,
                    "confidence": confs[i] if i < len(confs) else 0.0,
                    "box": json.dumps(boxes[i]) if i < len(boxes) else "[]",
                    "created_by": created_by
                }
                
                # TR: Ham metin | EN: Raw text | RU: Исходный текст
                raw_data = base_data.copy()
                raw_data.update({
                    "text_type": "raw",
                    "text": text
                })
                records_to_insert.append(raw_data)
                
                # TR: İşlenmiş metinler varsa | EN: Processed texts if available | RU: Обработанные тексты, если доступны
                if i < len(processed_texts):
                    processed = processed_texts[i]
                    
                    # TR: Karakter düzeltilmiş | EN: Character corrected | RU: Исправлено по символам
                    char_data = base_data.copy()
                    char_data.update({
                        "text_type": "character_corrected",
                        "text": processed.character_corrected
                    })
                    records_to_insert.append(char_data)
                    
                    # TR: Anlam düzeltilmiş | EN: Meaning corrected | RU: Исправлено по смыслу
                    meaning_data = base_data.copy()
                    meaning_data.update({
                        "text_type": "meaning_corrected",
                        "text": processed.meaning_corrected
                    })
                    records_to_insert.append(meaning_data)
                else:
                    # TR: İşlenmiş metin yoksa, ham metni kopyala | EN: If no processed texts, duplicate raw text | RU: Если нет обработанных текстов, дублировать исходный текст
                    char_data = base_data.copy()
                    char_data.update({
                        "text_type": "character_corrected",
                        "text": text
                    })
                    records_to_insert.append(char_data)
                    
                    meaning_data = base_data.copy()
                    meaning_data.update({
                        "text_type": "meaning_corrected",
                        "text": text
                    })
                    records_to_insert.append(meaning_data)
            
            # TR: Toplu ekleme | EN: Batch insert | RU: Пакетная вставка
            response = self.client.table(self.config.table_name).insert(records_to_insert).execute()
            
            if response.data:
                self.logger.debug(f"TR: Başarıyla eklendi: {result.get('file', '')} dosyası için {len(records_to_insert)} kayıt | EN: Successfully inserted {len(records_to_insert)} records for file: {result.get('file', '')} | RU: Успешно вставлено {len(records_to_insert)} записей для файла: {result.get('file', '')}")
                return True
            else:
                self.logger.error("TR: Ekleme başarısız: Veri döndürülmedi | EN: Insert failed: No data returned | RU: Вставка не удалась: данные не возвращены")
                return False
                
        except Exception as e:
            self.logger.error(f"TR: Sonuç eklenemedi: {e} | EN: Failed to insert result: {e} | RU: Не удалось вставить результат: {e}")
            return False
