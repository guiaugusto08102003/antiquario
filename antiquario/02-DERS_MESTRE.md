## 📝 02-DERS_MESTRE.md: Especificação Mestre de Requisitos (Versão: Antiquário)

## 📑 1. Identificação e Controle de Versão
Projeto: Plataforma Ultra-Light de Catálogo e Captura de Leads para Antiquários.

Versão: 1.0 (Baseada no VEM).

Responsáveis: Equipe de Engenharia.

Histórico: Consolidação inicial pós-pivotagem do North Star.

## 🎯 2. Visão Geral e Escopo
Objetivo Central: Exibir um catálogo digital local/online de peças únicas e capturar o interesse (leads) de compradores de forma imediata.

Público-Alvo: Seu Carlos (Comprador que quer manifestar interesse rápido) e Dona Helena (Dona do antiquário que precisa gerenciar os leads e o status das peças).

Fora de Escopo: Carrinho de compras multi-itens, gateways de pagamento (Stripe/PagSeguro), cálculo de frete automático e aplicativos nativos.

## 👥 3. Requisitos de Usuário (RU)
Descrições abstratas das necessidades, escritas em linguagem natural.

RU01: O comprador deseja ver as fotos, detalhes e preços das antiguidades pelo celular e demonstrar interesse sem complicação.

RU02: A dona do antiquário deseja ver a lista de clientes interessados por peça e marcar um item como "Vendido" para tirá-lo de circulação.

RU03: O comprador deseja ver a localização da loja física e agendar uma visita presencial em horários de funcionamento (Segunda a Sábado, das 08h às 18h).

## ⚙️ 4. Requisitos de Sistema (RS)
Detalhamento técnico das funções para orientar a implementação pela IA.

RS01: O sistema deve validar se o telefone inserido pelo cliente possui um formato válido (WhatsApp).

RS02: O motor de persistência deve utilizar SQLite local para garantir operação e cadastro mesmo se o roteador da loja perder a internet.

## ✅ 5. Requisitos Funcionais (RF) e Priorização

*Funcionalidades específicas mapeadas por prioridade.*

ID|Descrição do Requisito|Tipo|Prioridade|Critério de Aceite (Sucesso)
RF01|Catálogo público em grid com foto, nome, preço e botão "Tenho Interesse".|RS|Essencial|Seu Carlos visualiza as peças e a interface renderiza em < 1s.
RF02|Capturar dados do interessado via formulário modal simples (Nome, WhatsApp, Mensagem).|RS|Essencial|Cliente envia os dados em < 15s sem sair do contexto da peça.
RF03|Painel administrativo com login seguro (via Header X-Admin-Token).|RS|Essencial|Dona Helena acessa a lista de leads e pode alterar o status da peça para "Disponível" ou "Vendido".
RF04|Exportar lista de leads/interessados em CSV com BOM.|RS|Importante
RF05|Exibir localização e formulário de agendamento de visitas (data/hora, nome, WhatsApp).|RS|Essencial|Cliente visualiza mapa/endereço e consegue solicitar agendamento no horário permitido.

**Legenda de Prioridade:**

- **Essencial:** Imprescindível para o funcionamento básico (Regra 80/20).

- **Importante:** O sistema opera sem ele, mas com lacunas de controle.

- **Desejável:** Funcionalidades acessórias para versões futuras.

# 📏 6. Regras de Negócio (RN)
*Restrições que controlam a operação e a integridade do sistema.*

|ID|Descrição da Regra|Requisito Relacionado
RN01|Um item marcado como "Vendido" deve continuar visível no catálogo, mas com uma tarja/badge de "Vendido" e o botão de interesse desabilitado.|RF01, RF03
RN02|O campo whatsapp deve aceitar apenas dígitos numéricos (incluindo DDD).|RS01, RF02
RN03|O agendamento de visitas só pode ocorrer entre Segunda e Sábado, das 08:00 às 18:00.|RF05

* 🛡️ 7. Requisitos Não Funcionais (RNF)
Atributos de qualidade seguindo o modelo **FURPS**.*

ID|Nome / Atributo|Categoria|Prioridade|Descrição Técnica
RNF01|Latência Zero|Performance|Essencial|Resposta das APIs em menos de 2s em rede local (foco em otimização de imagens).
RNF02|Interface Premium|Usabilidade|Essencial|Design Glassmorphism/Vintage focado em mobile, valorizando a fotografia dos produtos.
RNF03|Offline-First|Confiabilidade|Essencial

# ⚖️ 8. Diretrizes Karpathy de Implementação (VEM)

*Instruções comportamentais inegociáveis para o desenvolvimento.*

1. **Pense antes de codar: Explicite suposições no FINDINGS.md se houver ambiguidade no fluxo de reserva de peças.

2. **Simplicidade Radical: Implementar o código mínimo (HTML/JS Vanilla + CSS Puro para o efeito Glassmorphism) para satisfazer o contrato. Nada de frameworks ou instaladores complexos.

3. **Mudanças Cirúrgicas: Ao corrigir rotas ou queries do banco de dados, altere apenas as linhas afetadas no app.py.

## 9. Matriz de Rastreabilidade Simples

*Mapeamento para garantir a consistência do escopo.*

**RU01** | RF01, RF02, RNF01, RNF02, RN02.

**RU02** | RF03, RF04, RS02, RN01.

**RU03** | RF05, RN03.

**💡 Instrução para a IA:** Se durante o desenvolvimento for solicitada a criação de carrinhos de compra, cupons de desconto ou cálculo de frete pelos Correios, você deve "empurrar de volta" (push back) citando a soberania deste DERS e da Regra 80/20.