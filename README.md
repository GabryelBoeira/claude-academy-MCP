# MCP Chat

O MCP Chat é uma aplicação de linha de comando (CLI) que permite conversar de forma interativa com modelos de IA por meio da API da Anthropic. A aplicação oferece recuperação de documentos, prompts baseados em comandos e integrações de ferramentas extensíveis através da arquitetura MCP (Model Context Protocol).

## Curso concluido
- Certificado: [Introduction to Model Context Protocol](https://academy.claude.com/verify/b489f271b82e1e0e7d41d80f775d2e35)

## Pré-requisitos

- Python 3.10 a 3.13
- Chave de API da Anthropic

## Configuração

### Passo 1: Configurar as variáveis de ambiente

1. Crie ou edite o arquivo `.env` na raiz do projeto e verifique se as seguintes variáveis estão definidas corretamente:

```
ANTHROPIC_API_KEY=""  # Insira sua chave secreta da API da Anthropic
```

### Passo 2: Instalar as dependências

#### Opção 1: Configuração com uv (Recomendado)

O [uv](https://github.com/astral-sh/uv) é um instalador e resolvedor de pacotes Python rápido.

1. Instale o uv, caso ainda não esteja instalado:

```bash
pip install uv
```

2. Crie e ative um ambiente virtual:

```bash
uv venv
source .venv/bin/activate  # No Windows: .venv\Scripts\activate
```

3. Instale as dependências:

```bash
uv pip install -e .
```

4. Execute o projeto:

```bash
uv run main.py
```

#### Opção 2: Configuração sem uv

1. Crie e ative um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate  # No Windows: .venv\Scripts\activate
```

2. Instale as dependências e defina `USE_UV=0` no arquivo `.env`:

```bash
pip install "anthropic<1" python-dotenv prompt-toolkit "mcp[cli]>=1.8.0,<2" "certifi==2026.10.18"
```

3. Execute o projeto:

```bash
python main.py
```

## Uso

### Interação básica

Basta digitar sua mensagem e pressionar Enter para conversar com o modelo.

### Recuperação de documentos

Use o símbolo @ seguido do ID de um documento para incluir o conteúdo dele na sua pergunta:

```
> Tell me about @deposition.md
```

### Comandos

Use o prefixo / para executar comandos definidos no servidor MCP:

```
> /format deposition.md
```

Os comandos são completados automaticamente ao pressionar Tab.

## Desenvolvimento

### Adicionando novos documentos

Edite o arquivo `mcp_server.py` para adicionar novos documentos ao dicionário `docs`.

### Implementando os recursos do MCP

Para implementar completamente os recursos do MCP:

1. Conclua os TODOs em `mcp_server.py`
2. Implemente a funcionalidade que está faltando em `mcp_client.py`

### Lint e verificação de tipos

Não há verificações de lint ou de tipos implementadas.
