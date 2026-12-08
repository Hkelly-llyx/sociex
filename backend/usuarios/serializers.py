from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Categoria, Projeto, Usuario


def normalizar_email(valor):
    """Padroniza o e-mail (sem espaços e minúsculo) e impede duplicados com caixa diferente."""
    email = (valor or "").strip().lower()
    if Usuario.objects.filter(email__iexact=email).exists():
        raise serializers.ValidationError("Já existe uma conta com este e-mail.")
    return email

class CadastroUniversitarioSerializer(serializers.ModelSerializer):
    confirmar_senha = serializers.CharField(write_only=True)

    class Meta:
        model = Usuario
        fields = [
            "nome",
            "cidade",
            "instituicao",
            "email",
            "senha",
            "confirmar_senha",
        ]
        extra_kwargs = {
            "senha": {"write_only": True}
        }

    def validate(self, dados):
        if dados["senha"] != dados["confirmar_senha"]:
            raise serializers.ValidationError(
                {"confirmar_senha": "As senhas não coincidem."}
            )
        return dados

    def validate_email(self, valor):
        return normalizar_email(valor)

    def create(self, validated_data):
        validated_data.pop("confirmar_senha")
        validated_data["senha"] = make_password(validated_data["senha"])
        validated_data["tipo"] = "universitario"

        return Usuario.objects.create(**validated_data)


class CadastroEmpresaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Usuario
        fields = [
            "nome_empresa",
            "cnpj",
            "area_atuacao",
            "telefone",
            "email",
            "senha",
        ]
        extra_kwargs = {
            "senha": {"write_only": True},
            "email": {"required": True}
        }

    def validate_email(self, valor):
        return normalizar_email(valor)

    def create(self, validated_data):
        validated_data["senha"] = make_password(validated_data["senha"])
        validated_data["tipo"] = "empresa"

        return Usuario.objects.create(**validated_data)


class CadastroSociedadeSerializer(serializers.ModelSerializer):
    confirmar_senha = serializers.CharField(write_only=True)

    class Meta:
        model = Usuario
        fields = [
            "email",
            "senha",
            "confirmar_senha",
        ]
        extra_kwargs = {
            "senha": {"write_only": True}
        }

    def validate(self, dados):
        if dados["senha"] != dados["confirmar_senha"]:
            raise serializers.ValidationError(
                {"confirmar_senha": "As senhas não coincidem."}
            )
        return dados

    def validate_email(self, valor):
        return normalizar_email(valor)

    def create(self, validated_data):
        validated_data.pop("confirmar_senha")
        validated_data["senha"] = make_password(validated_data["senha"])
        validated_data["tipo"] = "sociedade"

        return Usuario.objects.create(**validated_data)

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = [
            "id",
            "nome",
        ]


class ProjetoSerializer(serializers.ModelSerializer):
    categoria = serializers.PrimaryKeyRelatedField(
        queryset=Categoria.objects.all()
    )

    class Meta:
        model = Projeto
        fields = [
            "id",
            "titulo",
            "descricao",
            "categoria",
            "outra_categoria",
            "problema",
            "envolvidos",
            "medidas_tentadas",
            "recursos",
            "comentario",
            "publico",
            "status",
            "criado_por_id",
            "accepted_by_id",
        ]


class ProjetoDetalhesSerializer(serializers.ModelSerializer):
    categoria = serializers.CharField(source="categoria.nome", read_only=True)

    class Meta:
        model = Projeto
        fields = [
            "id",
            "titulo",
            "descricao",
            "categoria",
            "outra_categoria",
            "problema",
            "envolvidos",
            "medidas_tentadas",
            "recursos",
            "comentario",
            "publico",
            "status",
            "criado_por_id",
            "accepted_by_id",
        ]