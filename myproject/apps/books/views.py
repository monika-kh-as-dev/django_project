from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Book
from .serializers import BookSerializer
from .utils import standard_response, log_action

class BookListCreateAPIView(APIView):
    def get(self, request):
        books = Book.objects.select_related('author').all()
        serializer = BookSerializer(books, many=True)
        log_action("Fetched books list", books)
        return Response(standard_response("success", "Book list fetched", serializer.data))

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            book = serializer.save()
            log_action("Created book", book)
            return Response(standard_response("success", "Book created", serializer.data), status=status.HTTP_201_CREATED)
        return Response(standard_response("error", "Book creation failed", serializer.errors), status=status.HTTP_400_BAD_REQUEST)


class BookRetrieveUpdateDestroyAPIView(APIView):
    def get_object(self, pk):
        try:
            return Book.objects.get(pk=pk)
        except Book.DoesNotExist:
            return None

    def get(self, request, pk):
        book = self.get_object(pk)
        if not book:
            return Response(standard_response("error", "Book not found"), status=status.HTTP_404_NOT_FOUND)
        serializer = BookSerializer(book)
        return Response(standard_response("success", "Book retrieved", serializer.data))

    def put(self, request, pk):
        book = self.get_object(pk)
        if not book:
            return Response(standard_response("error", "Book not found"), status=status.HTTP_404_NOT_FOUND)
        serializer = BookSerializer(book, data=request.data)
        if serializer.is_valid():
            serializer.save()
            log_action("Updated book", book)
            return Response(standard_response("success", "Book updated", serializer.data))
        return Response(standard_response("error", "Update failed", serializer.errors), status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        book = self.get_object(pk)
        if not book:
            return Response(standard_response("error", "Book not found"), status=status.HTTP_404_NOT_FOUND)
        book.delete()
        log_action("Deleted book", pk)
        return Response(standard_response("success", "Book deleted"))
