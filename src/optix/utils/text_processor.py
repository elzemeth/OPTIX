import os
import logging
import requests
import json
from typing import List, Dict, Any
from dataclasses import dataclass

@dataclass
class ProcessedText:
    raw_text: str
    character_corrected: str
    meaning_corrected: str

class TurkishTextProcessor:
    def __init__(self, api_key: str = None):
        self.logger = logging.getLogger(__name__)
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        
        if not self.api_key:
            self.logger.warning("TR: Gemini API anahtarı bulunamadı. Metin işleme devre dışı bırakılacak. | EN: Gemini API key not found. Text processing will be disabled. | RU: Ключ API Gemini не найден. Обработка текста будет отключена.")
            self.enabled = False
            return
            
        self.base_url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"
        self.enabled = True
        self.logger.info("TR: Türkçe metin işlemcisi başarıyla başlatıldı | EN: Turkish text processor initialized successfully | RU: Обработчик турецкого текста успешно инициализирован")
    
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
        url = f"{self.base_url}?key={self.api_key}"
        
        payload = {
            "contents": [{
                "parts": [{
                    "text": prompt
                }]
            }],
            "generationConfig": {
                "temperature": 0.1,
                "topK": 1,
                "topP": 1,
                "maxOutputTokens": 1024,
            }
        }
        
        headers = {
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            
            if "candidates" in result and len(result["candidates"]) > 0:
                candidate = result["candidates"][0]
                if "content" in candidate and "parts" in candidate["content"]:
                    return candidate["content"]["parts"][0]["text"]
            
            raise Exception("Invalid response format")
            
        except requests.exceptions.RequestException as e:
            self.logger.error(f"TR: HTTP isteği başarısız: {e} | EN: HTTP request failed: {e} | RU: HTTP запрос не удался: {e}")
            raise
        except Exception as e:
            self.logger.error(f"TR: API çağrısı başarısız: {e} | EN: API call failed: {e} | RU: Вызов API не удался: {e}")
            raise
    
    def is_available(self) -> bool:
        return self.enabled
