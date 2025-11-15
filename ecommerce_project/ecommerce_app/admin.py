from django.contrib import admin
from .models import Profile, Product, Comment, Rate, Cart, Payment, ProductHistory

admin.site.register(Profile)
admin.site.register(Product)
admin.site.register(Comment)
admin.site.register(Rate)
admin.site.register(Cart)
admin.site.register(Payment)
admin.site.register(ProductHistory)
