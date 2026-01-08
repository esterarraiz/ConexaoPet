from django.contrib import admin
from django.urls import path, include
from sistema.views import Home, Login, Logout, CadastroView, QuizView, ListaPetsView, SobreView, pet_ideal_view
from .views import LoginView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', Home.as_view(), name='home'),
    path('login/', Login.as_view(), name='login'), 
    path('logout/', Logout.as_view(), name='logout'),
    path('cadastro/', CadastroView.as_view(), name='cadastro'),
    path('pets/', include('pets.urls')),
    path('adotaia/', QuizView.as_view(), name='petideal'),
    path('sobre/', SobreView.as_view(), name='sobre'),
    path('adotar/', ListaPetsView.as_view(), name='lista_pets'),
    path("pet-ideal/", pet_ideal_view, name="pet_ideal"),
]

# Serve arquivos de mídia durante o desenvolvimento
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
