from django import forms
from appDjango.models import Categoria
from appDjango.models import Contato
from appDjango.models import Produto
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class CyberLootFormMixin:
    def _apply_bootstrap(self):
        for field in self.fields.values():
            current_class = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = f'{current_class} form-control cyber-input'.strip()


class FormUsuario(CyberLootFormMixin, UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email','password1','password2']
        labels = {
            'username' : 'Nome',
            'email' : 'E-mail',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._apply_bootstrap()

class FormEditarUsuario(CyberLootFormMixin, forms.ModelForm):
    class Meta:
        model = User
        fields = ['username','email']
        labels = {
            'username':'Nome',
            'email':'E-mail',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._apply_bootstrap()
        
class FormCategoria(CyberLootFormMixin, forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._apply_bootstrap()

class FormContato(CyberLootFormMixin, forms.ModelForm):
    class Meta:
        model = Contato
        fields = ['nome','email','assunto','mensagem']
        widgets = {
            'mensagem': forms.Textarea(attrs={'rows': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._apply_bootstrap()

class FormProduto(CyberLootFormMixin, forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['nome','descricao','imagem','quantidade','preco','destaque','categoria']
        widgets = {
            'descricao': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._apply_bootstrap()
        self.fields['destaque'].widget.attrs['class'] = 'form-check-input'
