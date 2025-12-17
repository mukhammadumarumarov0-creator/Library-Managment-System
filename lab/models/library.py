from django.db import models
from django.core.validators import FileExtensionValidator

languages=RUSSIAN,ENGLISH,UZBEK,OTHER = ("russian" , "english" , "uzbek", "other")
class Book(models.Model):
    language_choice = (
        (RUSSIAN,RUSSIAN),
        (ENGLISH,ENGLISH),
        (UZBEK,UZBEK),
        (OTHER,OTHER)
    )
    title=models.CharField(max_length=100)
    page=models.PositiveBigIntegerField()
    author=models.CharField(max_length=100)
    description=models.TextField(null=True,blank=True)
    language=models.CharField(max_length=15,choices=language_choice,default=RUSSIAN)
    file=models.FileField(upload_to="media/books/",validators=[FileExtensionValidator(allowed_extensions=["pdf"])],null=True,blank=True) 

    def __str__(self):
        return self.title
    
    

