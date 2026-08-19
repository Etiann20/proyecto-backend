from django.urls import path
from . import views
urlpatterns = [
 path('', views.lista),
 path('<int:id>/', views.detalle),
 path('categoria/<str:nombre>/', views.categoria),
 path('oferta/<int:porcentaje>/', views.oferta)
]
