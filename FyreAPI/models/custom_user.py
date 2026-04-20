from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    user_type = models.ForeignKey('UserType', on_delete=models.CASCADE, blank=True, null=True)
    profile_picture = models.ForeignKey('Attachment', on_delete=models.CASCADE, blank=True, null=True, related_name='profile_pictures')
    identification = models.ForeignKey('Attachment', on_delete=models.CASCADE, blank=True, null=True, related_name='identifications')
    height = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    birthdate = models.DateField(blank=True, null=True)
    about_me = models.TextField(max_length=150, blank=True, null=True)
    verified = models.BooleanField(default=False)

    def __str__(self):
        return self.username

    class Meta:
        db_table = 'fyre_api_custom_user'
