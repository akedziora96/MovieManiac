from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from users.api.views import EmailTokenObtainPairView, LogoutView, CurrentUserView

urlpatterns = [
    path('auth/login/', EmailTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/logout/', LogoutView.as_view(), name='logout'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/user/', CurrentUserView.as_view(), name='current_user'),
]
