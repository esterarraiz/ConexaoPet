from django.urls import path
from .views import DivulgarView, PetDetailView
from . import views

urlpatterns = [
    path('divulgar/', DivulgarView.as_view(), name='divulgar_pet'),
    path('<int:pk>/', PetDetailView.as_view(), name='pet_detail'),
    path('editar/<int:pet_id>/', views.editar_divulgacao, name='editar_divulgacao'),
    path('excluir/<int:pet_id>/', views.excluir_divulgacao, name='excluir_divulgacao'),
    path('minhas-divulgacoes/', views.minhas_divulgacoes, name='minhas_divulgacoes')
]
