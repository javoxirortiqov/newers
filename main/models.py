from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=200)
    intro = models.TextField()
    image = models.ImageField(upload_to='articles/')
    read_time = models.DurationField()
    views = models.PositiveIntegerField(default=0)
    comments = models.ForeignKey('Comment', on_delete=models.CASCADE,blank=True, null=True)
    date = models.DateTimeField(auto_now_add=True)
    created_at = models.DateTimeField(auto_now_add=True)
    published = models.BooleanField(default=False)
    tags = models.ManyToManyField('Tag', related_name='articles')
    categories = models.ManyToManyField('Category', related_name='articles')

    def __str__(self):
        return self.title

class Tag(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Comment(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    published = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.full_name} - {self.message}"

class Contex(models.Model):
    text = models.TextField()
    image = models.ImageField(upload_to='context/')
    article_id = models.ForeignKey('Article', on_delete=models.CASCADE)

    def __str__(self):
        return self.text

class NewsLetter(models.Model):
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email

class Contact(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    subject = models.CharField(max_length=200)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.subject}"


