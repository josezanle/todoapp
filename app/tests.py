# notes/tests/test_notes.py
import pytest
from django.contrib.auth.models import User
from notes.models import Note

@pytest.mark.django_db
def test_note_creation():
    user = User.objects.create_user(username='joze', password='secure')
    note = Note.objects.create(title='Test', content='Contenido', owner=user)
    assert note.owner.username == 'joze'
    assert note.title == 'Test'

@pytest.mark.django_db
def test_soft_delete():
    user = User.objects.create_user(username='joze', password='secure')
    note = Note.objects.create(title='Soft', content='Delete', owner=user)
    note.is_deleted = True
    note.save()
    assert Note.objects.filter(owner=user, is_deleted=False).count() == 0

