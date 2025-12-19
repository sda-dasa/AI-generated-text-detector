from django.urls import path
from detector import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('analyze/', views.analyze_view, name='analyze')
]