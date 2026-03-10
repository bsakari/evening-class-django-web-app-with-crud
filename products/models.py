from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=255)
    quantity = models.CharField(max_length=255)
    size = models.CharField(max_length=255)
    price = models.CharField(max_length=255)
    
    def __str__(self):
        return self.name

class AccessToken(models.Model):
    token = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        get_latest_by = 'created_at'
    
    def __str__(self):
        return self.token
