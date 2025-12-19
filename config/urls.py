
from django.contrib import admin
from django.urls import path
from main.views import (
    BookAPIView, EditBookAPIView, ArticleAPIView, 
    EditArticleAPIView, AuthorAPIView, EditAuthorAPIView, PostAPIView, EditPostAPIView)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/', BookAPIView.as_view()),
    path('books/<int:pk>/', EditBookAPIView.as_view()),
    path('articles/', ArticleAPIView.as_view()),
    path('articles/<int:pk>/', EditArticleAPIView.as_view()),
    path('authors/', AuthorAPIView.as_view()),
    path('authors/<int:pk>/', EditAuthorAPIView.as_view()),
    path('posts/', PostAPIView.as_view()),
    path('posts/<int:pk>/', EditPostAPIView.as_view()),
]