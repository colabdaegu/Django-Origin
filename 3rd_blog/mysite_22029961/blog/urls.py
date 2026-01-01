from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.PostLV.as_view(), name='post_list'),
    path('post/', views.PostLV.as_view(), name='post_list'),
    path('post/<slug:slug>/', views.PostDV.as_view(), name='post_detail'),
    path('archive/', views.PostAV.as_view(), name='post_archive'),
    path('archive/<int:year>/', views.PostYAV.as_view(), name='post_archive_year'),    path('archive/<int:year>/<str:month>/', views.PostMAV.as_view(), name='post_archive_month'),    path('archive/<int:year>/<str:month>/<int:day>/', views.PostDAV.as_view(), name='post_archive_day'),
    path('archive/today/', views.PostTAV.as_view(), name='post_archive_day'),
]