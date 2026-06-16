# 📊 SCHEMA.md: Constituição dos Dados e Contratos de API

## 📑 1. Identificação do Modelo

**Projeto:** Plataforma Ultra-Light de Catálogo e Captura de Leads para Antiquários  
**Arquiteta de Dados:** Ana (Backend)  
**Revisora:** Maria (Conformidade/LGPD)  
**Versão:** 2.0 (Pós-pivô North Star → Antiquário)  

---

## 🏛️ 2. Entidades e Atributos (The Law)

*Esta tabela define os campos que serão persistidos no banco de dados SQLite local. Nenhuma implementação pode adicionar campos "enfeite" fora desta lista.*

### 🏺 Tabela: `pecas`

| Campo | Tipo | Restrição | Descrição |
| :--- | :--- | :--- | :--- |
| `id` | Integer | Primary Key, Autoincrement | Identificador único da peça. |
| `nome` | Text | Not Null | Nome descritivo da antiguidade (ex: "Relógio de Bolso em Ouro 18k"). |
| `descricao` | Text | Nullable | História ou detalhes da peça para valorizar a exclusividade. |
| `preco` | Real | Not Null | Preço em Reais (R$). |
| `imagem` | Text | Not Null | Caminho relativo à imagem local (ex: "static/images/relogio.webp"). |
| `status` | Text | Not Null, Default: 'DISPONIVEL' | Estado da peça: `DISPONIVEL` ou `VENDIDO`. |
| `created_at` | Text | Not Null, Default: datetime('now') | Data e hora do cadastro (ISO 8601). |

### 💌 Tabela: `leads`

| Campo | Tipo | Restrição | Descrição |
| :--- | :--- | :--- | :--- |
| `id` | Integer | Primary Key, Autoincrement | Identificador único do lead. |
| `peca_id` | Integer | Not Null, Foreign Key → pecas(id) | Peça pela qual o cliente demonstrou interesse. |
| `nome` | Text | Not Null | Nome do cliente interessado (Seu Carlos). |
| `whatsapp` | Text | Not Null | Número com DDD, apenas dígitos numéricos (RN02). |
| `mensagem` | Text | Nullable | Mensagem opcional do cliente. |
| `created_at` | Text | Not Null, Default: datetime('now') | Data e hora do registro de interesse (ISO 8601). |

### 📅 Tabela: `visitas`

| Campo | Tipo | Restrição | Descrição |
| :--- | :--- | :--- | :--- |
| `id` | Integer | Primary Key, Autoincrement | Identificador único do agendamento. |
| `nome` | Text | Not Null | Nome do cliente. |
| `whatsapp` | Text | Not Null | Número com DDD (RN02). |
| `data_visita` | Text | Not Null | Data do agendamento (YYYY-MM-DD). |
| `hora_visita` | Text | Not Null | Hora do agendamento (HH:MM). |
| `created_at` | Text | Not Null, Default: datetime('now') | Data e hora do registro (ISO 8601). |

---

## 📜 3. Contrato de API (JSON is Law)

*Este é o formato exato que as requisições e respostas devem seguir para garantir o funcionamento Offline-First.*

### 📥 Captura de Lead (POST /api/interessar)

**Request Body:**

```json
{
  "peca_id": 12,
  "nome": "Carlos Antunes",
  "whatsapp": "11987654321",
  "mensagem": "Gostaria de saber se aceita proposta."
}
```

**Response (201 Created):**

```json
{
  "sucesso": true,
  "mensagem": "Seu interesse foi registrado. Entraremos em contato via WhatsApp em breve."
}
```

**Response (400 Bad Request — peça vendida, RN01):**

```json
{
  "sucesso": false,
  "mensagem": "Esta peça já foi vendida."
}
```

### 📅 Agendamento de Visita (POST /api/agendar)

**Request Body:**

```json
{
  "nome": "Carlos Antunes",
  "whatsapp": "11987654321",
  "data_visita": "2026-06-15",
  "hora_visita": "14:30"
}
```

**Response (201 Created):**

```json
{
  "sucesso": true,
  "mensagem": "Visita agendada com sucesso. Te esperamos!"
}
```

**Response (400 Bad Request — fora do horário de funcionamento, RN03):**

```json
{
  "sucesso": false,
  "mensagem": "Horário inválido. Funcionamos de Seg-Sab, das 08:00 às 18:00."
}
```

### 📤 Catálogo Público (GET /api/pecas)

```json
[
  {
    "id": 1,
    "nome": "Relógio de Bolso em Ouro 18k (1889)",
    "descricao": "Peça rara do final do século XIX...",
    "preco": 4500.00,
    "imagem": "static/images/relogio.webp",
    "status": "DISPONIVEL"
  }
]
```

### 🔐 Painel Admin — Leads por Peça (GET /api/admin/pecas)

*Requer Header `X-Admin-Token`.*

```json
[
  {
    "id": 1,
    "nome": "Relógio de Bolso em Ouro 18k (1889)",
    "preco": 4500.00,
    "status": "DISPONIVEL",
    "leads": [
      {
        "id": 1,
        "nome": "Carlos Antunes",
        "whatsapp": "11987654321",
        "mensagem": "Aceita proposta?",
        "created_at": "2026-06-09T19:30:00"
      }
    ]
  }
]
```

### 📅 Painel Admin — Visitas Agendadas (GET /api/admin/visitas)

*Requer Header `X-Admin-Token`.*

```json
[
  {
    "id": 1,
    "nome": "Carlos Antunes",
    "whatsapp": "11987654321",
    "data_visita": "2026-06-15",
    "hora_visita": "14:30",
    "created_at": "2026-06-09T19:30:00"
  }
]
```

### 🔄 Alterar Status da Peça (PUT /api/admin/pecas/{id})

*Requer Header `X-Admin-Token`.*

**Request Body:**

```json
{
  "status": "VENDIDO"
}
```

**Response (200 OK):**

```json
{
  "sucesso": true,
  "mensagem": "Peça ID #1 marcada como VENDIDO."
}
```

### 📊 Exportar Leads (GET /api/admin/export/csv)

*Requer Header `X-Admin-Token`. Retorna arquivo CSV com BOM UTF-8 (RF04).*

---

## 🛡️ 4. Regras de Integridade e Validação

1. **Estoque Único (RN01):** Uma peça marcada como `VENDIDO` permanece visível no catálogo com badge visual, mas o botão "Tenho Interesse" é desabilitado e o backend rejeita novos leads para ela.
2. **Validação WhatsApp (RN02/RS01):** O campo `whatsapp` aceita apenas dígitos numéricos (incluindo DDD). Regex de validação: `^\d{10,11}$`.
3. **Agendamento de Visitas (RN03):** O backend deve validar se a `data_visita` não é um domingo e se a `hora_visita` está entre 08:00 e 18:00.
4. **Minimização (LGPD):** Não é permitida a coleta de CPF, endereço ou dados além dos listados neste esquema para respeitar a privacidade por design.
5. **Segurança:** As rotas `/api/admin/*` exigem o Header `X-Admin-Token`. O token nunca deve trafegar por parâmetros na URL.

---

## 🛂 5. Protocolo de Governança para Agentes

- **Ana (Backend):** Você está proibida de criar migrações de banco ou rotas que retornem dados fora deste esquema. Use nomes descritivos em português conforme este documento.
- **José (Frontend):** Seus `inputs` no `index.html` e os nomes de chaves no `fetch()` devem ser idênticos aos nomes dos campos desta constituição.
- **Maria (Auditora):** Reprove qualquer código que introduza campos não documentados ou que viole a regra de minimização de dados.

---

### 💡 Por que este arquivo é vital?

O `SCHEMA.md` elimina o **Vibe Coding** desordenado onde a IA "adivinha" os nomes das colunas. Ele funciona como o alicerce técnico que permite que o frontend e o backend sejam construídos em paralelo com a certeza de que "conversarão" a mesma língua.
