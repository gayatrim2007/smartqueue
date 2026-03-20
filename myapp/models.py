from django.db import models




class Token(models.Model):
    name = models.CharField(max_length=100)
    service = models.CharField(max_length=50)
    token_number = models.IntegerField()

    def __str__(self):
        return self.name