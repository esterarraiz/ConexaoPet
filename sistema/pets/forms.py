from django import forms
from .models import Pet

class FormularioPet(forms.ModelForm):
    class Meta:
        model = Pet
        fields = ['titulo', 'especie', 'porte', 'caracteristicas', 'castrado', 'raca', 'idade', 'sexo', 'imagem', 'cep', 'cidade', 'estado', 'whatsapp']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.required = True
            self.fields['castrado'].required = False
            field.label = f"{field.label}*" if field.label else f"{field_name.capitalize()}*"
        self.fields['cep'].widget.attrs.update({'placeholder': 'Digite o CEP', 'id': 'id_cep'})
        self.fields['cidade'].widget.attrs.update({'id': 'id_cidade', 'readonly': 'readonly'})
        self.fields['estado'].widget.attrs.update({'id': 'id_estado', 'readonly': 'readonly'})
        self.fields['whatsapp'].widget.attrs.update({'placeholder': 'Digite o número com DDD'})