## Requisitos
- Python 3.8+
- Uma conta no Supabase e Z-API

## Configuração
1.  **Supabase**: Crie uma tabela chamada `contatos` com as colunas `nome` e `telefone`. Adicione seus contatos, incluindo o código do país e da área no telefone (ex.: `+5511987654321`).

2.  **Z-API**: Crie uma instância e obtenha seu Token, Instance ID e seu Token de Segurança da conta.

3.  **Variáveis de Ambiente**: Crie um arquivo `.env` na raiz do projeto com suas credenciais:
    ```env
    SUPABASE_URL="URL_DO_SEU_PROJETO"
    SUPABASE_KEY="SUA_CHAVE_DE_SERVICO"
    ZAPI_TOKEN="SEU_TOKEN_DA_Z-API"
    ZAPI_CLIENT_TOKEN="SEU_TOKEN_DE_SEGURANÇA_DA_Z-API"
    ZAPI_INSTANCE_ID="SEU_ID_DE_INSTANCIA"
    ```

## Como Rodar
1.  Clone este repositório.
2.  Instale as dependências: `pip install -r requirements.txt`
3.  Execute o script: `python main.py`