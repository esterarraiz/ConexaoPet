from django.views.generic import DetailView
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from pets.forms import FormularioPet
from django.urls import reverse_lazy
from django.views.generic import CreateView
from .models import Pet
from rest_framework.pagination import PageNumberPagination





@method_decorator(login_required(login_url='/login/'), name='dispatch')
class DivulgarView(CreateView):
    model = Pet
    form_class = FormularioPet
    template_name = 'conexaopet/divulgar_pet.html'
    success_url = reverse_lazy('home')  

    def form_valid(self, form):
        """Método chamado quando o formulário é válido"""
        pet = form.save(commit=False)
        pet.usuario = self.request.user  
        pet.save()
        messages.success(self.request, "Pet divulgado com sucesso!") 
        return super().form_valid(form)



@method_decorator(login_required(login_url='/login/'), name='dispatch')
class PetDetailView(DetailView):
    model = Pet
    template_name = 'conexaopet/pet_detail.html'
    context_object_name = 'petdetail'

@login_required
def minhas_divulgacoes(request):
    pets = Pet.objects.filter(usuario=request.user)  
    return render(request, 'conexaopet/meus_posts.html', {'pets': pets})

@login_required
def excluir_divulgacao(request, pet_id):  
    pet = get_object_or_404(Pet, id=pet_id, usuario=request.user) 
    
    if request.method == 'POST':
        pet.delete()  # Exclui o pet
        messages.success(request, "Pet excluído com sucesso!")  
        return redirect('minhas_divulgacoes')  

    return render(request, 'conexaopet/excluir.html', {'pet': pet})

@login_required
def editar_divulgacao(request, pet_id): 
    pet = get_object_or_404(Pet, id=pet_id, usuario=request.user)
    
    if request.method == 'POST':
        form = FormularioPet(request.POST, request.FILES, instance=pet)
        if form.is_valid():
            form.save()
            messages.success(request, "Divulgação atualizada com sucesso!")
            return redirect('minhas_divulgacoes')
        else:
            # --- ADICIONE ESTA LINHA PARA DEPURAR ---
            print("O formulário não é válido. Erros:", form.errors)
    else:
        form = FormularioPet(instance=pet)
    
    return render(request, 'conexaopet/editar.html', {'form': form})

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

