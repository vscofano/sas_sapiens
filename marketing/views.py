from django.shortcuts import get_object_or_404,redirect
from django.http import HttpResponse
from django.views import generic
from django.db.models import Prefetch
from django.urls import reverse_lazy
from.models import Lead,TestePerfil,SellFunnel
from.forms import LeadRespostaForm

#colocar o app de marketing todo em portugues ?
#logica de disparos de e-mail sera feita com as propias funcoes de disparo automatico do django, usar chat gpt para criar email seguro que nao caia em spam(Brevo (Sendinblue) aceita até 300 e-mails/dia grátis, com estatísticas, automação e fila inteligente.)

class FormularioView(generic.FormView):
    template_name = 'captura.html'
    success_url = reverse_lazy('pagina_obrigado')
    form_class = LeadRespostaForm

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        teste = self.get_teste()  # Obtém o TestePerfil
        kwargs['teste_id'] = teste.id  # Passa o ID do TestePerfil para o formulário
        return kwargs

    def get_teste(self):
        # Altere para buscar pelo slug em vez do ID
        teste_slug = self.kwargs['testeperfil_slug']  
        return get_object_or_404(TestePerfil, slug=teste_slug)
    
    def get_funell(self):
        # Altere para buscar pelo slug em vez do ID
        funnel_slug = self.kwargs['sellfunnel_slug']  
        return get_object_or_404(SellFunnel, slug=funnel_slug)  

    def form_valid(self, form):
        nome = form.cleaned_data['nome']
        email = form.cleaned_data['email']
        respostas = {}
        teste = self.get_teste()
        funil = self.get_funell()

        # Coleta respostas do formulário
        for index, questao in enumerate(teste.questoes.all(), start=1):
            resposta_key = f'resposta_{questao.id}'
            alternativa_id = form.cleaned_data.get(resposta_key)

            if alternativa_id:
                alternativa = questao.alternativas.get(id=alternativa_id)

                respostas[f'pergunta_{index}'] = {
                    'tipo_pergunta': questao.get_tipo_display(),
                    'categoria_resposta': alternativa.get_categoria_display(),
                    'classificacao': alternativa.get_classificacao_display()
                }


        # Cria o lead e salva as respostas no modelo Lead

        lead = Lead(
            nome=nome,
            email=email,
            funil=funil,
            teste=teste,
            respostas_teste_perfil=respostas,
            status='Lead Respondeu o Teste'
        )
        lead.save()
        self.request.session['lead_id'] = lead.id
        return redirect(self.success_url)

    def form_invalid(self, form):
        return self.render_to_response(self.get_context_data(form=form))
    

class ObrigadoLeadQuizzTemplateView(generic.TemplateView):
    template_name = 'obrigado.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        lead_id = self.request.session.get('lead_id')
        if lead_id:
            context['lead'] = Lead.objects.get(id=lead_id)
        else:
            context['lead'] = None
        return context
    
class FunilListView(generic.ListView):
    model = SellFunnel
    template_name = 'index_all_funnel.html'
    context_object_name = 'list_funnels'

    def get_queryset(self):
        return SellFunnel.objects.select_related(
            'product',
            'quizz',
        ).prefetch_related(
            'articles'  # Traz todos os artigos de uma vez
        )
    
class DetailFunnel(generic.DetailView):
    model = SellFunnel
    template_name = 'detail_funnel.html'
    context_object_name = 'detail_funnel'

    def get_queryset(self):
        return SellFunnel.objects.select_related(
            'product',
            'quizz',
            'isca'
        ).prefetch_related(
            'avatar', # Traz todos os avatares de uma vez
            'articles'  # Traz todos os artigos de uma vez
        )


class TesteListView(generic.ListView):
   model = TestePerfil
   template_name = 'all_tests.html'
   context_object_name = 'list_test'

   def get_queryset(self):
       return TestePerfil.objects.prefetch_related(
           'funell',
       )

class TesteDetailView(generic.DetailView):
   model = TestePerfil
   template_name = 'detail_test.html'
   context_object_name = 'test_detail'

   def get_queryset(self):
       return TestePerfil.objects.prefetch_related(
            'questoes', # Traz todas as questoes de uma vez
            Prefetch('questoes__alternativas') # Traz todas as alternativas associadas as questoes  de uma vez

       )





