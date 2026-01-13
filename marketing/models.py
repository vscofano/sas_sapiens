from django.db import models
from django.urls import reverse
from django.utils import timezone
from blog.models import Article                          
from store.models import Product,IscaDigital
from django.utils import timezone
import json
from collections import Counter

class Avatar(models.Model):
    SEXO = [
        ('homens','Homens'),
        ('mulheres','Mulheres'),
        ('homens e mulheres','Homens e Mulheres')
    ]

    ESCOLHAS = {
        'classe_social' : [
            ('baixa','Baixa'),
            ('media','Media'),
            ('alta','Alta')
        ],
        'piramide_maslow': [
            ('fisiologica','Fisiologica'),
            ('segurança','Segurança'),
            ('social','Social'),
            ('estima','Estima'),
            ('auto_realização','Auto-Realização')
        ]

    }
    nome = models.CharField(max_length=50,help_text='Nome do Publico')
    sexo = models.CharField(max_length=50,choices=SEXO,help_text='escolha o sexo do Avatar')
    faixa_etaria = models.CharField(max_length=50,help_text='EX: Entre 20 e 30 anos')
    classe_social = models.CharField(max_length=50,choices=ESCOLHAS['classe_social'],help_text='Escolha a classe social a qual o avatar pertence, quanto maior a classe maior pode ser o preco do produto')
    piramide_maslow = models.CharField(max_length=50,choices=ESCOLHAS['piramide_maslow'],help_text='Qual nivel da piramide de maslow do avatar')
    dores = models.TextField(max_length=200,help_text='Escreva 3 dores do publico alvo separadas por virgula.Essas dores serao usadas no teste psicologico para identificacao e classificacao do avatar em lead')
    desejos = models.TextField(max_length=200,help_text='Escreva os prazeres do publico alvo separados por virgula. Essas desejos serao usadas no teste psicologico para identificacao e classificacao do avatar em lead')
    descricao = models.TextField('Descreva em detalhes o porque das dores e desejos do avatar. Ex: João quer sair do emprego porque não aguenta mais pegar o transito lotado(dor) todos os dias pela manha e quer passar mais tempo com seu filho(desejo) porque nao quer perder sua fase de crescimento')
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'publico_alvo'
        ordering = ['created_at']
        verbose_name_plural = 'Publico Alvo'


    def __str__(self):
        return self.nome
    
class TestePerfil(models.Model): 
    nome = models.CharField(max_length=50,help_text='qual o nome do teste/quizz ? O teste é composto por 5 perguntas, 2 de comportamento 2 de motivacao e 1 de tipo de comunicacao')
    slug = models.SlugField(max_length=50)


    class Meta:
        db_table = 'quizz'
        verbose_name_plural = 'Teste Psicologico de Perfil'

    def __str__(self):
        return self.nome
    
    def get_absolute_url(self):
        return reverse('test_detail',kwargs={'slug':self.slug})

class QuestaoTeste(models.Model):
    #chave:armazena no banco, valor:exibe para o usuario
    TIPO = [
        ('Pergunta 1','Estilo de Decisao'),
        ('Pergunta 2','Risco ou Segurança'),
        ('Pergunta 3','Recompensa Desejada'),
        ('Pergunta 4','Situação Hipotetica'),
        ('Pergunta 5','Tipo de Comunicação')
    ]
    tipo = models.CharField(max_length=50,choices=TIPO)
    texto = models.TextField(max_length=200)
    teste = models.ForeignKey(TestePerfil,on_delete=models.CASCADE,related_name='questoes')

    def __str__(self):
        return f'{self.teste} | {self.texto}'

class AlternativaQuestao(models.Model):
    CATEGORIA = [
        ('comportamento', 'Comportamento'),
        ('motivacao', 'Motivação'),
        ('comunicacao', 'Comunicação'),
    ]

    CLASSIFICACAO ={ 
        'COMPORTAMENTO':[
        ('impulsivo', 'Impulsivo'),
        ('racional', 'Racional'),
        ('visionario', 'Visionário'),
        ('cetico', 'Cético'),
        ],

        'MOTIVACAO':[
        # Motivação
        ('dor', 'Dor'),
        ('prazer', 'Prazer'),
        ('status', 'Status'),
        ('seguranca', 'Segurança'),
        ],

        'COMUNICACAO':[
        # Comunicação
        ('visual', 'Visual'),
        ('sinestesico', 'Sinestésico'),
        ('auditivo', 'Auditivo'),
    ]}

    categoria = models.CharField(max_length=20, choices=CATEGORIA)
    classificacao = models.CharField(max_length=20, choices=CLASSIFICACAO)
    questao = models.ForeignKey(QuestaoTeste,on_delete=models.CASCADE,related_name='alternativas')
    texto = models.TextField(max_length=200)

    def __str__(self):
        return f'{self.texto} | {self.categoria} | {self.classificacao}'
        #exibindo chave e valor no retorno return f"{self.classe_social} - {self.get_classe_social_display()}"

class SellFunnel(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=50)
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name='produto')
    avatar = models.ManyToManyField(Avatar,related_name='avatar')
    articles = models.ManyToManyField(Article,related_name='artigos')
    quizz = models.ForeignKey(TestePerfil,on_delete=models.CASCADE,related_name='funell')
    isca = models.ForeignKey(IscaDigital,on_delete=models.CASCADE,related_name='isca_digital')
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'sell_funnel'
        ordering = ['-created_at']
        verbose_name_plural = 'Funis de Venda'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('funnel_detail',kwargs={'slug':self.slug})


class Lead(models.Model):
    nome = models.CharField(max_length=200)
    email = models.EmailField()
    funil = models.ForeignKey(SellFunnel,on_delete=models.CASCADE)
    teste = models.ForeignKey(TestePerfil, on_delete=models.SET_NULL, null=True, blank=True)
    respostas_teste_perfil = models.JSONField()
    status = models.CharField(max_length=255,default='Novo Lead')
    perfil = models.CharField(max_length=200,blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    status_updated_at = models.DateTimeField(null=True,blank=True)

    def __str__(self):
        return self.nome
    
    def classificar_perfil(self):
        if not self.respostas_teste_perfil:
            return 'Perfil não Definido'
        
        comportamento = []
        motivacao = []
        comunicacao = ''

        for resposta in self.respostas_teste_perfil.values():
            categoria = resposta.get('categoria_resposta')
            classificacao = resposta.get('classificacao')

            if categoria == 'Comportamento':
                comportamento.append(classificacao)
            elif categoria == 'Motivação':
                motivacao.append(classificacao)
            elif categoria == 'Comunicação':
                comunicacao = f'{classificacao}'

        contagem_comportamento = Counter(comportamento)
        contagem_motivacao = Counter(motivacao)

        comportamento_final = contagem_comportamento.most_common(1)
        motivacao_final = contagem_motivacao.most_common(1)

        resultado = ''

        if comportamento_final:
            resultado += comportamento_final[0][0]
        if motivacao_final:
            resultado += f',Motivado por {motivacao_final[0][0]}'
        if comunicacao:
            resultado += f' com Comunicacao {comunicacao}'

        return resultado or 'Perfil não Definido'

    def save(self, *args, **kwargs):
        # Atualiza o status_updated_at sempre que o objeto for salvo e atualiza a classificacao do lead
        self.status_updated_at = timezone.now()
        self.perfil = self.classificar_perfil()
        print(f'Salvando lead: {self.nome}, status: {self.status}')
        super().save(*args, **kwargs)






'''
Melhorar pagina do funil de vendas |'''

'''

Email Marketing. Criar app que recebe o lead e envia as campanhas de e-mail conforme curso do joao castanheira. porem serao campanhas para os 4 tipos de perfis e uma campanha mista

ex: 50% impulsivo
    25% visionario
    25% racional

    Cada e-mail será composto de palavras e a campanha montada de acordo com a % do perfil. Sera usado um disparador de e-mail de terceiros
'''

'''
rodar o migrate e makemigrations com atencao aos dados alterados do banco para nao causar erro, se precisar inicie um novo banco de dados. ( )

Quando Tudo Isso Tiver Rodando Lisinho iniciar programacao do check-out ( ) 

Conecatar com api do google analitics vai ficar pra depois do lancamento, primeiro vamos usar o analitics mesmos | Criar funçoes necessarias para analise dos funis. Após os estudos de estatisticas criaremos um dashboard pika das galaxias
'''