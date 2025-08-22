from django.urls import path
from . import views

app_name = 'books'
urlpatterns = [
	# /books/
	path('', views.book_list, name='book_list'),

	# /books/<int:book_id>/
	path('<int:id>/', views.book_detail, name='book_detail'),
]