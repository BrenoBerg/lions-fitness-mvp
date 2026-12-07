# Lions Fitness MVP

Sistema web acadêmico para consulta de ficha de treino e registro de cargas da **Lions Fitness**. O projeto transforma o protótipo visual de três telas em uma aplicação funcional, responsiva e testada.

> Todos os nomes e dados incluídos na demonstração são fictícios.

## Fluxo implementado

1. **Menu inicial** — apresenta o perfil do aluno e o acesso à ficha ativa.
2. **Ficha de treino** — exibe o exercício, séries, repetições, carga recomendada e um formulário validado para registrar a carga utilizada.
3. **Confirmação** — informa o sucesso da operação, mostra os dados gravados e permite voltar ao treino ou ao menu.

O cenário demonstrativo usa **João Exemplo**, a ficha **Treino A — Membros Superiores**, o exercício **Supino reto**, 3 séries de 12 repetições, carga recomendada de 20 kg e carga inicial sugerida de 22 kg.

## Tecnologias

- Python 3.12+
- Django 6.0
- SQLite
- HTML5 e CSS3 responsivo
- Django TestCase
- GitHub Actions

## Estrutura principal

```text
lions-fitness-mvp/
├── .github/workflows/ci.yml
├── config/                 # Configuração e rotas do projeto
├── treinos/
│   ├── migrations/         # Esquema e dados fictícios de demonstração
│   ├── static/             # Estilos responsivos
│   ├── templates/          # As três telas do MVP
│   ├── forms.py            # Formulário e validação da carga
│   ├── models.py           # Aluno, ficha, exercício, item e registro
│   ├── tests.py            # Testes automatizados do fluxo
│   ├── urls.py
│   └── views.py
├── manage.py
└── requirements.txt
```

## Executar localmente

```bash
git clone https://github.com/BrenoBerg/lions-fitness-mvp.git
cd lions-fitness-mvp
python -m venv .venv
```

Ative o ambiente virtual:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux/macOS
source .venv/bin/activate
```

Instale e execute:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Abra `http://127.0.0.1:8000/`.

## Testes e verificações

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test --verbosity 2
```

O workflow em `.github/workflows/ci.yml` repete essas verificações automaticamente em pushes e pull requests para a branch `main`.

## Dados e regras do MVP

O banco é criado localmente com SQLite e não deve ser versionado. A migração de demonstração cria uma ficha fictícia para permitir que o projeto funcione logo após `migrate`.

A carga utilizada:

- é obrigatória;
- aceita incrementos de 0,5 kg;
- deve estar entre 0,5 kg e 500 kg;
- é persistida no banco somente após validação;
- gera uma tela de confirmação com exercício, carga, data e aluno.

## Acessibilidade

- HTML semântico e hierarquia de títulos;
- link “Pular para o conteúdo”;
- foco visível para teclado;
- rótulo, ajuda e região de erro associados ao campo;
- mensagem de sucesso com texto e símbolo, sem depender apenas de cor;
- contraste adequado e alvos de interação amplos;
- layout adaptado a telas pequenas;
- respeito à preferência de redução de movimento.

## Segurança e privacidade

- proteção CSRF nos formulários;
- consultas com ORM do Django;
- cookies de sessão e CSRF configurados como `HttpOnly`;
- bloqueio de incorporação por `X-Frame-Options: DENY`;
- `X-Content-Type-Options: nosniff`;
- segredos e banco local excluídos pelo `.gitignore`;
- somente dados fictícios na demonstração.

Para produção, defina `DJANGO_SECRET_KEY`, desative `DJANGO_DEBUG`, configure `DJANGO_ALLOWED_HOSTS`, use HTTPS e adote um banco e processo de implantação apropriados.

## Versionamento sugerido

Os commits iniciais foram separados por intenção:

1. `chore: cria estrutura inicial do projeto Django`
2. `feat: implementa fluxo funcional das tres telas do MVP`
3. `test: adiciona testes automatizados e integracao continua`

## Escopo futuro

Autenticação real, perfis de professor/administrador, cadastro completo de fichas, histórico detalhado de evolução e relatórios ficam fora deste primeiro MVP.
