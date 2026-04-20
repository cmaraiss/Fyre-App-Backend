from django.db import models
from .custom_user import CustomUser

class SportTypeCustomUserRel(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    sport_type = models.ForeignKey('SportType', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} - {self.sport_type.name}"

    class Meta:
        db_table = 'fyre_api_sport_type_custom_user_rel'