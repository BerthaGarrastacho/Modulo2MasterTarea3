from django.db import models

class GameGenre(models.Model):
    name = models.CharField(max_length=150)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Game(models.Model):
    name = models.CharField(max_length=150)
    genre = models.ForeignKey(
        GameGenre,
        on_delete=models.CASCADE,
        related_name='games',
    )
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name