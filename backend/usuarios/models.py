from django.db import models


class Usuario(models.Model):

    TIPO_USUARIO = [
        ("universitario", "Universitário"),
        ("empresa", "Empresa"),
        ("sociedade", "Sociedade civil"),
    ]

    email = models.EmailField(unique=True)

    senha = models.CharField(max_length=255)

    token = models.CharField(
        max_length=64,
        unique=True,
        null=True,
        blank=True
    )

    tipo = models.CharField(
        max_length=20,
        choices=TIPO_USUARIO
    )

    nome = models.CharField(
        max_length=150,
        blank=True
    )

    cidade = models.CharField(
        max_length=100,
        blank=True
    )

    instituicao = models.CharField(
        max_length=150,
        blank=True
    )

    nome_empresa = models.CharField(
        max_length=150,
        blank=True
    )

    cnpj = models.CharField(
        max_length=18,
        blank=True
    )

    area_atuacao = models.CharField(
        max_length=150,
        blank=True
    )

    telefone = models.CharField(
        max_length=20,
        blank=True
    )

    def __str__(self):
        return self.email


class Categoria(models.Model):
    nome = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.nome


class Projeto(models.Model):
    STATUS_CHOICES = [
        ("publicado", "Publicado"),
        ("andamento", "Em andamento"),
        ("concluido", "Concluído"),
    ]

    titulo = models.CharField(
        max_length=200
    )

    descricao = models.TextField()

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.CASCADE,
        related_name="projetos"
    )

    # Pergunta 2
    outra_categoria = models.CharField(
        max_length=200,
        blank=True,
        default=""
    )

    # Pergunta 3
    problema = models.TextField()

    # Pergunta 4
    envolvidos = models.TextField()

    # Pergunta 5
    medidas_tentadas = models.TextField(
        blank=True,
        default=""
    )

    # Pergunta 6
    recursos = models.TextField()

    # Pergunta 7
    comentario = models.TextField(
        blank=True,
        default=""
    )

    # Pergunta 8
    publico = models.BooleanField(
        default=False
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="publicado"
    )

    criado_por_id = models.IntegerField(
        null=True,
        blank=True
    )

    accepted_by_id = models.IntegerField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.titulo