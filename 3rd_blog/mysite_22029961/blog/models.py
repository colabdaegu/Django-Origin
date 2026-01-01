from django.db import models
from django.urls import reverse

# Create your models here.
class Blog(models.Model):
	title = models.CharField(max_length=50)
	slug = models.SlugField(max_length=50, unique=True)
	description = models.CharField(max_length=100, blank=True)
	content = models.TextField()
	create_dt = models.DateTimeField(auto_now_add=True)
	modify_dt = models.DateTimeField(auto_now=True)

	def get_absolute_url(self):
        	return reverse('blog:post_detail', args=[self.slug])

	def __str__(self):
		return self.title