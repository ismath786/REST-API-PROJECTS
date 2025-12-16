from django.db import models

# Create your models here.
class BookModel(models.Model):
    title=models.CharField(max_length=30)
    author=models.CharField(max_length=30)
    price=models.IntegerField()
    language=models.CharField(max_length=30)
    image=models.ImageField(upload_to="images")

    def __str__(self):
        return self.title