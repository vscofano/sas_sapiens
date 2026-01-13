import random 
from store.models import CartItem, Product
from django.shortcuts import get_object_or_404

'''request acessa a secao do usuario'''

#Start carrinho

CART_SESSION_KEY = 'cart_id'

def _generate_cart_id():
    chars = 'abcdefghijklmnopqrstuvwxyz0123456789'
    return ''.join(random.choices(chars,k=50))

def _cart_id(request):
    print("Cart ID na sessão:", request.session.get('cart_id'))
    if not request.session.get(CART_SESSION_KEY):
        request.session[CART_SESSION_KEY] = _generate_cart_id()
    return request.session[CART_SESSION_KEY]

def get_cart_items(request):
    return CartItem.objects.filter(cart_id=_cart_id(request))

def cart_distinct_item_count(request):
    return get_cart_items(request).count()

def get_single_item(request,item_id):
    return get_object_or_404(CartItem,id=item_id,cart_id=_cart_id(request))
    #o id do carrinho no banco precisa ser o mesmo id da secao senao retorna um 404

def cart_subtotal(request):
    return sum(item.total for item in get_cart_items(request))

def add_to_cart(request):
    print("🚨 FUNÇÃO add_to_cart FOI CHAMADA")
    postdata = request.POST.copy()
    slug = postdata.get('product_slug')
    quantity = int(postdata.get('quantity', 1))
    product = get_object_or_404(Product, slug=slug)
    cart_id = _cart_id(request)


    for item in get_cart_items(request):
        if item.product.id == product.id:
            item.augment_quantity(quantity)
            return  


    CartItem.objects.create(
        product=product,
        quantity=quantity,
        cart_id=cart_id
    )

        
def remove_from_cart(request):
    item_id = request.POST.get('item_id')
    get_single_item(request,item_id).delete()


def update_cart(request):
    item_id = request.POST.get('item_id')
    quantity = int(request.POST.get('quantity', 0))
    cart_item = get_single_item(request, item_id)

    if quantity > 0:
        cart_item.quantity = quantity
        cart_item.save()
    else:
        cart_item.delete()

#end carrinho