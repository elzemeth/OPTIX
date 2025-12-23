import socket
import logging
import os
import cv2 as cv
import numpy as np
import threading
from typing import Optional, Dict

from ..core.ocr import OCREngine
from ..utils.image_manager import ImageManager
from ..network.handler import NetworkHandler

class OptixServer:
    
    def __init__(self, config, config_override: Optional[Dict] = None):
        self.config = config
        if config_override:
            for section, values in config_override.items():
                if hasattr(self.config, section):
                    section_config = getattr(self.config, section)
                    for key, value in values.items():
                        setattr(section_config, key, value)
        
        self.logger = logging.getLogger(__name__ + ".OptixServer")
        
        self.ocr_processor = OCREngine(self.config.ocr)
        self.image_manager = ImageManager(self.config.image)
        self.network_handler = NetworkHandler(self.config)
        
        self.server_socket = None
        
        if not self.config.validate():
            raise ValueError("Invalid configuration")
    
    def initialize(self) -> bool:
        self.logger.info("TR: OPTIX sunucu bileşenleri başlatılıyor | EN: Initializing OPTIX server components | RU: Инициализация компонентов сервера OPTIX")
        
        if not self.ocr_processor.initialize():
            self.logger.error("TR: OCR işlemcisi başlatılamadı | EN: Failed to initialize OCR processor | RU: Не удалось инициализировать процессор OCR")
            return False

        features = ["OCR"]
        
        self.logger.info(f"TR: Sunucu bileşenleri başarıyla başlatıldı, özellikler: {', '.join(features)} | EN: Server components initialized successfully with features: {', '.join(features)} | RU: Компоненты сервера успешно инициализированы, функции: {', '.join(features)}")
        return True
    
    def start(self):
        if not self.initialize():
            self.logger.error("TR: Sunucu bileşenleri başlatılamadı | EN: Failed to initialize server components | RU: Не удалось инициализировать компоненты сервера")
            return
            
        try:
            self.server_socket = socket.socket()
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((self.config.server.host, self.config.server.port))
            self.logger.info(f"TR: Sunucu dinleniyor: {self.config.server.host}:{self.config.server.port} | EN: Server listening on {self.config.server.host}:{self.config.server.port} | RU: Сервер прослушивает {self.config.server.host}:{self.config.server.port}")
            
            self.server_socket.listen(self.config.server.max_connections)
            
            while True:
                try:
                    print("TR: Bağlantı bekleniyor... | EN: Waiting for connection... | RU: Ожидание подключения...")
                    conn, address = self.server_socket.accept()
                    self.logger.info(f"TR: Bağlantı geldi: {address} | EN: Connection from: {address} | RU: Подключение от: {address}")
                    print(f"TR: Yeni bağlantı kabul edildi: {address} | EN: New connection accepted: {address} | RU: Новое подключение принято: {address}")
                    # TR: Bağlantıyı ayrı thread'de işle | EN: Process connection in separate thread | RU: Обработать подключение в отдельном потоке
                    client_thread = threading.Thread(target=self._process_connection, args=(conn,), daemon=True)
                    client_thread.start()
                except KeyboardInterrupt:
                    self.logger.info("TR: Kapatma sinyali alındı | EN: Received shutdown signal | RU: Получен сигнал завершения")
                    break
                except Exception as e:
                    self.logger.error(f"TR: Bağlantı kabul edilirken hata: {e} | EN: Error accepting connection: {e} | RU: Ошибка при принятии подключения: {e}")
                    continue
            
        except Exception as e:
            self.logger.error(f"TR: Sunucu hatası: {e} | EN: Server error: {e} | RU: Ошибка сервера: {e}")
        finally:
            self._cleanup()
    
    def _process_connection(self, conn: socket.socket):
        try:
            # TR: Bağlantı bilgilerini al | EN: Get connection info | RU: Получить информацию о подключении
            client_address = conn.getpeername()
            print(f"TR: Bağlantı işleniyor: {client_address} | EN: Processing connection: {client_address} | RU: Обработка подключения: {client_address}")
            
            while True:
                image_data = self.network_handler.receive_image_data(conn)
                if not image_data:
                    print(f"TR: Bağlantı sonlandırıldı veya veri alınamadı: {client_address} | EN: Connection terminated or no data received: {client_address} | RU: Подключение завершено или данные не получены: {client_address}")
                    break
                
                if len(image_data) > self.config.image.max_image_size:
                    self.logger.warning(f"TR: Görüntü çok büyük: {len(image_data)} bayt | EN: Image too large: {len(image_data)} bytes | RU: Изображение слишком большое: {len(image_data)} байт")
                    continue
                
                img_array = np.frombuffer(image_data, np.uint8)
                img = cv.imdecode(img_array, cv.IMREAD_COLOR)
                
                if img is not None:
                    filename, filepath = self.image_manager.save_image(img, len(image_data))
                    print(f"TR: Alındı: {filename} ({len(image_data)} bayt) | EN: Received: {filename} ({len(image_data)} bytes) | RU: Получено: {filename} ({len(image_data)} байт)")
                    
                    print(f"TR: OCR işleniyor: {filename} | EN: Processing OCR for {filename} | RU: Обработка OCR для {filename}")
                    ocr_result = self.ocr_processor.process_image(img, filename)
                    
                    comparison = self.ocr_processor.compare_with_last_result(ocr_result)
                    
                    if comparison["is_similar"]:
                        print(f"TR: Metin önceki görüntüyle AYNI (benzerlik: {comparison['similarity_score']:.3f}) | EN: Text SAME as previous image (similarity: {comparison['similarity_score']:.3f}) | RU: Текст ОДИНАКОВЫЙ с предыдущим изображением (сходство: {comparison['similarity_score']:.3f})")
                        if not comparison["has_new_text"] and not comparison["has_removed_text"]:
                            print("TR: Metin değişikliği tespit edilmedi | EN: No text changes detected | RU: Изменения текста не обнаружены")
                        else:
                            if comparison["text_changes"]:
                                print(f"TR: Küçük değişiklikler: {', '.join(comparison['text_changes'][:3])} | EN: Minor changes: {', '.join(comparison['text_changes'][:3])} | RU: Незначительные изменения: {', '.join(comparison['text_changes'][:3])}")
                    else:
                        print(f"TR: Metin önceki görüntüden FARKLI (benzerlik: {comparison['similarity_score']:.3f}) | EN: Text DIFFERENT from previous image (similarity: {comparison['similarity_score']:.3f}) | RU: Текст ОТЛИЧАЕТСЯ от предыдущего изображения (сходство: {comparison['similarity_score']:.3f})")
                        if comparison["text_changes"] and len(comparison["text_changes"]) > 0:
                            print(f"TR: Değişiklikler: {', '.join(comparison['text_changes'][:3])} | EN: Changes: {', '.join(comparison['text_changes'][:3])} | RU: Изменения: {', '.join(comparison['text_changes'][:3])}")
                            if len(comparison["text_changes"]) > 3:
                                print(f"TR:    ve {len(comparison['text_changes']) - 3} değişiklik daha | EN:     and {len(comparison['text_changes']) - 3} more changes | RU:     и еще {len(comparison['text_changes']) - 3} изменений")
                    
                    self.ocr_processor.update_last_result(ocr_result)
                    
                    self.ocr_processor._log_result(ocr_result)
                    print(f"TR: OCR tamamlandı: {len(ocr_result.texts)} metin bulundu | EN: OCR completed: {len(ocr_result.texts)} texts found | RU: OCR завершено: найдено {len(ocr_result.texts)} текстов")
                    
                    if ocr_result.texts:
                        print(f"TR: Metinler: {ocr_result.texts} | EN: Texts: {ocr_result.texts} | RU: Тексты: {ocr_result.texts}")
                        print(f"TR: Güven değerleri: {[f'{conf:.3f}' for conf in ocr_result.confidences]} | EN: Confidences: {[f'{conf:.3f}' for conf in ocr_result.confidences]} | RU: Уровни уверенности: {[f'{conf:.3f}' for conf in ocr_result.confidences]}")
                    
                    if hasattr(self.config, 'database') and self.config.database.enabled:
                        if ocr_result.texts and len(ocr_result.texts) > 0:
                            try:
                                from ..database.database import Database
                                from ..utils.text_processor import TurkishTextProcessor
                                
                                db = Database()
                                if db.is_available():
                                    ocr_dict = {
                                        "file": ocr_result.filename,
                                        "ts": ocr_result.timestamp,
                                        "texts": ocr_result.texts,
                                        "confs": ocr_result.confidences,
                                        "boxes": ocr_result.boxes
                                    }
                                    
                                    # TR: Metin işleme etkinse | EN: Text processing if enabled | RU: Обработка текста, если включена
                                    if hasattr(self.config, 'text_processing') and self.config.text_processing.enabled:
                                        print(f"TR: Gemini API ile metin işleniyor: {filename} | EN: Processing texts with Gemini API for {filename} | RU: Обработка текстов с помощью Gemini API для {filename}")
                                        text_processor = TurkishTextProcessor(self.config.text_processing.gemini_api_key)
                                        
                                        if text_processor.is_available():
                                            processed_texts = text_processor.process_texts(ocr_result.texts)
                                            ocr_dict["processed_texts"] = processed_texts
                                            print(f"TR: Metin işleme tamamlandı: {filename} | EN: Text processing completed for {filename} | RU: Обработка текста завершена для {filename}")
                                        else:
                                            print(f"TR: Metin işlemcisi kullanılamıyor: {filename} | EN: Text processor not available for {filename} | RU: Обработчик текста недоступен для {filename}")
                                            ocr_dict["processed_texts"] = []
                                    else:
                                        print(f"TR: Metin işleme devre dışı: {filename} | EN: Text processing disabled for {filename} | RU: Обработка текста отключена для {filename}")
                                        ocr_dict["processed_texts"] = []
                                    
                                    db.insert_result(ocr_dict)
                                    print(f"TR: Supabase'e kaydedildi: {filename} ({len(ocr_result.texts)} metin) | EN: Saved to Supabase: {filename} ({len(ocr_result.texts)} texts) | RU: Сохранено в Supabase: {filename} ({len(ocr_result.texts)} текстов)")
                                    self.logger.info(f"TR: OCR sonucu veritabanına kaydedildi: {filename} | EN: Saved OCR result to database for {filename} | RU: Результат OCR сохранен в базу данных для {filename}")
                                else:
                                    print(f"TR: Veritabanı kullanılamıyor: {filename} | EN: Database not available for {filename} | RU: База данных недоступна для {filename}")
                            except Exception as e:
                                print(f"TR: Veritabanı hatası: {e} | EN: Database error: {e} | RU: Ошибка базы данных: {e}")
                                self.logger.warning(f"TR: Veritabanına kaydedilemedi: {e} | EN: Failed to save to database: {e} | RU: Не удалось сохранить в базу данных: {e}")
                        else:
                            print(f"TR: Supabase atlandı - {filename} içinde metin bulunamadı | EN: Skipped Supabase - no texts found in {filename} | RU: Supabase пропущен - тексты не найдены в {filename}")
                    else:
                        print(f"TR: Veritabanı devre dışı - Supabase yüklemesi atlandı | EN: Database disabled - skipping Supabase upload | RU: База данных отключена - загрузка в Supabase пропущена")
                    
                    if self.config.image.auto_cleanup:
                        self.image_manager.cleanup_image(filepath)
                        print(f"TR: Temizlendi: {filename} | EN: Cleaned up: {filename} | RU: Очищено: {filename}")
                    else:
                        print(f"TR: Görüntü saklandı: {filename} | EN: Kept image: {filename} | RU: Изображение сохранено: {filename}")
                    
                    print("-" * 50)
                    
                    if self.config.server.debug:
                        cv.imshow("OPTIX - Live Feed", img)
                        cv.waitKey(1)
                else:
                    self.logger.warning("TR: Görüntü çözümlenemedi | EN: Failed to decode image | RU: Не удалось декодировать изображение")
                    print("TR: Görüntü çözümlenemedi | EN: Failed to decode image | RU: Не удалось декодировать изображение")
                    
        except Exception as e:
            self.logger.error(f"TR: Bağlantı işlenirken hata: {e} | EN: Error processing connection: {e} | RU: Ошибка при обработке подключения: {e}")
            print(f"TR: Bağlantı hatası: {e} | EN: Connection error: {e} | RU: Ошибка подключения: {e}")
        finally:
            conn.close()
    
    def _cleanup(self):
        self.logger.info("TR: Sunucu kaynakları temizleniyor | EN: Cleaning up server resources | RU: Очистка ресурсов сервера")
        if self.server_socket:
            self.server_socket.close()
        cv.destroyAllWindows()
        self.logger.info(f"TR: Sunucu durduruldu. İşlenen görüntü sayısı: {self.image_manager.image_count} | EN: Server stopped. Processed {self.image_manager.image_count} images | RU: Сервер остановлен. Обработано изображений: {self.image_manager.image_count}")
