from django import template
from utils import cart
from django.contrib.flatpages.models import FlatPage

register = template.Library()

@register.inclusion_tag('includes/cart_summary.html',takes_context=True)
def cart_summary(context):
    request = context['request']
    return {#o valor do dicionario e o que usarei no template
        'cart_item_count': cart.cart_distinct_item_count(request),
        'cart_subtotal': cart.cart_subtotal(request)
    }

@register.inclusion_tag('includes/footer_links.html')
def flatpage_footer_links():
    pages = FlatPage.objects.filter(sites=1)
    return {'flatpages': pages }
 

@register.filter
def get_field_value(obj, field_name):
    return getattr(obj,field_name)
    