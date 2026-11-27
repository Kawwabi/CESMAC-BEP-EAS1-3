from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Usuario
from .serializers import UsuarioSerializer


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def lista_usuarios(request):
    """Retorna os dados dos usuários (equivalente ao Passo 2 da 3a EA)."""
    dados = [
        {"nome": "Carlos", "email": "carlos@email.com"},
        {"nome": "João", "email": "joao@email.com"},
    ]
    return Response({"usuarios": dados})