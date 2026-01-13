from django.db import models
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=50,unique=True,help_text='valor unico para a urls da pagina de categoria,criado pelo nome')
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    meta_keywords = models.CharField("Meta Keywords",max_length=255,help_text='palavras chaves SEO separadas por virgula')
    meta_description = models.CharField("Meta Description",max_length=255,help_text='Conteudo de descrição da meta tag')
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'categories'
        ordering = ['-created_at']
        verbose_name_plural = 'Categorias'

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('show_category',kwargs={'slug':self.slug})

class Product(models.Model):
    name = models.CharField(max_length=255,unique=True,help_text='Digite o Nome do Produto')
    slug = models.SlugField(max_length=255,unique=True,help_text='valor unico do produto para a url da pagina, criado apartir do nome')
    brand = models.CharField(max_length=50)
    sku = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=9,decimal_places=2,blank=True,default=0.00)
    old_price=models.DecimalField(max_digits=9,decimal_places=2,blank=True,default=0.00) 
    image = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)
    is_bestseller = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False,help_text='Se marcado como verdadeiro o produto terá uma landing page premium')
    quantity = models.IntegerField()
    description = models.TextField()
    meta_keywords = models.CharField(max_length=255,help_text='palavras chaves separadas por virgula')
    meta_description = models.CharField("Meta Description",max_length=255,help_text='Conteudo de descrição da meta tag')
    created_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)
    categories = models.ManyToManyField(Category) 

    class Meta:
        db_table = 'products'
        ordering = ['-created_at']
        verbose_name_plural = 'Produtos'

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('show_product',kwargs={'slug':self.slug})
    
    def sales_price(self):#Ver como exibir so o retorno do desconto
        if self.old_price > self.price :
            total_descont = self.old_price - self.price 
            total_descont = total_descont *100 / self.old_price
            return self.price,total_descont
        else:
            return None



class IscaDigital(models.Model):
    TIPO = [
        ('pdf','pdf'),
        ('video','video'),
        ('cupom','cupom')
    ]
    tipo = models.CharField(max_length=50,choices=TIPO,help_text='Qual o tipo da isca digital')
    nome = models.ForeignKey(Product,on_delete=models.CASCADE)

    class Meta:
        db_table = 'isca_digital'
        verbose_name_plural = 'iscas'


    def __str__(self):
        return f'Isca digital {self.tipo}, {self.nome}'
    
    
class CartItem(models.Model):
    cart_id = models.CharField(max_length=50)
    date_added = models.DateTimeField(auto_now_add=True)
    quantity = models.IntegerField(default=1)
    product = models.ForeignKey(Product,unique=False,on_delete=models.CASCADE)

    class Meta:
        db_table = 'cart_items'
        ordering = ['date_added']

    @property
    def total(self):
        return self.quantity * self.product.price
    
    @property
    def name(self):
        return self.product.name
    
    @property
    def price(self):
        return self.product.price
    
    def get_absolute_ur(self):
        return self.proudct.get_absolute_url()
    
    def augment_quantity(self,quantity):
        self.quantity = self.quantity + int(quantity)
        self.save()
