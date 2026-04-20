from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views.user_viewset import UserViewSet
from .views.user_create import UserCreateView
from .views.user_update import UserUpdateView
from .views.api_root import api_root
from .views.sport_position_create import SportPositionListCreateView
from .views.sport_position_get import SportPositionGetView
from .views.user_type_all_get import UserTypeAllGetView
from .views.user_type_get import UserTypeGetView
from .views.user_type_post import UserTypePostView
from .views.career_tree_all_get import CareerTreeAllGetView
from .views.career_tree_post import CareerTreePostView
from .views.career_tree_get import CareerTreeGetView


router = DefaultRouter()
router.register(r'user_get', UserViewSet, basename='user')

urlpatterns = [
    path('', api_root, name='api-root'),
    path('', include(router.urls)),
    path('user_post/', UserCreateView.as_view(), name='user_post'),
    path('user_update/<int:pk>/', UserUpdateView.as_view(), name='user_update'),
    path('sport_positions_post/', SportPositionListCreateView.as_view(), name='sport_positions_post'),
    path('sport_positions_get/<int:pk>/', SportPositionGetView.as_view(), name='sport_positions_get'),
    path('user_types/', UserTypeAllGetView.as_view(), name='user_type_all_get'),
    path('user_types/<int:pk>/', UserTypeGetView.as_view(), name='user_type_get'),
    path('user_types_post/', UserTypePostView.as_view(), name='user_type_post'),
    path('career_tree_all_get/', CareerTreeAllGetView.as_view(), name='career_tree_all_get'),
    path('career_tree_post/', CareerTreePostView.as_view(), name='career_tree_post'),
    path('career_tree_get/<int:pk>/', CareerTreeGetView.as_view(), name='career_tree_get'),
]