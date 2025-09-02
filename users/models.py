# users/models.py
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} Profile"
    
    def has_photo(self):
        """Check if user has uploaded a photo"""
        return bool(self.photo and hasattr(self.photo, 'url'))
    
    def get_photo_url(self):
        """Safely get photo URL or return None"""
        if self.has_photo():
            return self.photo.url
        return None
