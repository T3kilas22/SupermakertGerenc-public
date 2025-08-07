from django.db import models

# Create your models here.
class Produto(models.Model):
    nome = models.CharField(max_length=100)
    estoque = models.IntegerField()
    foto = models.ImageField(upload_to='produtos/', null=True, blank=True)

    def __str__(self):
        return self.nome
    
    @classmethod
    def vender(cls, id, quantidade):
        cls = cls.objects.get(id=id)
        if quantidade <= cls.estoque:
            cls.estoque -= quantidade
            cls.save()
            return True
        return False

    @classmethod
    def addProduto(cls, nome, estoque, foto):
        cls.objects.create(nome=nome, estoque=estoque, foto=foto)

    @classmethod
    def deleteProduto(cls, id):
        cls.objects.filter(id=id).delete()