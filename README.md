# Desafio b2bflow — Envio automático de mensagens via WhatsApp

Script em Python que busca contatos cadastrados no Supabase e envia uma mensagem personalizada pra cada um via WhatsApp, usando a Z-API.

## Como funciona

1. Busca até 3 contatos na tabela `contatos` do Supabase
2. Pra cada um, monta a mensagem `Olá, <nome> tudo bem com você?`
3. Envia via Z-API
4. Loga sucesso ou falha de cada envio

## Setup da tabela no Supabase

Cria a tabela `contatos` com esse SQL no SQL Editor do Supabase:

```sql
create table contatos (
  id bigint generated always as identity primary key,
  nome text not null,
  telefone text not null,
  created_at timestamp with time zone default now()
);

insert into contatos (nome, telefone) values
  ('Maria Silva', '5511999999999'),
  ('João Pereira', '5511888888888'),
  ('Ana Costa', '5511777777777');
```

O telefone tem que estar no formato DDI + DDD + número, sem espaço nem símbolo (ex: `5511999999999`).

Por padrão o Supabase ativa Row Level Security nas tabelas novas. Pra liberar leitura, roda também:

```sql
create policy "permitir leitura publica"
on contatos for select
using (true);
```

## Variáveis de ambiente

Copia o `.env.example` pra `.env` e preenche com seus dados:

SUPABASE_URL=https://seu-project-id.supabase.co
SUPABASE_KEY=sua-anon-ou-publishable-key
ZAPI_INSTANCE_ID=id-da-sua-instancia
ZAPI_TOKEN=token-da-instancia
ZAPI_CLIENT_TOKEN=client-token-de-seguranca

- `SUPABASE_URL` e `SUPABASE_KEY`: em Project Settings → API Keys no painel do Supabase
- `ZAPI_INSTANCE_ID` e `ZAPI_TOKEN`: na tela principal da sua instância Z-API
- `ZAPI_CLIENT_TOKEN`: na aba Segurança da instância

## Como rodar

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # depois preenche com seus dados
python main.py
```

## Demonstração

![Terminal](assets/terminal.png)
![WhatsApp](assets/whatsapp.jpg)

## Observação sobre o plano trial da Z-API

Como o desafio pede o uso do plano gratuito, mensagens enviadas por contas trial da Z-API recebem automaticamente um aviso "CONTA EM TRIAL" antes do conteúdo. O texto enviado pelo código é exatamente `"Olá, <nome> tudo bem com você?"` — esse selo é inserido pela própria Z-API no servidor deles, não pelo script.

## Stack

- Python
- Supabase (banco de dados)
- Z-API (envio de WhatsApp)