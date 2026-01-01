from django.db import models

# Create your models here.
class Bookmark(models.Model):
    title = models.CharField(max_length=100, blank=True)  # 북마크 제목, Blank 허용
    url = models.URLField(unique=True)  # 북마크 URL, 고유값 제약 조건

    def __str__(self):
        return self.title