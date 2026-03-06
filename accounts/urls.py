from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'accounts'

class LogoutViewAllowGet(auth_views.LogoutView):
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', LogoutViewAllowGet.as_view(next_page='/accounts/login/'), name='logout'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
]
