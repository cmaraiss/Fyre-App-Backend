from django.db import models
from django.conf import settings

class SportTypeSportPositionRel(models.Model):
    models.ForeignKey('SportType', on_delete=models.CASCADE)
    models.ForeignKey('SportPosition', on_delete=models.CASCADE)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'fyre_api_sport_type_sport_position_rel'
