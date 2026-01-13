from django.db import models
from accounts.models import CustomUser
from django.conf import settings



ORDER_STATUS = (
    ('submitted','Submitted'),
    ('processing','Processing'),
    ('paid','Paid'),
    ('shipped','Shipped'),
    ('cancelled','Cancelled'),
    
)

class AdressMixin(models.Model):
    name = models.CharField(max_length=255)
    addres_1 = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    adrees_2 = models.CharField(max_length=255,blank=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    zip = models.CharField(max_length=20)
    country = models.CharField(max_length=50) 

    class Meta:
        abstract = True

class Order(AdressMixin):
    email = models.EmailField()
    phone = models.ForeignKey(CustomUser)
    status = models.CharField(max_length=20,choices=ORDER_STATUS,default='submitted')
    created_at = models.DateTimeField(auto_now_add=True)
    total = models.DecimalField(max_digits=10,decimal_places=2,default=0)


class OrderItem(models.Model):
    pass

class Payment(models.Model):
    pass