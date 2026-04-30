from django.db import models

class Cafe(models.Model):
    name = models.CharField(max_length=200)       # 카페 이름
    signature_menu = models.CharField(max_length=200) # 시그니처 메뉴
    description = models.TextField()               # 카페 특징 및 후기
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Review(models.Model): # 기존 Comment 역할
    cafe = models.ForeignKey(Cafe, on_delete=models.CASCADE, related_name='reviews')
    author = models.CharField(max_length=50)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
