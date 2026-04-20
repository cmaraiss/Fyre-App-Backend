from django.db import models
from .custom_user import CustomUser

class UserLevelCustomUserRel(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    user_level = models.ForeignKey('UserLevel', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} - {self.user_level.name}"

    class Meta:
        db_table = 'fyre_api_user_level_custom_user_rel'