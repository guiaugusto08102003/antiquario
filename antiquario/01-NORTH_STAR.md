# 01-NORTH_STAR.md: Intenção e Limites do Projeto (Versão: Antiquário)

## 🎯 1. Intenção Central (The North Star)

Uma única frase que define o sucesso absoluto do projeto.

R: Catálogo digital ultra-rápido para exibição de peças únicas e captura imediata de leads interessados em compra.

## 😫 2. O Problema Real (A Dor)

Qual é a dor do mundo real que estamos resolvendo?

R: Donos de antiquários perdem vendas valiosas porque clientes que visitam a loja física (ou o perfil do Instagram) esquecem os preços, não sabem quais peças ainda estão disponíveis ou acham o processo de barganha/reserva burocrático. Além disso, gerenciar o estoque de itens únicos em sistemas complexos de e-commerce tradicionais dá muito trabalho para o lojista.

## 👥 3. Público-Alvo (As Personas)

O sistema é desenhado para atender às necessidades específicas destes dois perfis:

Seu Carlos (O Colecionador/Comprador): Quer ver as fotos das antiguidades disponíveis, saber o preço/história rapidamente pelo celular e demonstrar interesse de compra em menos de 15 segundos.

Dona Helena (A Dona do Antiquário): Quer cadastrar uma peça nova com apenas 2 cliques (Foto e Preço) e receber os dados de contato do cliente interessado direto no seu painel.

## 🔍 4. Checklist de Descoberta (5 Questões)

Critérios fundamentais que a IA deve respeitar ao propor soluções:

Fonte do Dado: Cadastro de produtos simplificado pelo lojista e formulário de interesse preenchido pelo cliente via navegador (web).

Entrega: Atualização em tempo real do catálogo e persistência imediata dos leads no banco de dados.

Regra de Ouro: O sistema deve focar na exclusividade (itens únicos), marcando como "Vendido" imediatamente após a reserva para evitar furos de estoque.

Resiliência: O catálogo deve carregar instantaneamente, sendo leve o suficiente para funcionar em redes 3G/4G instáveis dentro de casarões antigos (onde o sinal costuma ser péssimo).

Interface: Design Glassmorphism Premium ou Vintage Minimalista, focado em dispositivos móveis, que valorize as fotos das peças.

## 🚫 5. Limites e Fora de Escopo

Para evitar o "scope creep" e manter a simplicidade Karpathy-style.

NÃO faremos integração com gateways de pagamento complexos (Stripe/PagSeguro) — a venda é fechada no olho no olho ou via Pix direto.

NÃO criaremos carrinho de compras — antiguidades são itens únicos; o cliente demonstra interesse em uma peça por vez.

NÃO criaremos aplicativos para lojas (App Store/Play Store).

NÃO utilizaremos frameworks pesados (React/Vue) se o HTML Vanilla resolver.

## ⚖️ 6. Mindset de Simplicidade (Karpathy Style)

Este projeto segue a Regra 80/20: 80% do valor operacional será entregue com 20% do código.

Foco: Uma página única (Landing Page) que exibe o catálogo de relíquias. Cada item tem um botão "Tenho Interesse". Ao clicar, abre um formulário simples com 3 campos (Nome, Telefone e uma mensagem opcional). Isso entrega 100% do valor necessário para o MVP.

### 🛂 Instrução para a IA

"Antes de iniciar a Fase 2 (Requisitos), leia este arquivo. Qualquer funcionalidade sugerida que fira os limites do Item 5 ou o Mindset do Item 6 deve ser descartada imediatamente".