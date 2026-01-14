from django.db import models

# Create your models here.
class Topic(models.Model):
    """um assunto sobre o qual o usuario esta aprendendo"""
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """retorna uma representacao em string do modelo"""
        return self.text
    
class Entr(models.Model):
    """um assunto especifico aprendido pelo usuario sobre um topico"""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name_plural = 'entries' 
    def __str__(self):
        """retorna uma representacao em string do modelo"""
        return self.text[:50] + "..." if len(self.text) > 50 else self.text
