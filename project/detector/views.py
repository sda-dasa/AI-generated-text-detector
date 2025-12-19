# detector/views.py
from django.shortcuts import render
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import csrf_exempt
from django.views import View
import json
import logging
from .models.analysis_model import TextAnalyzer
from .exceptions import TextValidationError, ModelConnectionError

logger = logging.getLogger(__name__)


def format_result(result):
    """Форматирование результата анализа для шаблона"""
    ai_status = "сгенерирован AI" if result.is_ai else "написан человеком"
    confidence_percent = round(result.confidence * 100, 2)

    if result.is_ai:
        status_color = "danger"
        status_icon = "🤖"
    else:
        status_color = "success"
        status_icon = "👤"

    if result.confidence > 0.95:
        confidence_level = "очень высокая"
    elif result.confidence > 0.8:
        confidence_level = "высокая"
    elif result.confidence > 0.5:
        confidence_level = "средняя"
    else:
        confidence_level = "низкая"

    return {
        'ai_status': ai_status,
        'confidence_percent': confidence_percent,
        'confidence_decimal': result.confidence,
        'status_color': status_color,
        'status_icon': status_icon,
        'confidence_level': confidence_level,
        'is_ai': result.is_ai
    }


def analyze_text_logic(text):
    """Бизнес-логика анализа текста (вынесена из View)"""
    try:
        model = TextAnalyzer()
        result = model.analyze(text)

        logger.info(f"Анализ выполнен успешно")
        return {
            'success': True,
            'result': format_result(result),
            'raw_result': {
                'is_ai': result.is_ai,
                'confidence': result.confidence
            }
        }

    except TextValidationError as e:
        logger.warning(f"Ошибка валидации: {e}")
        return {
            'success': False,
            'error': str(e),
            'error_type': 'validation'
        }
    except ModelConnectionError as e:
        logger.error(f"Ошибка подключения к модели: {e}")
        return {
            'success': False,
            'error': 'Сервис анализа временно недоступен. Попробуйте позже.',
            'error_type': 'connection'
        }
    except Exception as e:
        logger.error(f"Неизвестная ошибка: {e}")
        return {
            'success': False,
            'error': 'Произошла внутренняя ошибка сервера',
            'error_type': 'server'
        }


# ======================
# Django View Functions
# ======================

@require_GET
def index_view(request):
    """Главная страница - чистая Django View"""
    return render(request, 'main_window.html', {
        'title': 'Анализатор текста AI/Человек',
        'initial_text': '',
        'min_length': 300,
        'max_length': 5000
    })


@require_POST
@csrf_exempt
def analyze_view(request):
    """Обработка анализа текста - чистая Django View"""
    try:
        # Получаем текст из запроса
        if request.content_type == 'application/json':
            data = json.loads(request.body)
            text = data.get('text', '')
        else:
            text = request.POST.get('text', '')

        if not text:
            return HttpResponseBadRequest("Текст не предоставлен")

        # Вызываем бизнес-логику
        result = analyze_text_logic(text)

        # Для AJAX запросов возвращаем JSON
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse(result)

        # Для обычных запросов рендерим полную страницу
        context = {
            'title': 'Результат анализа',
            'analysis_result': result.get('result', {}),
            'raw_result': result.get('raw_result', {}),
            'input_text': text,
            'has_error': not result.get('success', False),
            'error_message': result.get('error', ''),
            'error_type': result.get('error_type', '')
        }

        return render(request, 'main_window.html', context)

    except json.JSONDecodeError:
        return HttpResponseBadRequest("Неверный формат JSON")
    except Exception as e:
        logger.error(f"Ошибка в analyze_view: {e}")
        return JsonResponse({
            'success': False,
            'error': 'Внутренняя ошибка сервера'
        }, status=500)


# ======================
# Class-Based Views вариант
# ======================

# class IndexView(View):
#     """Class-Based View для главной страницы"""
#     template_name = 'main_window.html'
#
#     def get(self, request):
#         return render(request, self.template_name, {
#             'title': 'Анализатор текста AI/Человек',
#             'initial_text': '',
#             'min_length': 300,
#             'max_length': 5000
#         })


# class AnalyzeView(View):
#     """Class-Based View для анализа текста"""
#
#     def post(self, request):
#         try:
#             # Получаем текст
#             if request.content_type == 'application/json':
#                 data = json.loads(request.body)
#                 text = data.get('text', '')
#             else:
#                 text = request.POST.get('text', '')
#
#             if not text:
#                 return HttpResponseBadRequest("Текст не предоставлен")
#
#             # Бизнес-логика
#             result = analyze_text_logic(text)
#
#             # Определяем формат ответа
#             if self._is_ajax_request(request):
#                 return JsonResponse(result)
#
#             # Рендерим для обычного запроса
#             context = {
#                 'title': 'Результат анализа',
#                 'analysis_result': result.get('result', {}),
#                 'input_text': text,
#                 'has_error': not result.get('success', False),
#                 'error_message': result.get('error', '')
#             }
#
#             return render(request, 'main_window.html', context)
#
#         except json.JSONDecodeError:
#             return HttpResponseBadRequest("Неверный формат JSON")
#         except Exception as e:
#             logger.error(f"Ошибка в AnalyzeView: {e}")
#             return JsonResponse({
#                 'success': False,
#                 'error': 'Внутренняя ошибка сервера'
#             }, status=500)
#
#     def _is_ajax_request(self, request):
#         """Проверка AJAX запроса"""
#         return request.headers.get('X-Requested-With') == 'XMLHttpRequest'