from django.contrib import admin
from .models import Classmate

class ClassmateAdmin(admin.ModelAdmin):
    # Yanzu zai nuna suna, inkiya, matsayi, da lambar waya a jerin dalibai
    list_display = ('full_name', 'nickname', 'position', 'phone_number', 'date_joined')
    search_fields = ('full_name', 'nickname', 'phone_number')

admin.site.register(Classmate, ClassmateAdmin)