from django.urls import path
from . import views

urlpatterns = [
    # Escolha de perfil
    path('perfis/', views.perfis, name='perfis'),

    # cadastro 
    path(
        'cadastro/universitario/',
         views.CadastroUniversitarioView.as_view(),
        name='cadastro_universitario'
    ),
    
    path(
        'cadastro/empresa/',
        views.CadastroEmpresaView.as_view(),
        name='cadastro_empresa'
    ),
    
    path(
        'cadastro/sociedade/',
        views.CadastroSociedadeView.as_view(),
        name='cadastro_sociedade'
    ),

    # Login
    path(
        "login/",
        views.LoginView.as_view(),
        name="login"
    ),

    path('usuarios/<int:id>/', views.UsuarioPerfilView.as_view(), name='usuario_perfil'),

    # Categorias
    path('categorias/', views.CategoriasView.as_view(), name='categorias'),

    # Problemas
    path('problems', views.problems, name='problems'),

    # Aceitar problema — estudante
    path(
        'problems/<int:id>/accept',
        views.aceitar_problema,
        name='aceitar_problema'
    ),

    # Concluir problema — publicador
    path(
        'problems/<int:id>/complete',
        views.concluir_problema,
        name='concluir_problema'
    ),

    # Visualizar detalhes
    path(
        'problems/<int:id>',
        views.projeto_detalhes,
        name='projeto_detalhes'
    ),

    # Buscar problemas
    path(
        'problems/buscar',
        views.buscar_projetos,
        name='buscar_projetos'
    ),

]