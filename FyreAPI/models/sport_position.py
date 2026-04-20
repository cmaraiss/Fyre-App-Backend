from django.db import models
from django.conf import settings

class SportPosition(models.Model):
    name = models.CharField(max_length=40, unique=True, blank=False, null=False)
    description = models.TextField()

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'fyre_api_sport_position'
