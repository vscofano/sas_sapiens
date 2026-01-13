from django.shortcuts import render
from django.views import generic
from django.conf import settings
from django.http.response import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
import stripe

class TutorialCheckoutView(generic.TemplateView):
    template_name = 'checkout.html'

#manipulando solitacao XHR
@csrf_exempt
def stripe_config(request):
    if request.method == 'GET':
        stripe_config = {'publickey':settings.STRIPE_PUBLISHABLE_KEY}
        return JsonResponse(stripe_config, safe=False)


#criando sessao de checkout
@csrf_exempt
def create_checkout_session(request):
    if request.method == 'GET':
        domain_url = 'http://localhost:8000/'
        stripe.api_key = settings.STRIPE_SECRET_KEY
        try:
            #aqui entramos com sessao do usuario, carrinho, juntamos os dados da sessao da loja com o checkout
            checkout_session = stripe.checkout.Session.create(
                success_url = domain_url + 'checkout/success?session_id={CHECKOUT_SESSION_ID}',
                cancel_url = domain_url + 'checkout/cancelled/',
                payment_method_types = ['card'],
                mode = 'payment',
                line_items = [
                    {
                        'price_data': {
                            'currency': 'usd',
                            'product_data': {
                                'name': 'T-shirt',
                            },
                            'unit_amount': 2000,
                        },
                        'quantity': 1,
                    }
                ]
            )
            return JsonResponse({'sessionId': checkout_session['id']})
        except Exception as e:
            return JsonResponse({'error':str(e)})


class SuccessView(generic.TemplateView):
    template_name = 'success.html'


class CancelledView(generic.TemplateView):
    template_name = 'cancelled.html'


#endpoint webhook
@csrf_exempt
def stripe_webhook(request):
    stripe.api_key = settings.STRIPE_SECRET_KEY
    endpoint_secret = settings.STRIPE_ENDPOINT_SECRET 
    payload = request.body
    sig_header = request.META['HTTP_STRIPE_SIGNATURE']
    event = None
    try:
        event = stripe.Webhook.construct_event(
            payload,sig_header,endpoint_secret
        )
    except ValueError as e:
        return HttpResponse(status=400)
    except stripe.error.SignatureVerificationError as e:
        return HttpResponse(status=400)
    
    #se o checkout for bem sucedido(aqui poderia ser outros eventos do stripe)
    if event ['type'] == 'checkout.session.completed':
        print('payment was successful',flush=True)
        #TODO: aqui entra customizacoao de codigo, enviar email de confirmacao, enviar algum link de produto, atualizar estoque
    
    return HttpResponse(status=200)







#TODO: Ajeitar front en quando a pagina tiver carregando algo ex: exibir mensagem aguarde enquanto estamos carregando o check-out