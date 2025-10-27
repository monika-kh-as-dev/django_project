from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Author
from .serializers import AuthorSerializer
from .utils import standard_response, log_action

class AuthorListCreateAPIView(APIView):
    """
    GET: List all authors
    POST: Create a new author
    """
    def get(self, request):
        authors = Author.objects.all()
        serializer = AuthorSerializer(authors, many=True)
        log_action("Fetched authors list", authors)
        return Response(standard_response("success", "Author list fetched", serializer.data))

    def post(self, request):
        serializer = AuthorSerializer(data=request.data)
        if serializer.is_valid():
            author = serializer.save()
            log_action("Created author", author)
            return Response(standard_response("success", "Author created", serializer.data), status=status.HTTP_201_CREATED)
        return Response(standard_response("error", "Author creation failed", serializer.errors), status=status.HTTP_400_BAD_REQUEST)


class AuthorRetrieveUpdateDestroyAPIView(APIView):
    """
    GET: Retrieve an author
    PUT: Update an author
    DELETE: Delete an author
    """
    def get_object(self, pk):
        try:
            return Author.objects.get(pk=pk)
        except Author.DoesNotExist:
            return None

    def get(self, request, pk):
        author = self.get_object(pk)
        if not author:
            return Response(standard_response("error", "Author not found"), status=status.HTTP_404_NOT_FOUND)
        serializer = AuthorSerializer(author)
        return Response(standard_response("success", "Author retrieved", serializer.data))

    def put(self, request, pk):
        author = self.get_object(pk)
        if not author:
            return Response(standard_response("error", "Author not found"), status=status.HTTP_404_NOT_FOUND)
        serializer = AuthorSerializer(author, data=request.data)
        if serializer.is_valid():
            serializer.save()
            log_action("Updated author", author)
            return Response(standard_response("success", "Author updated", serializer.data))
        return Response(standard_response("error", "Update failed", serializer.errors), status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        author = self.get_object(pk)
        if not author:
            return Response(standard_response("error", "Author not found"), status=status.HTTP_404_NOT_FOUND)
        author.delete()
        log_action("Deleted author", pk)
        return Response(standard_response("success", "Author deleted"))
