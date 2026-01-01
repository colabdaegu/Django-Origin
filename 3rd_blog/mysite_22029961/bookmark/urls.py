from django.urls import path
from . import views

app_name = 'bookmark'
urlpatterns = [
	path('', views.BookmarkLV, name='bookmark_list'),
	path('<int:bookmark_id>/', views.BookmarkDV, name='bookmark_detail'),
]