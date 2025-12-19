from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('analyze/', views.analyze_view, name='analyze')
    # path('result/<str:result_id>/', views.analyze_result, name='analyze_result'),
]