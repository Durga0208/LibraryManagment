from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('books/', views.book_list, name='book_list'),
    path('books/add/', views.book_add, name='book_add'),
    path('books/<int:pk>/edit/', views.book_edit, name='book_edit'),
    path('books/<int:pk>/delete/', views.book_delete, name='book_delete'),

    path('members/', views.member_list, name='member_list'),
    path('members/add/', views.member_add, name='member_add'),

    path('borrow/', views.borrow_list, name='borrow_list'),
    path('borrow/add/', views.borrow_add, name='borrow_add'),
]
