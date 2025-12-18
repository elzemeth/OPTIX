import logging
import numpy as np
import json
import time
from typing import List, Tuple, Optional, Dict
from dataclasses import dataclass
from difflib import SequenceMatcher
import cv2 as cv

@dataclass
class OCRResult:
    texts: List[str]
    confidences: List[float]
    boxes: List[List]
    timestamp: float
    filename: str
    
    def get_combined_text(self, separator: str = " ") -> str:
        return separator.join(self.texts)
    
    def get_normalized_text(self) -> str:
        combined = self.get_combined_text()
        return " ".join(combined.lower().split())

class OCREngine:
    def __init__(self, config):
        self.config = config
        self.ocr_engine = None
        self.ocr_mode = "mock"
        self.logger = logging.getLogger(__name__ + ".OCREngine")
        self.last_ocr_result: Optional[OCRResult] = None
        self.similarity_threshold = config.text_similarity_threshold
        
    def initialize(self) -> bool:
        try:
            self.logger.info("TR: OCR motoru başlatılmaya çalışılıyor | EN: Attempting OCR engine initialization | RU: Попытка инициализации движка OCR")
            
            try:
                import paddleocr
                from paddleocr import PaddleOCR
                
                self.logger.info("TR: PaddleOCR zaman aşımı ile başlatılıyor | EN: Initializing PaddleOCR with timeout | RU: Инициализация PaddleOCR с таймаутом")
                
                import threading
                ocr_result = [None]
                error_result = [None]
                
                def init_paddleocr():
                    try:
                        ocr_result[0] = PaddleOCR(use_angle_cls=False, lang='en')
                    except Exception as e:
                        error_result[0] = str(e)
                
                init_thread = threading.Thread(target=init_paddleocr, daemon=True)
                init_thread.start()
                
                timeout = 15
                start_time = time.time()
                
                while init_thread.is_alive() and (time.time() - start_time) < timeout:
                    time.sleep(0.5)
                    print(".", end="", flush=True)
                
                if init_thread.is_alive():
                    print("\nTR: PaddleOCR başlatma zaman aşımına uğradı, mock OCR kullanılıyor | EN: PaddleOCR initialization timed out, using mock OCR | RU: Инициализация PaddleOCR превысила время ожидания, используется mock OCR")
                    self.ocr_engine = "mock"
                    self.ocr_mode = "mock"
                    return True
                
                if error_result[0]:
                    print(f"\nTR: PaddleOCR başarısız: {error_result[0][:50]} | EN: PaddleOCR failed: {error_result[0][:50]} | RU: PaddleOCR не удалось: {error_result[0][:50]}")
                    try:
                        print("TR: Temel PaddleOCR başlatması deneniyor | EN: Trying basic PaddleOCR initialization | RU: Попытка базовой инициализации PaddleOCR")
                        self.ocr_engine = PaddleOCR()
                        self.ocr_mode = "paddleocr"
                        print("TR: Temel PaddleOCR başarıyla başlatıldı | EN: Basic PaddleOCR initialized successfully | RU: Базовая PaddleOCR успешно инициализирована")
                        self.logger.info("TR: Temel PaddleOCR başarıyla başlatıldı | EN: Basic PaddleOCR initialized successfully | RU: Базовая PaddleOCR успешно инициализирована")
                        return True
                    except Exception as basic_error:
                        print(f"TR: Temel PaddleOCR da başarısız: {str(basic_error)[:50]}, mock OCR kullanılıyor | EN: Basic PaddleOCR also failed: {str(basic_error)[:50]}, using mock OCR | RU: Базовая PaddleOCR также не удалась: {str(basic_error)[:50]}, используется mock OCR")
                        self.ocr_engine = "mock"
                        self.ocr_mode = "mock"
                        return True
                
                if ocr_result[0]:
                    self.ocr_engine = ocr_result[0]
                    self.ocr_mode = "paddleocr"
                    print("\nTR: PaddleOCR başarıyla başlatıldı | EN: PaddleOCR initialized successfully | RU: PaddleOCR успешно инициализирован")
                    self.logger.info("TR: PaddleOCR başarıyla başlatıldı | EN: PaddleOCR initialized successfully | RU: PaddleOCR успешно инициализирован")
                    return True
                else:
                    print("\nTR: PaddleOCR None döndü, mock OCR kullanılıyor | EN: PaddleOCR returned None, using mock OCR | RU: PaddleOCR вернул None, используется mock OCR")
                    self.ocr_engine = "mock"
                    self.ocr_mode = "mock"
                    return True
                
            except Exception as paddle_error:
                self.logger.warning(f"TR: PaddleOCR başlatma başarısız: {paddle_error} | EN: PaddleOCR initialization failed: {paddle_error} | RU: Инициализация PaddleOCR не удалась: {paddle_error}")
                self.logger.info("TR: Mock OCR motoruna geri dönülüyor | EN: Falling back to mock OCR engine | RU: Возврат к mock движку OCR")
                self.ocr_engine = "mock"
                self.ocr_mode = "mock"
                return True
            
        except ImportError as import_error:
            self.logger.error(f"TR: PaddleOCR içe aktarılamadı: {import_error} | EN: Failed to import PaddleOCR: {import_error} | RU: Не удалось импортировать PaddleOCR: {import_error}")
            return False
        except Exception as e:
            self.logger.error(f"TR: OCR motoru başlatılamadı: {e} | EN: Failed to initialize OCR engine: {e} | RU: Не удалось инициализировать движок OCR: {e}")
            return False
    
    def process_image(self, img: np.ndarray, filename: str) -> OCRResult:
        self.logger.info(f"TR: İşleniyor: {filename} | EN: Processing {filename} | RU: Обработка {filename}")
        
        if self.ocr_mode == "mock":
            return OCRResult(
                texts=["Mock OCR Result", "Testing Text"],
                confidences=[0.95, 0.88],
                boxes=[[10, 10, 100, 30], [10, 40, 120, 60]],
                timestamp=time.time(),
                filename=filename
            )
        
        try:
            if self.ocr_mode == "paddleocr":
                original_shape = img.shape
                height, width = img.shape[:2]
                
                strategy = getattr(self.config, 'ocr_processing_strategy', 'minimal')
                
                if strategy == "original":
                    self.logger.info(f"TR: Orijinal boyutta işleniyor: {width}x{height} | EN: Processing original size: {width}x{height} | RU: Обработка в оригинальном размере: {width}x{height}")
                    result = self.ocr_engine.ocr(img)
                    scale_x = scale_y = 1.0
                    
                elif strategy == "enhanced":
                    max_side_limit = 4000
                    if max(height, width) > max_side_limit:
                        self.logger.info(f"TR: Gelişmiş işleme: yeniden boyutlandırılıyor {width}x{height} | EN: Enhanced processing: resizing {width}x{height} | RU: Расширенная обработка: изменение размера {width}x{height}")
                        if width > height:
                            new_width = max_side_limit
                            new_height = int(height * max_side_limit / width)
                        else:
                            new_height = max_side_limit
                            new_width = int(width * max_side_limit / height)
                        
                        img_resized = self._high_quality_resize(img, (new_width, new_height))
                        result = self.ocr_engine.ocr(img_resized)
                        scale_x = original_shape[1] / img_resized.shape[1]
                        scale_y = original_shape[0] / img_resized.shape[0]
                    else:
                        result = self.ocr_engine.ocr(img)
                        scale_x = scale_y = 1.0
                        
                else:
                    max_side_limit = 6000
                    if max(height, width) > max_side_limit:
                        self.logger.info(f"TR: Minimal işleme: yeniden boyutlandırılıyor {width}x{height} | EN: Minimal processing: resizing {width}x{height} | RU: Минимальная обработка: изменение размера {width}x{height}")
                        if width > height:
                            new_width = max_side_limit
                            new_height = int(height * max_side_limit / width)
                        else:
                            new_height = max_side_limit
                            new_width = int(width * max_side_limit / height)
                        
                        img_resized = cv.resize(img, (new_width, new_height), 
                                              interpolation=cv.INTER_AREA)
                        result = self.ocr_engine.ocr(img_resized)
                        scale_x = original_shape[1] / img_resized.shape[1]
                        scale_y = original_shape[0] / img_resized.shape[0]
                    else:
                        result = self.ocr_engine.ocr(img)
                        scale_x = scale_y = 1.0
                
                print(f"TR: Ham PaddleOCR sonucu: {result} | EN: Raw PaddleOCR result: {result} | RU: Сырой результат PaddleOCR: {result}")
                
                texts, confidences, boxes = self._parse_paddleocr_result(result)
                print(f"TR: Ayrıştırıldı: {len(texts)} metin, {len(confidences)} güven, {len(boxes)} kutu | EN: Parsed: {len(texts)} texts, {len(confidences)} confs, {len(boxes)} boxes | RU: Разобрано: {len(texts)} текстов, {len(confidences)} уверенностей, {len(boxes)} боксов")
                
                if scale_x != 1.0 or scale_y != 1.0:
                    scaled_boxes = []
                    for box in boxes:
                        scaled_box = []
                        for point in box:
                            scaled_point = [point[0] * scale_x, point[1] * scale_y]
                            scaled_box.append(scaled_point)
                        scaled_boxes.append(scaled_box)
                    boxes = scaled_boxes
                
                threshold = max(0.5, self.config.confidence_threshold)
                
                filtered_data = []
                for text, conf, box in zip(texts, confidences, boxes):
                    print(f"TR: Metin: '{text}' Güven: {conf:.3f} Eşik: {threshold} | EN: Text: '{text}' Conf: {conf:.3f} Threshold: {threshold} | RU: Текст: '{text}' Уверенность: {conf:.3f} Порог: {threshold}")
                    if conf >= threshold:
                        filtered_data.append((text, conf, box))
                
                if filtered_data:
                    texts, confidences, boxes = zip(*filtered_data)
                    texts, confidences, boxes = list(texts), list(confidences), list(boxes)
                else:
                    texts, confidences, boxes = [], [], []
                
                print(f"TR: Filtreleme sonrası nihai sonuç: {len(texts)} metin | EN: Final result: {len(texts)} texts after filtering | RU: Финальный результат после фильтрации: {len(texts)} текстов")
                self.logger.info(f"TR: {filename} içinde {len(texts)} metin öğesi bulundu | EN: Found {len(texts)} text elements in {filename} | RU: Найдено {len(texts)} текстовых элементов в {filename}")
                for i, (text, conf) in enumerate(zip(texts, confidences)):
                    self.logger.info(f"TR:   {i+1}: '{text}' (güven: {conf:.3f}) | EN:   {i+1}: '{text}' (confidence: {conf:.3f}) | RU:   {i+1}: '{text}' (уверенность: {conf:.3f})")
                
                return OCRResult(
                    texts=texts,
                    confidences=confidences,
                    boxes=boxes,
                    timestamp=time.time(),
                    filename=filename
                )
            
            return OCRResult([], [], [], time.time(), filename)
            
        except Exception as e:
            self.logger.error(f"TR: {filename} işlenirken hata: {e} | EN: Error processing {filename}: {e} | RU: Ошибка при обработке {filename}: {e}")
            return OCRResult([], [], [], time.time(), filename)
    
    def _parse_paddleocr_result(self, result) -> Tuple[List[str], List[float], List[List]]:
        texts, confidences, boxes = [], [], []
        
        print(f"TR: Sonuç ayrıştırılıyor: {type(result)} | EN: Parsing result: {type(result)} | RU: Разбор результата: {type(result)}")
        
        if not result:
            print("TR: Sonuç boş veya None | EN: Result is empty or None | RU: Результат пуст или None")
            return texts, confidences, boxes
        
        if isinstance(result, list) and len(result) > 0 and isinstance(result[0], dict):
            print("TR: Yeni sözlük formatı tespit edildi | EN: New dictionary format detected | RU: Обнаружен новый формат словаря")
            ocr_data = result[0]
            
            if 'rec_texts' in ocr_data and 'rec_scores' in ocr_data and 'rec_polys' in ocr_data:
                rec_texts = ocr_data['rec_texts']
                rec_scores = ocr_data['rec_scores']
                rec_polys = ocr_data['rec_polys']
                
                print(f"TR: Yeni formatta {len(rec_texts)} metin bulundu | EN: Found {len(rec_texts)} texts in new format | RU: Найдено {len(rec_texts)} текстов в новом формате")
                
                for i, (text, score, poly) in enumerate(zip(rec_texts, rec_scores, rec_polys)):
                    print(f"TR: Metin {i}: '{text}' Skor: {score} | EN: Text {i}: '{text}' Score: {score} | RU: Текст {i}: '{text}' Оценка: {score}")
                    
                    if text and text.strip():
                        texts.append(text.strip())
                        confidences.append(float(score))
                        boxes.append(poly.tolist() if hasattr(poly, 'tolist') else poly)
                
                print(f"TR: Nihai çıkarılan: {len(texts)} geçerli metin | EN: Final extracted: {len(texts)} valid texts | RU: Финально извлечено: {len(texts)} действительных текстов")
                return texts, confidences, boxes
            else:
                print("TR: Sözlük formatı beklenen anahtarları eksik | EN: Dictionary format missing expected keys | RU: Формат словаря не содержит ожидаемых ключей")
                return texts, confidences, boxes
        
        print("TR: Eski format ayrıştırması deneniyor | EN: Trying old format parsing | RU: Попытка разбора старого формата")
        if not result[0]:
            print("TR: Result[0] boş veya None | EN: Result[0] is empty or None | RU: Result[0] пуст или None")
            return texts, confidences, boxes
        
        for i, line in enumerate(result[0]):
            if len(line) >= 2:
                box = line[0]
                text_data = line[1]
                
                if len(text_data) >= 2:
                    text = text_data[0]
                    confidence = float(text_data[1])
                    
                    texts.append(text)
                    confidences.append(confidence)
                    boxes.append(box)
        
        print(f"TR: Eski format sonucu: {len(texts)} metin | EN: Old format result: {len(texts)} texts | RU: Результат старого формата: {len(texts)} текстов")
        return texts, confidences, boxes
    
    def _log_result(self, result: OCRResult):
        try:
            if not result.texts or len(result.texts) == 0:
                print(f"TR: Günlük atlandı - {result.filename} içinde metin bulunamadı | EN: Skipped logging - no texts found in {result.filename} | RU: Логирование пропущено - тексты не найдены в {result.filename}")
                return
            
            record = {
                "file": result.filename,
                "ts": result.timestamp,
                "texts": result.texts,
                "confs": result.confidences,
                "boxes": result.boxes,
            }
            
            with open(self.config.results_file, "a", encoding="utf-8") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
            
            print(f"TR: OCR sonucu günlüğe kaydedildi: {self.config.results_file} ({len(result.texts)} metin) | EN: Logged OCR result to {self.config.results_file} ({len(result.texts)} texts) | RU: Результат OCR записан в журнал: {self.config.results_file} ({len(result.texts)} текстов)")
            self.logger.info(f"TR: OCR sonucu günlüğe kaydedildi: {self.config.results_file} | EN: Logged OCR result to {self.config.results_file} | RU: Результат OCR записан в журнал: {self.config.results_file}")
        except Exception as e:
            print(f"TR: OCR sonucu günlüğe kaydedilemedi: {e} | EN: Failed to log OCR result: {e} | RU: Не удалось записать результат OCR в журнал: {e}")
            self.logger.error(f"TR: Sonuç günlüğe kaydedilirken hata: {e} | EN: Error logging result: {e} | RU: Ошибка при записи результата в журнал: {e}")
    
    def compare_with_last_result(self, current_result: OCRResult) -> Dict[str, any]:
        if self.last_ocr_result is None:
            self.logger.info("TR: Karşılaştırılacak önceki sonuç yok | EN: No previous result to compare with | RU: Нет предыдущего результата для сравнения")
            return {
                "is_similar": False,
                "similarity_score": 0.0,
                "text_changes": ["TR: İlk görüntü işlendi | EN: First image processed | RU: Первое изображение обработано"],
                "has_new_text": True,
                "has_removed_text": False
            }
        
        current_text = current_result.get_normalized_text()
        last_text = self.last_ocr_result.get_normalized_text()
        
        similarity_score = self._calculate_text_similarity(current_text, last_text)
        is_similar = similarity_score >= self.similarity_threshold
        
        text_changes = self._find_text_differences(
            self.last_ocr_result.texts, 
            current_result.texts
        )
        
        current_texts_set = set(text.lower().strip() for text in current_result.texts if text.strip())
        last_texts_set = set(text.lower().strip() for text in self.last_ocr_result.texts if text.strip())
        
        has_new_text = bool(current_texts_set - last_texts_set)
        has_removed_text = bool(last_texts_set - current_texts_set)
        
        comparison_result = {
            "is_similar": is_similar,
            "similarity_score": similarity_score,
            "text_changes": text_changes,
            "has_new_text": has_new_text,
            "has_removed_text": has_removed_text,
            "previous_text": last_text,
            "current_text": current_text
        }
        
        self.logger.info(f"TR: Metin karşılaştırması: benzerlik={similarity_score:.3f}, benzer={is_similar} | EN: Text comparison: similarity={similarity_score:.3f}, similar={is_similar} | RU: Сравнение текста: сходство={similarity_score:.3f}, похож={is_similar}")
        if text_changes:
            self.logger.info(f"TR: Değişiklikler tespit edildi: {text_changes} | EN: Changes detected: {text_changes} | RU: Обнаружены изменения: {text_changes}")
        
        return comparison_result
    
    def _calculate_text_similarity(self, text1: str, text2: str) -> float:
        if not text1 and not text2:
            return 1.0
        if not text1 or not text2:
            return 0.0
        
        matcher = SequenceMatcher(None, text1, text2)
        return matcher.ratio()
    
    def _find_text_differences(self, old_texts: List[str], new_texts: List[str]) -> List[str]:
        changes = []
        
        old_normalized = [text.lower().strip() for text in old_texts if text.strip()]
        new_normalized = [text.lower().strip() for text in new_texts if text.strip()]
        
        old_set = set(old_normalized)
        new_set = set(new_normalized)
        
        added = new_set - old_set
        for text in added:
            changes.append(f"Added: '{text}'")
        
        removed = old_set - new_set
        for text in removed:
            changes.append(f"Removed: '{text}'")
        
        return changes
    
    def update_last_result(self, result: OCRResult):
        self.last_ocr_result = result
        self.logger.debug(f"TR: Son sonuç güncellendi: {result.filename} dosyasından {len(result.texts)} metin | EN: Updated last result: {len(result.texts)} texts from {result.filename} | RU: Обновлен последний результат: {len(result.texts)} текстов из {result.filename}")
    