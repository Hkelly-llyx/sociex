# SOCIEX Mobile — Ionic + Angular + Django REST

Projeto inicial do aplicativo móvel SOCIEX, preparado a partir dos arquivos React/Vite e Django enviados. A identidade visual preserva o vinho `#5E0D2F`, creme `#FDF2CE` e laranja `#F58220`.

## O que já está implementado

- Escolha de perfil: estudante, empresa/empreendedor e sociedade civil.
- Cadastro e login conectados aos endpoints Django existentes.
- Painel inicial adaptado para celular.
- Listagem de projetos disponíveis para estudantes.
- Publicação de projetos para empresa e sociedade civil.
- Tela **Meus projetos publicados** para quem criou o projeto.
- Tela **Meus projetos aceitos** para o estudante que aceitou.
- Detalhes, busca, filtros por status, aceitar e concluir projeto.
- Persistência da sessão local no aparelho.
- Ajuste do backend para gravar o ID de quem publicou cada projeto e permitir a separação dos projetos por conta.
- Categorias iniciais incluídas por migração.
- CORS para desenvolvimento e teste em rede local.

> Importante: o projeto é uma base funcional de integração, mas precisa ser instalado e testado no computador/rede da apresentação. Não foi possível executar `npm install`/compilação nesta sessão sem acesso ao registro de pacotes. Por isso, não considere o APK pronto ainda.

---

## 1. Preparar o Django

Abra o terminal na pasta `backend`:

```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

Instale as dependências e prepare o banco:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

O servidor deve permanecer aberto durante os testes. A API ficará em `http://127.0.0.1:8000` no computador.

### Atenção ao endereço do celular

O celular físico NÃO deve usar `localhost`, porque `localhost` no celular aponta para o próprio celular.

1. Conecte computador e celular à mesma rede Wi-Fi.
2. No Windows, abra o Prompt e execute `ipconfig`.
3. Copie o endereço IPv4 do Wi-Fi, por exemplo `192.168.0.15`.
4. Abra `src/environments/environment.ts` e altere:

```ts
export const environment = {
  production: false,
  apiUrl: 'http://192.168.0.15:8000'
};
```

Use o IP real do seu computador. Se o firewall perguntar, permita o Python na rede privada. O Django precisa continuar rodando com `0.0.0.0:8000`.

Para o emulador Android padrão, normalmente o endereço do computador é `http://10.0.2.2:8000`.

## 2. Preparar o Ionic + Angular

Abra outro terminal na pasta principal `SOCIEX-Mobile`:

```bash
npm install
npm install -g @ionic/cli
ionic serve
```

O navegador abrirá o aplicativo. Para verificar a integração, primeiro inicie o Django e depois o Ionic.

## 3. Rodar no Android

Depois de validar no navegador:

```bash
npm run build
npx cap add android
npx cap sync android
npx cap open android
```

No Android Studio, aguarde a sincronização e execute em um aparelho conectado.

Se estiver usando HTTP (sem HTTPS) na rede local, confira `android/app/src/main/AndroidManifest.xml` e, dentro da tag `<application>`, adicione `android:usesCleartextTraffic="true"` para permitir HTTP durante o teste. Use isso somente no protótipo; em produção use HTTPS.

Depois de qualquer alteração no código web:

```bash
npm run build
npx cap sync android
```

## 4. Teste obrigatório com duas contas

Faça o teste com o Django ligado e o celular conectado à mesma rede:

1. Crie uma conta do tipo **Empresa/Empreendedor** com um e-mail.
2. Entre nessa conta e publique um projeto com título fácil de reconhecer.
3. Saia da conta.
4. Crie uma conta **Estudante** com outro e-mail.
5. Entre como estudante e abra **Explorar**.
6. Confirme que o projeto publicado aparece e aceite-o.
7. Abra **Meus projetos aceitos** e confirme que ele aparece como **Em andamento**.
8. Saia e entre novamente como empreendedor.
9. Abra **Meus projetos publicados** e confirme que o mesmo projeto aparece como **Em andamento**.
10. Teste a conclusão e confira o status atualizado nas duas contas.

O mesmo fluxo de publicação também está habilitado para Sociedade Civil.

## 5. Estrutura

- `src/app/app.component.*`: telas e navegação mobile.
- `src/app/services/api.service.ts`: comunicação HTTP com o Django.
- `src/environments/environment.ts`: endereço da API.
- `src/assets/`: imagens e logos originais do SOCIEX.
- `backend/`: projeto Django e migrações atualizadas.

## Observações técnicas importantes

- A API original utiliza autenticação própria por token, mas as views não aplicam autenticação obrigatória em todos os endpoints. Para facilitar o protótipo, este app mantém o ID da conta logada e envia o ID nas operações de publicação/aceite/conclusão. Isso atende ao fluxo de demonstração, mas não substitui autenticação e autorização seguras para produção.
- O CORS está aberto (`*`) e `ALLOWED_HOSTS` permite qualquer host para facilitar testes locais. Restrinja ambos antes de publicar na internet.
- As migrações `0008` e `0009` adicionam o publicador do projeto e categorias iniciais. Faça backup do banco antes de aplicar em uma instalação que já tenha dados importantes.
- Se o banco antigo já tiver categorias, a migração evita duplicar nomes iguais.
- Os registros de projetos antigos ficam com `criado_por_id` vazio, pois o backend anterior não guardava o publicador. Projetos novos já serão associados à conta que os criou.


---

## 6. Correção incluída nesta versão

O formulário agora mantém `confirmar_senha` no envio para estudantes e sociedade civil. Antes, o Ionic removia esse campo para todos os perfis, mas os serializers Django exigem esse campo nesses dois cadastros. Para empresa, o campo continua sendo removido porque o serializer atual de empresa não o recebe.

## 7. Preparação para hospedagem (Render + PostgreSQL)

Foi adicionado `render.yaml` para criar:
- API Django com Gunicorn;
- PostgreSQL gerenciado;
- aplicação web Ionic/Angular publicada como site estático;
- migrações executadas no deploy.

**A hospedagem ainda não está ativa.** Você precisa entrar/criar uma conta no Render e fazer o deploy do repositório ou importar este projeto. O arquivo `render.yaml` é a configuração inicial (Blueprint).

Depois que o Render criar os serviços:
1. Copie o endereço HTTPS do serviço `sociex-api`.
2. Abra `src/environments/environment.prod.ts` e substitua `https://COLOQUE-A-URL-DA-SUA-API.onrender.com` pelo endereço real da API.
3. No serviço `sociex-app`, configure `CORS_ALLOWED_ORIGINS` com a URL HTTPS real do site, sem barra no final.
4. Faça novo deploy do frontend.
5. Teste cadastro, login, publicação, aceite e conclusão usando duas contas e dois celulares/redes diferentes.

O banco PostgreSQL será compartilhado entre os usuários do aplicativo. Não use o SQLite local para a versão hospedada. **A configuração do Blueprint usa uma instância PostgreSQL paga (`basic-256mb`) para que o banco não expire.** O plano gratuito do Render Postgres expira após 30 dias e não é adequado para manter os dados do projeto. Consulte as limitações oficiais: https://render.com/docs/free.

## 8. APK Android

O projeto mantém Capacitor configurado. Depois que a URL HTTPS pública da API estiver definida e o frontend tiver sido testado:
```bash
npm install
npm run build
npx cap add android
npx cap sync android
npx cap open android
```
No Android Studio, gere o APK em **Build > Build Bundle(s) / APK(s) > Build APK(s)**. O APK final precisa ser gerado depois de configurar a URL real da API; caso contrário, o aplicativo instalado não saberá para qual servidor enviar cadastro e login.

## 9. Limite importante antes de disponibilizar publicamente

Esta versão prepara hospedagem, banco e HTTPS, mas o backend original ainda usa operações identificadas por IDs enviados pelo aplicativo e não valida o token de sessão em todas as rotas. Isso é insuficiente para dados reais em uma plataforma aberta à internet. Antes de usar com usuários reais, é necessário concluir a proteção das rotas e a autorização por usuário. O deploy deve ser tratado como ambiente de teste acadêmico até essa etapa.
