from django.db import models
from django.urls import reverse
from django.conf import settings


class Region(models.Model):
    region_name = models.CharField(max_length=100)

    def __str__(self):
        return self.region_name

class Destination(models.Model):
    category = models.CharField(max_length=100)
    region = models.CharField(max_length=200)
    name = models.CharField(max_length=150)
    location = models.CharField(max_length=200)
    description = models.TextField()
    history = models.TextField(blank=True)
    image = models.ImageField(upload_to='destination_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('destination_list')

class Tapestry(models.Model):
    destination = models.ForeignKey(
        Destination,
        on_delete=models.CASCADE,
        related_name='tapestries'
    )
    name = models.CharField(max_length=150)
    location = models.CharField(max_length=200)
    description = models.TextField()
    history = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('destination_detail', kwargs={'pk': self.pk})


class BlogPost(models.Model):
    destination = models.ForeignKey(
        Destination,
        on_delete=models.CASCADE,
        related_name='destination_detail'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='destination_detail'
    )
    title = models.CharField(max_length=200)
    content = models.TextField()
    date_published = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('destination_detail', kwargs={'pk': self.pk})


class Photo(models.Model):
    destination = models.ForeignKey(
        Destination,
        on_delete=models.CASCADE,
        related_name='photos'
    )
    file_path = models.ImageField(upload_to='photos/')
    caption = models.CharField(max_length=255, blank=True)
    date_upload = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Photo - {self.destination.name}"


class Video(models.Model):
    destination = models.ForeignKey(
        Destination,
        on_delete=models.CASCADE,
        related_name='videos'
    )
    file_path = models.FileField(upload_to='videos/')
    caption = models.CharField(max_length=255, blank=True)
    date_upload = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Video - {self.destination.name}"
