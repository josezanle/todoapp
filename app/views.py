from rest_framework.permissions import IsAdminUser
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Note
from .serializers import NoteSerializer
from .permissions import IsOwner

class NoteViewSet(viewsets.ModelViewSet):
    serializer_class = NoteSerializer
    permission_classes = [IsOwner]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Note.objects.filter(is_deleted=False)
        return Note.objects.filter(owner=user, is_deleted=False)
        
    def perform_create(self, serializer):
            serializer.save(owner=self.request.user)

    def destroy(self, request, *args, **kwargs):  # ← override quirúrgico
        note = self.get_object()
        note.is_deleted = True
        note.save()
        return Response(status=204)

    @action(detail=False, methods=['get'], permission_classes=[IsAdminUser])
    def all(self, request):
        notes = Note.objects.all()
        serializer = self.get_serializer(notes, many=True)
        return Response(serializer.data)

    # POST /notes/<id>/restore/
    @action(detail=True, methods=['post'], permission_classes=[IsOwner])
    def restore(self, request, pk=None):
        note = self.get_object()
        note.is_deleted = False
        note.save()
        return Response({'status': 'restaurada'})


# class NoteViewSet(viewsets.ModelViewSet):
#     # 1. Configuración base
#     serializer_class = NoteSerializer
#     permission_classes = [IsOwner]

#     # 2. Queryset dinámico
#     def get_queryset(self):
#         ...

#     # 3. Hooks de creación/modificación
#     def perform_create(self, serializer):
#         ...

#     def perform_update(self, serializer):
#         ...

#     # 4. Override quirúrgico de eliminación
#     def destroy(self, request, *args, **kwargs):
#         ...

#     # 5. Endpoints custom (@action)
#     @action(detail=True, methods=['post'], permission_classes=[IsOwner])
#     def restore(self, request, pk=None):