from django.db import models

class Channel(models.Model):
    name = models.CharField(max_length=150)

    class Meta:
        db_table = 'channels'
        managed = False
        ordering = ['id']

    def __str__(self):
        return self.name