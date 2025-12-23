import os
import logging
from typing import List
from dataclasses import dataclass

try:
    from google.genai import Client
    from google.genai.types import GenerateContentConfig
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False
    Client = None
    GenerateContentConfig = None

@dataclass
class ProcessedText:
    raw_text: str
    character_corrected: str
    meaning_corrected: str

class TurkishTextProcessor:
    def __init__(self, api_key: str = None):
        self.logger = logging.getLogger(__name__)
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        
        if not GEMINI_AVAILABLE:
            self.logger.warning("TR: google-genai paketi yüklü değil. Metin işleme devre dışı bırakılacak. | EN: google-genai package not installed. Text processing will be disabled. | RU: Пакет google-genai не установлен. Обработка текста будет отключена.")
            self.enabled = False
            return
        
        if not self.api_key:
            self.logger.warning("TR: Gemini API anahtarı bulunamadı. Metin işleme devre dışı bırakılacak. | EN: Gemini API key not found. Text processing will be disabled. | RU: Ключ API Gemini не найден. Обработка текста будет отключена.")
            self.enabled = False
            return
        
        try:
            # TR: Gemini API Client oluştur | EN: Create Gemini API Client | RU: Создать клиент Gemini API
            self.client = Client(api_key=self.api_key)
            
            # TR: Gemini 2.5 Flash model adını belirle | EN: Set Gemini 2.5 Flash model name | RU: Установить имя модели Gemini 2.5 Flash
            # TR: Model adı: gemini-2.5-flash veya gemini-2.0-flash-exp | EN: Model name: gemini-2.5-flash or gemini-2.0-flash-exp | RU: Имя модели: gemini-2.5-flash или gemini-2.0-flash-exp
            self.model_name = 'gemini-2.5-flash'  # TR: Varsayılan model | EN: Default model | RU: Модель по умолчанию
            
            # TR: Generation config | EN: Generation config | RU: Конфигурация генерации
            self.generation_config = GenerateContentConfig(
                temperature=0.1,
                top_k=1,
                top_p=1,
                max_output_tokens=1024,
            )
            
            self.enabled = True
            self.logger.info(f"TR: Türkçe metin işlemcisi başarıyla başlatıldı (google-genai, Model: {self.model_name}) | EN: Turkish text processor initialized successfully (google-genai, Model: {self.model_name}) | RU: Обработчик турецкого текста успешно инициализирован (google-genai, Модель: {self.model_name})")
        except Exception as e:
            self.logger.error(f"TR: Gemini API başlatılamadı: {e} | EN: Failed to initialize Gemini API: {e} | RU: Не удалось инициализировать Gemini API: {e}")
            self.enabled = False
    
    def process_texts(self, texts: List[str]) -> List[ProcessedText]:
        if not self.enabled or not texts:
            return [ProcessedText(text, text, text) for text in texts]
        
        processed_results = []
        
        for text in texts:
            if not text.strip():
                processed_results.append(ProcessedText(text, text, text))
                continue
                
            try:
                character_corrected = self._correct_turkish_characters(text)
                meaning_corrected = self._correct_turkish_meaning(text)
                
                processed_results.append(ProcessedText(
                    raw_text=text,
                    character_corrected=character_corrected,
                    meaning_corrected=meaning_corrected
                ))
                
            except Exception as e:
                self.logger.warning(f"TR: Metin işlenemedi '{text[:50]}...': {e} | EN: Failed to process text '{text[:50]}...': {e} | RU: Не удалось обработать текст '{text[:50]}...': {e}")
                processed_results.append(ProcessedText(text, text, text))
        
        return processed_results
    
    def _correct_turkish_characters(self, text: str) -> str:
        prompt = f"""
Aşağıdaki metindeki Türkçe karakterleri düzelt. Sadece karakter düzeltmesi yap, anlam değiştirme.
Örnek: "merhaba dunya" -> "merhaba dünya"
Örnek: "cok guzel" -> "çok güzel"

Metin: {text}

Düzeltilmiş metin:"""
        
        try:
            response = self._call_gemini_api(prompt)
            return response.strip()
        except Exception as e:
            self.logger.warning(f"TR: Karakter düzeltme başarısız: {e} | EN: Character correction failed: {e} | RU: Исправление символов не удалось: {e}")
            return text
    
    def _correct_turkish_meaning(self, text: str) -> str:
        prompt = f"""
Aşağıdaki metni Türkçe olarak düzelt. Hem karakterleri hem de anlamı düzelt.
OCR hatası olan kelimeleri doğru Türkçe kelimelerle değiştir.
Metnin anlamını koru ama daha okunabilir hale getir.

Metin: {text}

Düzeltilmiş metin:"""
        
        try:
            response = self._call_gemini_api(prompt)
            return response.strip()
        except Exception as e:
            self.logger.warning(f"TR: Anlam düzeltme başarısız: {e} | EN: Meaning correction failed: {e} | RU: Исправление смысла не удалось: {e}")
            return text
    
    def _call_gemini_api(self, prompt: str) -> str:
        # TR: google-genai paketini kullan | EN: Use google-genai package | RU: Использовать пакет google-genai
        try:
            # TR: Model üzerinden içerik üret | EN: Generate content through model | RU: Генерировать контент через модель
            response = self.client.models.generate_content(
                model=f"models/{self.model_name}",
                contents=prompt,
                config=self.generation_config
            )
            
            # TR: Yanıttan metni çıkar | EN: Extract text from response | RU: Извлечь текст из ответа
            if hasattr(response, 'candidates') and len(response.candidates) > 0:
                candidate = response.candidates[0]
                if hasattr(candidate, 'content') and hasattr(candidate.content, 'parts'):
                    if len(candidate.content.parts) > 0:
                        text = candidate.content.parts[0].text
                        if text:
                            return text.strip()
            
            raise Exception("TR: Boş yanıt alındı | EN: Empty response received | RU: Получен пустой ответ")
                
        except Exception as e:
            error_msg = str(e)
            # TR: API key'i loglardan gizle | EN: Hide API key from logs | RU: Скрыть ключ API из логов
            if self.api_key and self.api_key in error_msg:
                error_msg = error_msg.replace(self.api_key, "***API_KEY***")
            self.logger.error(f"TR: Gemini API çağrısı başarısız: {error_msg} | EN: Gemini API call failed: {error_msg} | RU: Вызов Gemini API не удался: {error_msg}")
            raise
    
    def is_available(self) -> bool:
        return self.enabled
