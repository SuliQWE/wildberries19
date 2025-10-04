from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    age=models.PositiveSmallIntegerField(validators=[MinValueValidator(18),
                                                       MaxValueValidator(80)],
                                           null=True, blank=True)
    phone_number=PhoneNumberField()
    STATUS_CHOICES=(
    ('Gold','Gold'),
    ('Silver','Silver'),
    ('Bronze','Bronze'),
    ('Simple', 'Simple')
    )
    status=models.CharField(max_length=32,choices=STATUS_CHOICES,default='Simple')
    created_date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name}-{self.last_name}'

class Category(models.Model):
    category_image=models.ImageField(upload_to='category_image/')
    category_name=models.CharField(max_length=64, unique=True)


class SubCategory(models.Model):
    category= models.ForeignKey(Category,on_delete=models.CASCADE)
    subcategory_name=models.CharField(max_length=64, unique=True)

class Product(models.Model):
    subcategory=models.ForeignKey(SubCategory,on_delete=models.CASCADE)
    product_name=models.CharField(max_length=64, unique=True)
    price=models.PositiveIntegerField()
    article_name=models.PositiveSmallIntegerField(unique=True)
    description=models.TextField()
    image=models.ImageField(upload_to='images/')
    video=models.FileField(upload_to='videos/', null=True, blank=True)


class ProductImage(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='images/')


class Review(models.Model):
    user=models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    comment=models.TextField()
    stars=models.CharField(choices=[(i, str(i))for i in range(1, 6)])
    created_at=models.DateTimeField(auto_now_add=True)


class Cart(models.Model):
    user=models.OneToOneField(UserProfile,on_delete=models.CASCADE)


class CartItem(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE)
    quantity=models.PositiveSmallIntegerField(default=1)