# User tables
from .user_level import UserLevel
from .user_type import UserType
from .custom_user import CustomUser

# Sport tables
from .sport_type import SportType
from .sport_position import SportPosition
from .career_tree import CareerTree

# Rel tables
from .sport_type_custom_user_rel import SportTypeCustomUserRel
from .sport_type_sport_position_rel import SportTypeSportPositionRel
from .user_level_custom_user_rel import UserLevelCustomUserRel  

# Attachment tables
from .attachment import Attachment