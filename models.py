from django.db import models

from submission.models import Article
from core.models import File


class Coversheet(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    file = models.ForeignKey(File, on_delete=models.CASCADE)