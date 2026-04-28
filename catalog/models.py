from django.db import models


class Product(models.Model):
    STATUS_CHOICES = [
        ('draft',  'Qaralma'),
        ('published',  'Derc edilib'),
        ('out_of_stock',  'Anbarda yoxdur'),
    ]

    name = models.CharField(max_length=100,  verbose_name="Mehsulun Adi")
    description = models.TextField(null=True, blank=True,  verbose_name="Mehsul haqqinda elave qeyd")
    price = models.DecimalField(max_digits=10,  decimal_places=2,  verbose_name="Qiymet")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES,  default='draft',  verbose_name='Status')

    def __str__(self):
        return self.name 

    class Meta:
        verbose_name = 'Mehsul'
        verbose_name_plural = 'Mehsullar' 

        