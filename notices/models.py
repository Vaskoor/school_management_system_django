from django.db import models
from django.utils import timezone


class Notice(models.Model):
    AUDIENCES = [("all", "Everyone"), ("students", "Students"), ("teachers", "Teachers"), ("parents", "Parents")]
    title = models.CharField(max_length=200)
    body = models.TextField()
    audience = models.CharField(max_length=10, choices=AUDIENCES, default="all")
    published_at = models.DateTimeField(default=timezone.now)
    expires_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-published_at"]

    def __str__(self):
        return self.title

    @property
    def is_live(self):
        return self.expires_at is None or self.expires_at > timezone.now()
