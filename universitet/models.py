from django.db import models

# Create your models here.

class Universities(models.Model):
    name = models.CharField(max_length=150)

    def __str__(self):
        return self.name


class Faculties(models.Model):
    name = models.CharField(max_length=150)
    univer = models.ForeignKey(Universities, null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Sciences(models.Model):
    name = models.CharField(max_length=150)
    faculties = models.ForeignKey(Faculties, null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.name