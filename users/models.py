from django.db import models


class User(models.Model):
    name = models.CharField(max_length=150)
    username = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    class Meta:
        db_table = 'users'
        managed = False
        ordering = ['-id']

    def __str__(self):
        return self.username
    