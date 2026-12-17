from django.db import models

class User(models.Model):
    username = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    age= models.PositiveIntegerField(null=True, blank=True)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    def __str__(self):
        return self.username
    class Meta:
        ordering = ['-created_at']

    

    # @classmethod
    # def create_demo_users(cls):
    #     if cls.objects.count()<1:
    #         cls.objects.create(username="alice",
    #                            email="alice@example.com",
    #                            age=25)
    #         cls.objects.create(username="Bob",
    #                            email="bob@example.com",
    #                            age=30)
            
