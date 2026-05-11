from django.urls import path
from . import views

urlpatterns = [
    path("create_note/", views.create_note, name="create_note"),
    path("notes", views.list_notes, name="notes"),
    path("update_note/<int:id>/", views.update_note, name="update_note"),
    path("delete_note/<int:id>", views.delete_note, name="delete_note"),
    path("note/<int:id>/render", views.note_html, name="note_markdown"),
    path("note/<int:id>/checker/", views.grammar_checker, name="checker"),
]
