from django.db import models
from django.conf import settings

class CareerTree(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    school = models.CharField(max_length=80, unique=True, blank=False, null=False)
    Team = models.CharField(max_length=20, unique=True, blank=False, null=False)
    date_start = models.DateField()
    date_end = models.DateField()
    years = models.CharField(max_length=40, unique=True, blank=False, null=False)
    total_years = models.CharField(max_length=40, unique=True, blank=False, null=False)
    sport_type = models.ForeignKey('SportType', on_delete=models.CASCADE)
    sport_position = models.ForeignKey('SportPosition', on_delete=models.CASCADE)
    user_level = models.ForeignKey('UserLevel', on_delete=models.CASCADE)
    description = models.TextField()

    def __str__(self):
        return self.school

    class Meta:
        db_table = 'fyre_api_career_tree'
