from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.reverse import reverse

@api_view(['GET'])
def api_root(request, format=None):
    user_id = request.query_params.get('user_id', '1')

    return Response({
        'user_get': reverse('user-list', request=request, format=format),
        'user_post': reverse('user_post', request=request, format=format),
        'user_update': reverse('user_update', kwargs={'pk': user_id}, request=request, format=format),
        'sport_positions_post': reverse('sport_positions_post', request=request, format=format),
        'sport_positions_get': reverse('sport_positions_get', kwargs={'pk': 1}, request=request, format=format),
        'user_types_all_get': reverse('user_type_all_get', request=request, format=format),
        'user_type_get': reverse('user_type_get', kwargs={'pk': 1}, request=request, format=format),
        'user_types_post': reverse('user_type_post', request=request, format=format),
        'career_tree_all_get': reverse('career_tree_all_get', request=request, format=format),
        'career_tree_post': reverse('career_tree_post', request=request, format=format),
        'career_tree_get': reverse('career_tree_get', kwargs={'pk': 1}, request=request, format=format),
    })