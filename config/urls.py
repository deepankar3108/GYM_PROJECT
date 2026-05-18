from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views

from core import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('login/', auth_views.LoginView.as_view(template_name='login.html')),
    path('logout/', auth_views.LogoutView.as_view()),

    path('', views.home),
    path('clients/', views.client_list),
    path('clients/<int:id>/', views.client_detail),

    # 🔥 SMS URL (FINAL)
    path('send-expiry-sms/', views.send_expiry_sms),
    path('clients/<int:client_id>/add-calories/', views.add_calories),

]

