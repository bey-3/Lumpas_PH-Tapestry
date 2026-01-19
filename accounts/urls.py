from django.urls import path
from django.contrib.auth import views as auth_views
from .views import SigUp

urlpatterns = [
    path('signup/', SigUp.as_view(), name='signup'),

    path('login/', auth_views.LoginView.as_view(
        template_name='app/login.html',
        redirect_authenticated_user=True,
        next_page='home'
    ), name='login'),

    path('logout/', auth_views.LogoutView.as_view(next_page=''), name='logout'),
]
