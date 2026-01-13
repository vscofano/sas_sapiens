from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic
from django.views import View
from .models import Product,Category
from .forms import ProductAddToCartForm
from utils import cart
from django.shortcuts import redirect
from django.contrib.auth.mixins import LoginRequiredMixin

#TODO: Carrinho
            # Aplicar cupons e descontos(cumpom vem da roleta),
            # Estimativa de frete


class ProductListView(generic.ListView):
    model = Product
    template_name = 'home_store.html'
    context_object_name = 'product_list'

class CatagoryListView(generic.ListView):
    model = Category
    template_name = 'home_store.html'
    context_object_name = 'category_catalog'

class ProductDetailView(generic.DetailView):
    model = Product
    template_name = 'product_detail.html'
    context_object_name = 'detail_product'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = self.get_object()
        context['categories'] = product.categories.all()
        self.request.session.set_test_cookie()
        return context
    

class CatagorydetailView(generic.DetailView):
    model = Category
    template_name = 'category_detail.html'
    context_object_name = 'detail_category' 

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category = self.get_object()
        context['products'] = Product.objects.filter(categories=category.id)
        return context 
    
class AddToCartView(View):
    def post(self, request, *args, **kwargs):
        print("✅ POST Recebido:", request.POST)
        form = ProductAddToCartForm(request=request, data=request.POST)
        if form.is_valid():
            print("✅ Formulário válido, chamando add_to_cart()")
            cart.add_to_cart(request)
            if request.session.test_cookie_worked():
                request.session.delete_test_cookie()
        else:
            print("❌ Formulário inválido", form.errors)
        return redirect('cart') 
'''                         '''
class CartView(generic.TemplateView):
    template_name = 'cart.html'

    def post(self,request,*args,**kwargs):
        request.session.set_expiry(30 * 24 * 60 * 60)  # 30 dias
        action = request.POST.get('submit')
        if action == 'Atualizar':
            cart.update_cart(request)
        elif action == 'Remover':
            cart.remove_from_cart(request)
        return redirect('cart')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cart_items'] = cart.get_cart_items(self.request)
        context['cart_item_count'] = cart.cart_distinct_item_count(self.request)
        context['cart_subtotal'] = cart.cart_subtotal(self.request)
        return context 
    
    
class CheckOutView(LoginRequiredMixin,generic.TemplateView):
    template_name = 'check-out.html'
    
#TODO : analisar e reescrever o codigo
#TODO : reestrutura os cookies de carrinho com o usuario