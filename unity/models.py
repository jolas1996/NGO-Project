from django.db import models
from django.contrib.auth.models import User, auth
from django_resized import ResizedImageField

# Create your models here.

#Lets create the signup table here
class Signup(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    passport = ResizedImageField(size=[320,300], upload_to="passport/", null=True, blank=True)
    name = models.CharField(max_length=500, null=True, blank=True)
    email = models.CharField(max_length=500, null=True, blank=True)
    phone = models.CharField(max_length=500, null=True, blank=True)
    dob = models.DateField(null=True, blank=True)
    ph = models.CharField(max_length=500, null=True, blank=True)
    gender = models.CharField(max_length=500, null=True, blank=True)
    location = models.CharField(max_length=500, null=True, blank=True)
    username = models.CharField(max_length=500, null=True, blank=True)
    password = models.CharField(max_length=500, null=True, blank=True)
    is_superuser = models.CharField(max_length=500, null=True, blank=True)
    reset = models.CharField(max_length=500, null=True, blank=True)
    payment = models.IntegerField(null=True, blank=True)
    status = models.CharField(max_length=500, null=True, blank=True)
    class Meta:
        managed = True
        db_table = 'signup'

class Donation(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    donation_type = models.CharField(max_length=50)
    payment_method = models.CharField(max_length=50)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = True
        db_table = 'donation'

class Contact(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = True
        db_table = 'contact'

class Volunteer(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20, null=True, blank=True)
    skills = models.CharField(max_length=255)
    availability = models.CharField(max_length=100)
    message = models.TextField(null=True, blank=True)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = True
        db_table = 'volunteer'

class Newsletter(models.Model):
    email = models.EmailField()
    date_subscribed = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = True
        db_table = 'newsletter'