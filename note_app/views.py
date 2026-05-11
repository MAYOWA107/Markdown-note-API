import markdown
from django.shortcuts import get_object_or_404
from .serializer import NoteSerializer
from .models import Note
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.core.cache import cache
from .service import checker


@api_view(["POST"])
def create_note(request):
    serializer = NoteSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors)


@api_view(["GET"])
def list_notes(request):
    notes = Note.objects.all()

    print(notes)

    serializer = NoteSerializer(notes, many=True)
    return Response(serializer.data, status=200)


@api_view(["PUT"])
def update_note(request, id):
    note = get_object_or_404(Note, id=id)

    serializer = NoteSerializer(note, data=request.data, partial=True)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=200)
    return Response(serializer.errors, status=400)


@api_view(["DELETE"])
def delete_note(request, id):
    note = get_object_or_404(Note, id=id)

    note.delete()

    return Response({"message": "Note deleted successfully."})


@api_view(["GET"])
def note_html(request, id):
    note = get_object_or_404(Note, id=id)

    content_md = markdown.markdown(note.content)

    return Response({"title": note.title, "content": content_md}, status=200)


@api_view(["GET"])
def grammar_checker(request, id):
    note = get_object_or_404(Note, id=id)
    language = "auto"

    cache_key = f"{note.content}-{note.id}-{note.updated_at}".lower()

    cached_data = cache.get(cache_key)

    if cached_data:
        print("cache hit")
        return Response(cached_data)

    print("cache miss")
    data = checker(cache_key, language)
    if data is None:
        return Response({"error": "Failed to fetch to retrieve data"}, status=500)
    cache.set(cache_key, data, timeout=60 * 60 * 24)

    return Response(data)
