from django.db import models
from django.contrib.auth.models import AbstractBaseUser



class CustomUser(AbstractBaseUser):
    email = models.EmailField(unique = True)
    confirmation_code = models.CharField(max_length=10, blank=True, null=True)
    code_created_at = models.DateTimeField(
        auto_now_add=True,
        blank=True,
        null=True
    )
    code_expires_at = models.DateTimeField(blank=True, null=True)

