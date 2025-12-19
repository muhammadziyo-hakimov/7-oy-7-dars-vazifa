from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    desc = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    
class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
    

class Author(models.Model):
    name = models.CharField(max_length=100)
    desc = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
    
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
