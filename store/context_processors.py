from .models import StoreUser


def store_user(request):
    user_id = request.session.get('user_id')
    user = None
    if user_id:
        try:
            user = StoreUser.objects.get(id=user_id)
        except StoreUser.DoesNotExist:
            request.session.pop('user_id', None)
    return {'store_user': user}
