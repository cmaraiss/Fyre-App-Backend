from django.db import models
from django.conf import settings

class Attachment(models.Model):
    name = models.CharField(max_length=40, unique=True, blank=False, null=False)
    description = models.TextField()
    file_data = models.TextField(blank=False, null=False)
    file_type = models.CharField(max_length=50, blank=False, null=False)
    file_size = models.PositiveIntegerField(blank=False, null=False)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'fyre_api_attachment'
