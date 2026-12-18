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

class UserGame(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, primary_key=True)
    game_id = models.IntegerField()

    class Meta:
        db_table = 'users_games'
        managed = False
        unique_together = ('user', 'game_id')

    def __str__(self):
        return f"{self.user.username} - Game {self.game_id}"

class UserChannel(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, primary_key=True)
    channel_id = models.IntegerField()

    class Meta:
        db_table = 'users_channels'
        managed = False
        unique_together = ('user', 'channel_id')

    def __str__(self):
        return f"{self.user.username} - Game {self.channel_id}"