from django.contrib import admin
from .models import (
    UserLevel,
    UserType,
    CustomUser,
    SportType,
    SportPosition,
    CareerTree,
    SportTypeCustomUserRel,
    SportTypeSportPositionRel,
    UserLevelCustomUserRel,
    Attachment
)

# Register each model with the admin site
admin.site.register(UserLevel)
admin.site.register(UserType)
admin.site.register(CustomUser)
admin.site.register(SportType)
admin.site.register(SportPosition)
admin.site.register(CareerTree)
admin.site.register(SportTypeCustomUserRel)
admin.site.register(SportTypeSportPositionRel)
admin.site.register(UserLevelCustomUserRel)
admin.site.register(Attachment)