from django.db import models

class Project(models.Model):  # Bizning loyihalar
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/')
    created_at = models.DateTimeField(auto_now_add=True)
    link = models.URLField(blank=True, null=True)  # <-- mana shu yo‘q bo‘lishi mumkin

    def __str__(self):
        return self.title


class Blog(models.Model):  # Blog yangiliklar
    title = models.CharField(max_length=255)
    content = models.TextField()
    image = models.ImageField(upload_to='blogs/', blank=True, null=True)
    published_at = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return self.title


class TeamMember(models.Model):  # Bizning jamoa
    full_name = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    bio = models.TextField()
    photo = models.ImageField(upload_to='team/')
    linkedin_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.full_name
