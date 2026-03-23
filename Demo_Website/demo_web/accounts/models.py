from django.db import models

# Create your models here.
class CustomUser(models.Model):
    name =  models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=200)
    is_verified = models.BooleanField(default=False)
    otp = models.CharField(max_length=6 , null=True , blank=True)
    otp_created_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.email
