from django.contrib import admin
from .models import Book, Article, Author, Post

admin.site.register([Book, Article, Author, Post])
