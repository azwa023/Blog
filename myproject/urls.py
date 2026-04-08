from django.contrib import admin
from django.urls import path
from myproject.views import post_list, post_detail, about

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', post_list, name='post_list'),
    path('post/<slug:slug>/', post_detail, name='post_detail'),
    path('about/', about, name='about'),
]
