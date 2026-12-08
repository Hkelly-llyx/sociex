from django.db import migrations, models
class Migration(migrations.Migration):
    dependencies = [('usuarios', '0007_usuario_token')]
    operations = [migrations.AddField(model_name='projeto', name='criado_por_id', field=models.IntegerField(blank=True, null=True))]
