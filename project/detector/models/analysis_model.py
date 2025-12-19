from dataclasses import dataclass
from typing import Optional
import requests
import logging

logger = logging.getLogger(__name__)


@dataclass
class AnalysisResult:
    """Сущность для хранения результата анализа"""
    is_ai: bool
    confidence: float


class ModelClient:
    """Клиент для взаимодействия с BERT Model API"""

    def __init__(self, api_url: str = "http://localhost:5000/api/v1/predict"):
        self.api_url = api_url

    def predict(self, text: str) -> dict:
        """
        Отправляет текст на анализ через BERT API
        Возвращает словарь с результатом
        """
        try:
            response = requests.post(
                self.api_url,
                json={"text": text},
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Ошибка при запросе к BERT API: {e}")
            raise ConnectionError(f"Не удалось подключиться к модели BERT: {e}")


class TextAnalyzer:
    """Анализатор текста, выполняющий валидацию, предобработку и анализ"""

    def __init__(self):
        # Конфигурационные параметры
        self.model_client = ModelClient()
        self.min_input_length = 300
        self.max_input_length = 5000
        self.valid_language = "russian"  # Основной язык
        self.valid_encoding = "utf-8"

    def validate(self, text: str) -> tuple[bool, str]:
        """
        Валидация входного текста
        Возвращает (успешно, сообщение_об_ошибке)
        """
        # Проверка длины
        if len(text.strip()) < self.min_input_length:
            return False, f"Текст слишком короткий. Минимальная длина: {self.min_input_length} символов"

        if len(text) > self.max_input_length:
            return False, f"Текст слишком длинный. Максимальная длина: {self.max_input_length} символов"

        # Проверка на пустой текст
        if not text.strip():
            return False, "Текст не может быть пустым"

        # Проверка на русский язык (базовая проверка по кириллице)
        russian_chars = sum(1 for char in text if '\u0400' <= char <= '\u04FF')
        if russian_chars / max(len(text), 1) < 0.5:  # Минимум 50% русских символов
            return False, "Текст должен содержать как минимум 50% русского текста"

        # Проверка кодировки (базовая)
        try:
            text.encode(self.valid_encoding)
        except UnicodeEncodeError:
            return False, f"Некорректная кодировка. Используйте {self.valid_encoding}"

        return True, "Валидация пройдена"

    def preprocess(self, text: str) -> str:
        """
        Предобработка текста перед отправкой в модель
        """
        # Удаление лишних пробелов
        text = ' '.join(text.split())

        # Обрезка до максимальной длины (если модель требует)
        if len(text) > self.max_input_length:
            text = text[:self.max_input_length]

        return text

    def analyze(self, text: str) -> AnalysisResult:
        """
        Основной метод анализа текста
        """
        # Валидация
        is_valid, error_message = self.validate(text)
        if not is_valid:
            raise ValueError(f"Ошибка валидации: {error_message}")

        # Предобработка
        processed_text = self.preprocess(text)

        # Отправка в модель
        try:
            model_response = self.model_client.predict(processed_text)

            # Парсинг ответа от модели
            return AnalysisResult(
                is_ai=model_response.get("prediction", False),
                confidence=model_response.get("confidence", 0.0)
            )

        except Exception as e:
            logger.error(f"Ошибка при анализе текста: {e}")
            raise RuntimeError(f"Ошибка анализа: {e}")


# class AnalysisModel:
#     """Основная модель приложения, управляющая анализом текста"""
#
#     def __init__(self):
#         self.text: Optional[str] = None
#         self.result: Optional[AnalysisResult] = None
#         self.text_analyzer = TextAnalyzer()
#
#     def set_text(self, text: str) -> None:
#         """Установка текста для анализа"""
#         self.text = text
#         self.result = None  # Сбрасываем предыдущий результат
#
#     def analyze_text(self, text: str) -> AnalysisResult:
#         """
#         Анализ текста с использованием TextAnalyzer
#         """
#         # Устанавливаем текст
#         self.set_text(text)
#
#         # Выполняем анализ
#         self.result = self.text_analyzer.analyze(text)
#
#         return self.result
