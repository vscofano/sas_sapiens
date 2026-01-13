from django.conf import settings
from django.contrib.auth.views import LoginView,LogoutView,PasswordChangeView,PasswordResetDoneView,PasswordResetCompleteView,PasswordResetConfirmView,PasswordResetView
from django.urls import reverse_lazy
from django.views import generic,View
from .forms import CustomUserCreationForm,ChangeEmailForm
from .models import CustomUser
from django.contrib import messages
from django.contrib.auth import authenticate,login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode,urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.contrib.auth.tokens import default_token_generator

User = get_user_model()


#login
class CustomLoginView(LoginView):
    template_name = 'accounts/user_form.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        if next_url:
            return next_url
        return settings.LOGIN_REDIRECT_URL

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Login'
        context['button_text'] = 'Entrar'
        context['extra_links'] = [
            {'url': reverse_lazy('signup'), 'text': 'Cadastre-se'},
            {'url': reverse_lazy('password_reset'), 'text': 'Esqueceu a senha?'},
        ]
        context['next'] = self.request.GET.get('next', '')
        context['is_login'] = True
        return context
    
    #cookies de expiracao login
    def form_valid(self, form):
        remember_me = self.request.POST.get('remember_me') == 'on'
        if remember_me:
            self.request.session.set_expiry(30 *24 *60 *60)#30 dias
        else:
            self.request.session.set_expiry(0)
        return super().form_valid(form)
    
    
#cadastro 
class SignUpView(generic.CreateView): 
    form_class = CustomUserCreationForm 
    template_name = 'accounts/user_form.html'  
    redirect_authenticated_user = True

    def get_context_data(self, **kwargs): 
        context = super().get_context_data(**kwargs) 
        context['page_title'] = 'Cadastro' 
        context['button_text'] = 'Cadastrar' 
        context['extra_links'] = [ {'url': reverse_lazy('login'),'text': 'Ja possui Conta ? Entre '}, ] 
        context['next'] = self.request.GET.get('next', '')
        context['is_login'] = False
        return context

    def form_valid(self, form):
        user = form.save()
        login(self.request, user, backend='django.contrib.auth.backends.ModelBackend'   )
        messages.success(self.request, f"Bem-vindo, {user.username}! Sua conta foi criada com sucesso 🎉")
        next_url = self.request.POST.get('next') or self.request.GET.get('next')
        if next_url:
            return redirect(next_url) 

        return redirect(settings.LOGIN_REDIRECT_URL)


#esqueci minha senha. reset via email
class CustomPasswordResetView(PasswordResetView):
    template_name = 'accounts/user_form.html'
    email_template_name = 'accounts/recover_password/password_reset_email.html'
    subject_template_name = 'accounts/recover_password/password_reset_subject.txt'
    success_url = reverse_lazy('password_reset_done')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Redefinir Senha'
        context['button_text'] = 'Enviar E-mail'
        context['extra_links'] = [
            {'url': reverse_lazy('login'),'text': 'Voltar ao Login'},
        ]
        return context

class CustomPasswordResetDoneView(PasswordResetDoneView):
    template_name = 'accounts/user_form.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Redefinir Senha'
        context['info_text'] = 'Se existir uma conta com esse email, enviamos instruções para redefinir a senha.'
        context['button_text'] = ''
        context['form'] = None
        context['extra_links'] = [
            {'url': reverse_lazy('login'),'text': 'Voltar ao Login'},
        ]
        return context
    
class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    template_name = 'accounts/user_form.html'
    success_url = reverse_lazy('password_reset_complete')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Nova Senha'
        context['button_text'] = 'Alterar Senha'
        context['extra_links'] = []
        return context

class CustomPasswordResetCompleteView(PasswordResetCompleteView):
    template_name = 'accounts/user_form.html'   

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Senha Redefinida'
        context['info_text'] = 'Sua senha foi alterada com sucesso'
        context['button_text'] = ''
        context['form'] = None
        context['extra_links'] = [
            {'url': reverse_lazy('login'),'text': 'Entrar'},
        ]
        return context

#trocar senha (usuario logado)
class CustomPasswordChangeView(LoginRequiredMixin,PasswordChangeView):
    template_name = 'accounts/user_form.html'
    success_url = reverse_lazy('password_change_done')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Trocar Senha'
        context['button_text'] = 'Alterar senha'
        context['extra_links'] = []
        return context    

class CustomPasswordChangeDoneView(PasswordResetDoneView):
    template_name = 'accounts/user_form.html'
  
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Senha alterada'
        context['info_text'] = 'Sua senha foi alterada com sucesso'
        context['extra_links'] = [{'url': reverse_lazy('my_account'), 'text': 'Voltar ao dashboard'}]
        context['button_text'] = ''
        context['extra_links'] = [
            {}
        ]

        return context

# View 1: Envia o link de confirmação
class ChangeEmailView(LoginRequiredMixin, generic.FormView):
    template_name = 'accounts/change_email.html'
    form_class = ChangeEmailForm
    success_url = reverse_lazy('change_email') 

    def form_valid(self, form):
        new_email = form.cleaned_data['new_email']
        user = self.request.user

        # Cria token temporário
        token = default_token_generator.make_token(user)
        uid = urlsafe_base64_encode(force_bytes(user.pk))

        # Monta link de confirmação
        domain = get_current_site(self.request).domain
        confirm_link = f'http://{domain}/accounts/confirm-email/{uid}/{token}/{new_email}/'

        # Envia o e-mail de confirmação
        subject = 'Confirme seu Novo E-mail'
        message = render_to_string('accounts/email_change_confirm.html', {
            'user': user,
            'confirm_link': confirm_link,
        })
        send_mail(subject, message, 'no-reply@sapiens.com', [new_email])
        messages.info(self.request, 'Enviamos um link de confirmação para seu novo e-mail.')
        return super().form_valid(form)


# View 2: Confirma e altera o e-mail
class ConfirmEmailChangeView(LoginRequiredMixin, generic.View):
    def get(self, request, uidb64, token, new_email):
        try:
            uid = urlsafe_base64_decode(uidb64).decode()
            user = User.objects.get(pk=uid)
        except (TypeError, ValueError, OverflowError, User.DoesNotExist):
            user = None

        if user and default_token_generator.check_token(user, token):
            user.email = new_email
            user.save()
            messages.success(request, 'Seu e-mail foi atualizado com sucesso!')
            return redirect('my_profile', pk=user.pk)
        else:
            messages.error(request, 'Link inválido ou expirado,tente novamente')
            return redirect('change_email')


#logout
class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('login') 

#my_profile
class UserProfileView(LoginRequiredMixin,generic.DetailView):
    model = CustomUser
    template_name = 'accounts/user_profile.html'
    context_object_name = 'data_profile'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        excluded_fields = ['id','password','last_login','is_superuser','is_staff','is_active','user_permission','groups']
        context['fields'] = [f for f in self.object._meta.fields if f.name not in excluded_fields]
        return context

class UserEditView(LoginRequiredMixin,generic.UpdateView):
    model = CustomUser
    template_name = 'accounts/edit_user_profile.html'
    context_object_name = 'data_profile'
    fields = ['first_name','last_name','telefone','endereco','username',]#completar com restantes dos campos quando o app exigir todas as informacoes do usuario
    success_url = reverse_lazy('my_profile')

    def get_success_url(self):
        return reverse_lazy('my_profile',kwargs={'pk':self.object.pk})

    def get_object(self):
        #garante que o usuario edite apenas o propio perfil
        return self.request.user


#redirecionamento url all_auth
@login_required
def custom_email_redirect_allauth(request):
    return redirect('my_profile',pk=request.user.pk)






#########################################################################################################################################
#bugs 
#PEQUENO DELAY NO RESET DE SENHA (ESQUECI MINHA SENHA)
                
#adicionar google payments no check-out


#configurando check-out 
    #primeiro: fazer funcionar seguindo o tutorial do site https://testdriven.io/blog/django-stripe-tutorial/?utm_source=chatgpt.com
    #segundo: adaptar o codigode acordo com o prompt gpt mais livro (depois de entender como funciona faremos o chekout para ecommerce)

#########################################################################################################################################

    #TODO: AO FINALIZAR CHECK-OUT/MODEL USER ESTAREMOS NA METADE DO DESENVOLVIMENTO E TEREMOS O FLUXO DO ECOMEERCE PRATICAMENTE PRONTO,ENTAO VAMOS ESCREVER TODOS OS TESTES NECESSARIOS, REVIZAR O CODIGO E VAMO ESTILIZAR COM BOOTSTRAP USANDO CODIGO LIMPO DEIXANDO O PROJETO NAVEGAVEL E PRONTO PRO PRIMEIRO comiit no git/git hub. Ao final documentar tudo escrever artigos no Medium com estrutura logica de tutorial e posts no Linkedin + videos YT (Mini funil de Vendas) e VAMOS VENDER ESSA PARTE DO CODIGO COMO FONTE DE RENDA EM MERCADO DE VENDA DE CODIGO...
    #Prazo 26/10

#TODO: Seguindo a Sequencia do Livro, antes de iniciar os testes precisamos criar o app de Marketing que fara toda a comunicacao com o cliente e toda a analise e rastreamento desde quando o ninja entra na vila ate a saida da mesma alem das permissoes de acesso ao final. Ao final , realizar todos os testes e fazer o deploy. Ai o sistema estrara pronto para ser lancado e mostrado para outras pessoas adiquirirem o mesmo. [Prazo ]

#Lancamento do Sistema Dia 22/11/2025 , 
    #falta 10 topicos para o deploy do sistema
        # Farei blocos de 3 topicos a cada 7 dias pra sobrar tempo