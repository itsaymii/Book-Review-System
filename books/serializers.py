from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'rating', 'is_featured']
        # Optional: Add custom validation rules if needed
        extra_kwargs = {
            'rating': {'min_value': 0.0, 'max_value': 5.0},
        }