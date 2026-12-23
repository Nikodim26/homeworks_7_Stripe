from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from users.models import User
from users.permissions import CanRegisterOrAdmin
from users.serializers import UserSerializer


class UsersViewSet(ModelViewSet):
    serializer_class = UserSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            return User.objects.all()

        return User.objects.filter(pk=user.pk)

    def get_permissions(self):
        if self.action == 'create':
            return [CanRegisterOrAdmin()]
        return [IsAuthenticated()]
