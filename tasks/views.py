from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import Task
from .serializers import TaskSerializer, UserSerializer
from .permissions import IsOwner


class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [AllowAny]


class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    filterset_fields = ['completed']

    def get_queryset(self):
        # ✅ Fix for Swagger schema generation
        if getattr(self, 'swagger_fake_view', False):
            return Task.objects.none()

        return Task.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsOwner]

    def get_queryset(self):
        # ✅ Fix for Swagger schema generation
        if getattr(self, 'swagger_fake_view', False):
            return Task.objects.none()

        return Task.objects.filter(user=self.request.user)