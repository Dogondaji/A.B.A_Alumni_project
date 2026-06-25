from django.db import models

class Classmate(models.Model):
    full_name = models.CharField(max_length=200)
    nickname = models.CharField(max_length=100, blank=True, null=True) 
    position = models.CharField(max_length=100, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True) # Sabon gurbin lamba
    address = models.TextField(blank=True, null=True) # Sabon gurbin adireshi
    photo = models.ImageField(upload_to='student_photos/', blank=True, null=True)
    date_joined = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name