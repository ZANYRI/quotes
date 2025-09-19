import re
from django.db import models
import uuid
from django.core.exceptions import ValidationError

class Source(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=50, unique=True)
    type = models.CharField(max_length=50, choices=[("book", "Книга"), ("movie", "Фильм"), ("serial", "Сериал"), ("news", "Новости"), ("article", "Статья")])
    
    def __str__(self):
        return f"{self.name} | {self.type}"


class Quote(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    text = models.TextField(unique=True)
    source = models.ForeignKey(Source, on_delete=models.CASCADE, related_name="quotes")
    weight = models.PositiveIntegerField(default=1)
    likes = models.PositiveIntegerField(default=0)
    dislikes = models.PositiveIntegerField(default=0)
    views = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.text} | {self.source}"

    def clean(self):

        if self.source.quotes.exclude(pk=self.pk).count() >= 3:
          raise ValidationError("Превышение цитат для источника!")

        text = re.sub(r"\s+", " ", self.text.lower().strip())

        for q in Quote.objects.exclude(pk=self.pk):
            text_q = re.sub(r"\s+", " ", q.text.lower().strip())
            if text == text_q:
                raise ValidationError("Такая цитата уже существует!")