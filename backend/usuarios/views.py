from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt

from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
import secrets

from .models import Categoria, Projeto, Usuario
from django.contrib.auth.hashers import check_password
from .serializers import (
    CategoriaSerializer,
    ProjetoSerializer,
    CadastroUniversitarioSerializer,
    CadastroEmpresaSerializer,
    CadastroSociedadeSerializer,
)

# =========================
# ESCOLHA DE PERFIL
# =========================

def perfis(request):

    dados = [
        {
            "chave": "membro_universidade",
            "nome": "Membro da Universidade",
            "pode_adicionar_projeto": False
        },
        {
            "chave": "empresario",
            "nome": "Empresário",
            "pode_adicionar_projeto": True
        },
        {
            "chave": "sociedade_civil",
            "nome": "Sociedade Civil",
            "pode_adicionar_projeto": True
        }
    ]

    return JsonResponse(dados, safe=False)

class LoginView(APIView):

    def post(self, request):

        email = (request.data.get("email") or "").strip()
        senha = request.data.get("senha") or ""
        tipo = (request.data.get("tipo") or "").strip()

        if not email or not senha or not tipo:
            return Response(
                {
                    "erro": "E-mail, senha e tipo são obrigatórios."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        tipos_validos = [
            "universitario",
            "empresa",
            "sociedade"
        ]

        if tipo not in tipos_validos:
            return Response(
                {"erro": "Tipo de usuário inválido."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            usuario = Usuario.objects.get(email__iexact=email)

        except (Usuario.DoesNotExist, Usuario.MultipleObjectsReturned):
            return Response(
                {"erro": "E-mail ou senha inválidos."},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not check_password(senha, usuario.senha):
            return Response(
                {"erro": "E-mail ou senha inválidos."},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if usuario.tipo != tipo:
            return Response(
                {
                    "erro": "Usuário não pertence a este tipo de perfil."
                },
                status=status.HTTP_403_FORBIDDEN
            )

        token = secrets.token_hex(32)
        usuario.token = token
        usuario.save(update_fields=["token"])

        return Response(
        {
            "mensagem": "Login realizado com sucesso!",
            "token": usuario.token,
            "usuario": {
                "id": usuario.id,
                "email": usuario.email,
                "tipo": usuario.tipo,
                "nome": usuario.nome,
                "cidade": usuario.cidade,
                "instituicao": usuario.instituicao,
                "nome_empresa": usuario.nome_empresa,
                "cnpj": usuario.cnpj,
                "area_atuacao": usuario.area_atuacao,
                "telefone": usuario.telefone
            }
        },
        status=status.HTTP_200_OK
    )

# =========================
# CADASTRO
# =========================
class CadastroUniversitarioView(APIView):
    def post(self, request):
        serializer = CadastroUniversitarioSerializer(data=request.data)

        if serializer.is_valid():
            usuario = serializer.save()

            return Response(
                {
                    "mensagem": "Universitário cadastrado com sucesso!",
                    "usuario": {
                        "id": usuario.id,
                        "nome": usuario.nome,
                        "cidade": usuario.cidade,
                        "instituicao": usuario.instituicao,
                        "email": usuario.email,
                        "tipo": usuario.tipo,
                    }
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class CadastroEmpresaView(APIView):
    def post(self, request):
        serializer = CadastroEmpresaSerializer(data=request.data)

        if serializer.is_valid():
            usuario = serializer.save()

            return Response(
                {
                    "mensagem": "Empresa cadastrada com sucesso!",
                    "usuario": {
                        "id": usuario.id,
                        "empresa": usuario.nome_empresa,
                        "cnpj": usuario.cnpj,
                        "area_atuacao": usuario.area_atuacao,
                        "telefone": usuario.telefone,
                        "tipo": usuario.tipo,
                    }
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class CadastroSociedadeView(APIView):
    def post(self, request):
        serializer = CadastroSociedadeSerializer(data=request.data)

        if serializer.is_valid():
            usuario = serializer.save()

            return Response(
                {
                    "mensagem": "Sociedade civil cadastrada com sucesso!",
                    "usuario": {
                        "id": usuario.id,
                        "email": usuario.email,
                        "tipo": usuario.tipo,
                    }
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )




class UsuarioPerfilView(APIView):
    def get(self, request, id):
        try:
            usuario = Usuario.objects.get(id=id)
        except Usuario.DoesNotExist:
            return Response({"erro": "Usuário não encontrado."}, status=404)
        campos = ["id", "email", "tipo", "nome", "cidade", "instituicao", "nome_empresa", "cnpj", "area_atuacao", "telefone"]
        return Response({campo: getattr(usuario, campo) for campo in campos})

    def patch(self, request, id):
        try:
            usuario = Usuario.objects.get(id=id)
        except Usuario.DoesNotExist:
            return Response({"erro": "Usuário não encontrado."}, status=404)
        campos_permitidos = ["email", "nome", "cidade", "instituicao", "nome_empresa", "cnpj", "area_atuacao", "telefone"]
        for campo in campos_permitidos:
            if campo in request.data:
                valor = str(request.data[campo]).strip()
                if campo == "email" and not valor:
                    return Response({"email": "O e-mail não pode ficar vazio."}, status=400)
                setattr(usuario, campo, valor)
        try:
            usuario.save()
        except Exception:
            return Response({"erro": "Não foi possível salvar. Verifique se o e-mail já está em uso."}, status=400)
        return self.get(request, id)

# =========================
# CATEGORIAS
# =========================

class CategoriasView(APIView):

    def get(self, request):
        categorias = Categoria.objects.all()
        serializer = CategoriaSerializer(categorias, many=True)

        return JsonResponse(serializer.data, safe=False)

# =========================
# PROBLEMAS
# =========================

@csrf_exempt
def problems(request):

    # -------------------------
    # GET /problems
    # -------------------------
    if request.method == "GET":

        status_filtro = request.GET.get("status")

        if status_filtro == "em_andamento":
            projetos = Projeto.objects.filter(status="andamento")

        elif status_filtro == "publicado":
            projetos = Projeto.objects.filter(status="publicado")

        elif status_filtro == "concluido":
            projetos = Projeto.objects.filter(status="concluido")

        else:
            projetos = Projeto.objects.all()

        criador = request.GET.get("criado_por_id")
        estudante = request.GET.get("accepted_by_id")
        if criador:
            projetos = projetos.filter(criado_por_id=criador)
        if estudante:
            projetos = projetos.filter(accepted_by_id=estudante)

        serializer = ProjetoSerializer(projetos, many=True)

        return JsonResponse(serializer.data, safe=False)

    # -------------------------
    # POST /problems
    # -------------------------
    if request.method == "POST":

        serializer = ProjetoSerializer(data=json.loads(request.body))

        if serializer.is_valid():

            criador_id = json.loads(request.body).get("criado_por_id")
            if not criador_id or not Usuario.objects.filter(id=criador_id, tipo__in=["empresa", "sociedade"]).exists():
                return JsonResponse({"erro": "Publicador inválido. Entre novamente na conta responsável pela publicação."}, status=400)
            projeto = serializer.save(status="publicado", criado_por_id=criador_id)

            return JsonResponse(
            {
                "mensagem": "Problema publicado com sucesso!",
                "problem": ProjetoSerializer(projeto).data
            },
            status=status.HTTP_201_CREATED
        )

        return JsonResponse(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
)

# =========================
# ACEITAR PROBLEMA
# =========================

@csrf_exempt
def aceitar_problema(request, id):

    if request.method != "PATCH":
        return JsonResponse({
            "erro": "Use o método PATCH."
        }, status=405)

    projeto = get_object_or_404(Projeto, id=id)

    # Só problemas publicados podem ser aceitos
    if projeto.status != "publicado":
        return JsonResponse({
            "erro": "Este problema não está disponível para ser aceito."
        }, status=400)

    try:
        dados = json.loads(request.body or "{}")
    except json.JSONDecodeError:
        return JsonResponse({
            "erro": "O JSON enviado é inválido."
        }, status=400)

    # O estudante precisa informar seu ID
    accepted_by_id = dados.get("accepted_by_id")

    if not accepted_by_id:
        return JsonResponse({
            "erro": "O ID do estudante é obrigatório para aceitar o problema."
        }, status=400)

    # Confere se o ID informado pertence a uma conta de estudante.
    if not Usuario.objects.filter(id=accepted_by_id, tipo="universitario").exists():
        return JsonResponse({"erro": "Apenas uma conta de estudante pode aceitar projetos."}, status=400)

    # Registra quem aceitou
    projeto.accepted_by_id = accepted_by_id

    # Aceitou = passa automaticamente para andamento
    projeto.status = "andamento"

    projeto.save()

    return JsonResponse({
        "mensagem": "Problema aceito com sucesso!",
        "problem": {
            "id": projeto.id,
            "titulo": projeto.titulo,
            "status": projeto.status,
            "accepted_by_id": projeto.accepted_by_id
        }
    })

# =========================
# CONCLUIR PROBLEMA
# =========================

@csrf_exempt
def concluir_problema(request, id):

    if request.method != "PATCH":
        return JsonResponse({
            "erro": "Use o método PATCH."
        }, status=405)

    projeto = get_object_or_404(Projeto, id=id)

    # Só problemas em andamento podem ser concluídos
    if projeto.status != "andamento":
        return JsonResponse({
            "erro": "Apenas problemas em andamento podem ser concluídos."
        }, status=400)

    try:
        dados = json.loads(request.body or "{}")
    except json.JSONDecodeError:
        dados = {}
    usuario_id = dados.get("usuario_id")
    if not usuario_id:
        return JsonResponse({"erro": "O ID da conta é obrigatório para concluir."}, status=400)
    try:
        usuario_id = int(usuario_id)
    except (TypeError, ValueError):
        return JsonResponse({"erro": "ID de conta inválido."}, status=400)
    if usuario_id not in [projeto.criado_por_id, projeto.accepted_by_id]:
        return JsonResponse({"erro": "Esta conta não participa deste projeto."}, status=403)

    projeto.status = "concluido"
    projeto.save()

    return JsonResponse({
        "mensagem": "Problema concluído com sucesso!",
        "problem": {
            "id": projeto.id,
            "titulo": projeto.titulo,
            "status": projeto.status
        }
    })
# =========================
# VISUALIZAR PROBLEMA
# =========================

def projeto_detalhes(request, id):

    projeto = get_object_or_404(Projeto, id=id)

    dados = {
        "id": projeto.id,
        "titulo": projeto.titulo,
        "descricao": projeto.descricao,

        "resumo_questionario": {
            "setor": projeto.categoria.nome,
            "outra_categoria": projeto.outra_categoria,
            "problema": projeto.problema,
            "envolvidos": projeto.envolvidos,
            "medidas_tentadas": projeto.medidas_tentadas,
            "recursos": projeto.recursos,
            "comentario": projeto.comentario,
            "is_public": projeto.publico,
        },

        "status": projeto.status,
        "criado_por_id": projeto.criado_por_id,
        "accepted_by_id": projeto.accepted_by_id,
    }

    return JsonResponse(dados)
    # =========================
# BUSCAR PROBLEMAS
# =========================

def buscar_projetos(request):

    titulo = request.GET.get("titulo", "")

    projetos = Projeto.objects.filter(
        titulo__icontains=titulo
    )

    dados = []

    for projeto in projetos:
        dados.append({
            "id": projeto.id,
            "titulo": projeto.titulo,
            "descricao": projeto.descricao,
            "categoria": projeto.categoria.nome,
            "status": projeto.status,
            "criado_por_id": projeto.criado_por_id,
            "accepted_by_id": projeto.accepted_by_id,
        })

    return JsonResponse(dados, safe=False)