from django.db import models
from django.utils.safestring import mark_safe

class Book(models.Model):
    title = models.CharField(max_length=100, null=True, blank=True)
    author = models.CharField(max_length=100, null=True, blank=True)
    pages = models.IntegerField(null=True, blank=True)
    available = models.CharField(max_length=100, null=True, blank=True)
    data = models.DateField(null=True, blank=True)
    time = models.DateTimeField(null=True, blank=True)
    image = models.ImageField()

    def __str__(self):
        return self.title

    def image_tag(self):
        return mark_safe('<img src="/mediafile/%s" width="100" height="100" />' % (self.image))

    image_tag.short_description = 'Image'