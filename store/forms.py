from django import forms
from .models import Product

class ProductAdminForm(forms.ModelForm):
    model = Product
    
    def clean_price(self):
        if self.cleaned_data['price'] <= 0 :
            raise forms.ValidationError('O Preço precisa ser maior do que zero.')
        return self.cleaned_data['price']
    

class ProductAddToCartForm(forms.Form):
    quantity = forms.IntegerField(min_value=1, initial=1)
    product_slug = forms.CharField(widget=forms.HiddenInput())#campo oculto

    def __init__(self, request=None, *args, **kwargs):
        self.request = request
        super().__init__(*args, **kwargs)

    def clean(self):
        if self.request and not self.request.session.test_cookie_worked():
            raise forms.ValidationError("Cookies precisam estar habilitados.")
        return self.cleaned_data




    
'''
Poderiamos criar um metodo clean_image:
esse metodo iria conferir o campo de imagens antes de salvar os dados do campo imagem no banco de dados. Esse metodo pode ser usado para seguranca e tambem pode ser uma baita vulnerabilidade permitindo que eu injete codigos em sistemas django e validade entrada em formularios. Por exemplo posso usar o clean em um campo de string e validar a entrada de uma consulta sql que me ratgorna dados sensiveis do usuario. Testar esse ataque quando meu sistema estiver pronto. [Estudar ataques de sql injection]
    '''

