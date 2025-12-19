class TextValidationError(Exception):
    """Исключение при валидации текста"""
    pass


class ModelConnectionError(Exception):
    """Исключение при подключении к модели"""
    pass


class AnalysisError(Exception):
    """Общее исключение при анализе"""
    pass