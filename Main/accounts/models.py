from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    ROLE_ENTREPRENEUR = 'entrepreneur'
    ROLE_GOVERNMENT = 'government'
    
    ROLE_CHOICES = [
        (ROLE_ENTREPRENEUR, 'Entrepreneur'),
        (ROLE_GOVERNMENT, 'Government'),
    ]
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default=ROLE_ENTREPRENEUR)
    organization = models.CharField(max_length=150, blank=True)
    position = models.CharField(max_length=100, blank=True)
    profile_photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)

    def is_government(self):
        return self.role == self.ROLE_GOVERNMENT

    def is_entrepreneur(self):
        return self.role == self.ROLE_ENTREPRENEUR

    def __str__(self):
        return self.get_full_name() or self.username