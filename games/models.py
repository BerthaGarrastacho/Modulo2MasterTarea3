from django.db import models

class Game(models.Model):
    name = models.CharField(max_length=150)
    genre = models.CharField(max_length=150, null=True, blank=True)

    class Meta:
        db_table = 'games'
        managed = False
        ordering = ['id']

    def __str__(self):
        return self.name