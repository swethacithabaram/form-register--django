
from django.urls import path
from . import views
app_name='loginformapp'


urlpatterns = [
    path('registerform/',views.registerform,name='registerform'),
    path('login/',views.loginform,name='loginform'),
    path('signin/',views.signin,name='signin'),
    path('logout/',views.logout,name='logout'),
    
]
