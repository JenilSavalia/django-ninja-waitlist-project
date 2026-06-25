from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

# Create your models here.
class WaitlistEntry(models.Model):
    user = models.ForeignKey(User, default = None, on_delete=models.SET_NULL, null=True, blank=True)
    email = models.EmailField()
    timestamp = models.DateTimeField(auto_now_add=True)

    