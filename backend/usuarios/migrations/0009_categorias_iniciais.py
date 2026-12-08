from django.db import migrations
def criar_categorias(apps, schema_editor):
    Categoria = apps.get_model('usuarios', 'Categoria')
    for nome in ['Educação', 'Saúde', 'Agropecuária', 'Turismo e Cultura', 'Tecnologia']:
        Categoria.objects.get_or_create(nome=nome)
class Migration(migrations.Migration):
    dependencies = [('usuarios', '0008_projeto_criado_por_id')]
    operations = [migrations.RunPython(criar_categorias, migrations.RunPython.noop)]
