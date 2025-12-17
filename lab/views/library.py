from lab.models import Book
from lab.permissions import IsSuperUser
from lab.serializers import BookSerializer

from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import IsAdminUser
from rest_framework.generics import RetrieveUpdateDestroyAPIView,RetrieveAPIView,ListAPIView,CreateAPIView
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from drf_spectacular.utils import extend_schema

@extend_schema(tags=["Book"])
class BookDeleteUpdateAPIView(RetrieveUpdateDestroyAPIView):
    queryset=Book.objects.all()
    permission_classes = [IsAdminUser,IsSuperUser]
    serializer_class = BookSerializer


@extend_schema(tags=["Book"])
class GetAllBooksAPIView(ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['language']
    search_fields = ['title', 'author']


@extend_schema(tags=["Book"])
class GetBookAPIView(RetrieveAPIView):
    queryset=Book.objects.all()
    serializer_class = BookSerializer


@extend_schema(
    tags=["Book"],
    request={"multipart/form-data": BookSerializer})

class CreateBookAPIView(CreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAdminUser, IsSuperUser]
    parser_classes = [MultiPartParser, FormParser]






