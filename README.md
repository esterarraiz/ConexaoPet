# 🐾 Conexão Pet

![Status](https://img.shields.io/badge/Status-Em_Desenvolvimento-yellow)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-5.0-green)
![Supabase](https://img.shields.io/badge/Database-Supabase-emerald)

> **Dê um lar para um pet:** Transforme a vida de um animal e ganhe um amigo para sempre.

O **Conexão Pet** é uma plataforma web desenvolvida para facilitar a adoção de animais. O grande diferencial do projeto é o sistema **Pet Ideal**, um algoritmo de *match* que cruza o perfil do adotante com as características dos pets cadastrados para sugerir a melhor compatibilidade possível.

---

## 🚀 Funcionalidades

- **🐶 Cadastro de Pets:** Usuários e ONGs podem cadastrar animais disponíveis para adoção com fotos e detalhes.
- **🔍 Busca de Pets:** Catálogo de animais disponíveis filtrados por localização.
- **✨ Quiz "Pet Ideal":** Um formulário interativo que calcula a porcentagem de compatibilidade entre o usuário e o animal.
- **📱 Interface Responsiva:** Design amigável para desktop e mobile.

---

## 🧠 Como funciona o Algoritmo de "Match"?

O coração do projeto é o algoritmo de compatibilidade. Diferente de filtros simples, ele utiliza um sistema de **Pontuação Ponderada** baseada em penalidades e bônus.

O cálculo (`compatibilidade %`) leva em conta:

1.  **Filtros Eliminatórios:**
    - Cidade e Estado (o pet deve estar na mesma região).
    - Espécie preferida (se o usuário escolheu apenas "Gato", cachorros são ignorados).

2.  **Critérios de Pontuação:**
    - **Moradia:** Apartamento vs. Casa (Ex: Apartamento pontua mais com pets de pequeno porte ou gatos).
    - **Espaço:** Presença de quintal favorece animais ativos e de médio/grande porte.
    - **Energia:** O nível de energia do dono é cruzado com o temperamento do animal (Calmo vs. Ativo).
    - **Família:** Presença de crianças pontua mais com animais descritos como "sociáveis" ou "tranquilos".
    - **Rotina:** Tempo que o animal ficará sozinho (Ex: Animais independentes ganham pontos se o dono fica muito tempo fora).

---

## 🛠️ Tecnologias Utilizadas

- **Backend:** Python e Django.
- **Banco de Dados:** PostgreSQL (Hospedado no Supabase).
- **Armazenamento de Imagens:** Supabase Storage (Buckets).
- **Frontend:** HTML5, CSS3, JavaScript.

---

## ⚙️ Configuração e Instalação

### Pré-requisitos
- Python 3.x instalado.
- Conta no Supabase (para o Banco de Dados).

### Passo a Passo

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/Projeto_ConexaoPet.git](https://github.com/seu-usuario/Projeto_ConexaoPet.git)
   cd Projeto_ConexaoPet

2. **Crie e ative o ambiente virtual:**
    ```bash
    # Windows
    python -m venv venv
    venv\Scripts\activate

    # Linux/Mac
    python3 -m venv venv
    source venv/bin/activate
3. **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
4. **Configure as Variáveis de Ambiente:** Crie um arquivo .env na raiz do projeto (ao lado do manage.py) com as seguintes chaves:
    ```bash
    # Configurações do Django
    SECRET_KEY=sua_secret_key_django
    DEBUG=True

    # Banco de Dados (Connection Pooling - Porta 5432 ou 6543)
    DB_NAME=postgres
    DB_USER=postgres.seu_projeto
    DB_PASSWORD=sua_senha_do_banco
    DB_HOST=aws-0-us-east-1.pooler.supabase.com
    DB_PORT=5432

    # API do Supabase (Para o cliente Python)
    SUPABASE_URL=https://seu_projeto.supabase.co
    SUPABASE_KEY=sua_chave_anon_public
5. **Execute as migrações:**
    ```bash
    python manage.py migrate
6. **Inicie o servidor:**
    ```bash
    python manage.py runserver
## 📌 Melhorias Futuras

- [ ] Refinar o peso das pontuações do Quiz.
- [ ] Adicionar sistema de login para usuários salvarem favoritos.
- [ ] Implementar chat entre doador e adotante.

---

## 👩‍💻 Autora

Desenvolvido por **Ester Arraiz de Matos**
*Estudante de Ciência da Computação - UFT*