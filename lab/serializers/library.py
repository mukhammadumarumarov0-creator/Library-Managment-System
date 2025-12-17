from rest_framework import serializers
from lab.models import Book

from rest_framework import serializers

class BookSerializer(serializers.ModelSerializer):
   file = serializers.FileField(required=False,write_only=True)
   class Meta:
        model = Book
        fields = [ 'title', 'page', 'author', 'description', 'language', 'file']
