from django.db import models
from store.models import Product
from django.urls import reverse

class ArticleCategory(models.Model):
    name = models.CharField(max_length=50,help_text='EX: Saude,Viagem,Tecnologia,Matematica,Bem Estar, ETC...')
    slug = models.SlugField(max_length=50,unique=True)
    description = models.TextField(help_text='Descrição da categoria')
    is_active = models.BooleanField(default=True)
    meta_keywords = models.CharField("Me Keywords",max_length=255,help_text='palavras chaves SEO separadas por virgula')
    meta_description = models.CharField("Meta Description",max_length=255,help_text='Conteudo de descrição da meta tag')
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'article_categories'
        ordering = ['created_at']
        verbose_name_plural = 'Categoria de Artigos'

    def __str__(self):
        return self.name      

    def get_absolute_url(self):
        return reverse('show_blog_category',kwargs={'slug':self.slug})

class Article(models.Model):
    CLASSIFICATION_FUNNEL = {
        'TOPO_FUNIL' : [
            ('Topo de Funil','Educativo/Informativo'),
            ('Topo de Funil','Listas'),
        ],

        'MEIO_FUNIL' : [
            ('Meio de Funil','Tutorial'),
            ('Meio de Funil','Estudo de caso'),
            ('Meio de Funil','Entrevista com especialista'),
        ],
        
        'FUNDO_FUNIL' : [
            ('Fundo de Funil','Review'),
            ('Fundo de Funil','Checklist'),
            ('Fundo de Funil','Comparação'),
            ('Fundo de Funil','Guia de Compra'),
        ]

        }
    position_funnel = models.CharField(max_length=30,choices=CLASSIFICATION_FUNNEL,help_text='Escolha a posição do artigo no funil de vendas')
    title = models.CharField(max_length=255,help_text='Titulo tag title')
    slug = models.SlugField(max_length=255,help_text='Valor Unico para url da Pagina do Artigo')
    description = models.TextField(help_text='Descrição do Artigo')
    no_index = models.BooleanField(default=False,help_text='Robots.txt indexação') 
    meta_keywords = models.CharField("Meta Keywords",max_length=255,help_text='palavras chaves SEO separadas por virgula')
    meta_description = models.TextField(help_text='meta descrição da pagina')
    html_artigo = models.TextField(help_text='Cole o Extends do post detail para exibir o artigo')
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    category = models.ManyToManyField(ArticleCategory)

    class Meta:
        db_table = 'articles'
        ordering = ['position_funnel']
        verbose_name_plural = 'Artigos'

    def __str__(self):
        return f'Artigo {self.get_position_funnel_display()}, {self.title}'
    
    def get_absolute_url(self):
        return reverse('post_detail',kwargs={'slug':self.slug})