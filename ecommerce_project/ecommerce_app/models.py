from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)
    address = models.TextField()

    def __str__(self):
        return f"{self.user.username}'s Profile"


class Product(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.FloatField()
    stock = models.IntegerField(default=0)
    created_at = models.DateTimeField()

    def __str__(self):
        return self.title


class Comment(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="comments")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_comment')
    text = models.TextField()
    created_at = models.DateTimeField()

    def __str__(self):
        return f"Comment by {self.user} on {self.product}"


class Rate(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="rates")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rate_user')
    value = models.IntegerField()

    def __str__(self):
        return f"{self.product} rated {self.value} by {self.user}"


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField()
    
    products = models.ManyToManyField(Product, related_name="carts")

    def __str__(self):
        return f"Cart of {self.user}"


class Payment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.IntegerField()  
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.amount} ({self.status})"



class ProductHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    purchased_at = models.DateTimeField()

    def __str__(self):
        return f"History: {self.user} bought {self.product}"

#superuser surname:admin
#          password:admin