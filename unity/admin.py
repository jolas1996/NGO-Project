from django.contrib import admin
from .models import Signup, Donation, Contact, Volunteer, Newsletter

# Register your models here.
admin.site.register(Signup)
admin.site.register(Donation)
admin.site.register(Contact)
admin.site.register(Volunteer)
admin.site.register(Newsletter)
