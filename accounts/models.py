from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings


class CustomUser(AbstractUser):
    cpf = models.CharField(max_length=11, unique=True, null=True, blank=True)
    data_nascimento = models.DateField(null=True, blank=True)
    telefone = models.CharField(max_length=15,null=True,blank=True)
    endereco = models.CharField(max_length=100,null=True,blank=True)

    def is_complete(self):
        return all([self.cpf, self.data_nascimento, self.telefone, self.endereco])



#mantem essa porra