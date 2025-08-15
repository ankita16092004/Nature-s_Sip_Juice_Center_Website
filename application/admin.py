from django.contrib import admin
from application.models import *

# star (*) means all tables we fetch from models.py where we create table in django
# Register your models here.

admin.site.register(enquiry_table)
admin.site.register(franchise_table)  
