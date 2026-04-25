from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=255)
    title = models.CharField(max_length=500, blank=True)
    company = models.CharField(max_length=255, blank=True)
    location = models.CharField(max_length=255, blank=True)
    linkedin_url = models.URLField(blank=True)
    summary = models.TextField(blank=True)
    skills = models.JSONField(default=list, blank=True)
    career_path = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    embedding_id = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.title}"


class SearchQuery(models.Model):
    query = models.CharField(max_length=500)
    query_type = models.CharField(max_length=50, default='name_company')  # name_company, semantic, chat
    results_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.query


class Resume(models.Model):
    file = models.FileField(upload_to='resumes/')
    extracted_text = models.TextField(blank=True)
    skills = models.JSONField(default=list, blank=True)
    embedding_id = models.CharField(max_length=255, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Resume {self.id}"


class ChatMessage(models.Model):
    role = models.CharField(max_length=20)  # user, assistant
    content = models.TextField()
    session_id = models.CharField(max_length=255, default='default')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

