from django.db import models

class Plant(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    supplier_price = models.DecimalField(max_digits=8, decimal_places=2)
    selling_price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='plants/')

    def __str__(self):
        return self.name
