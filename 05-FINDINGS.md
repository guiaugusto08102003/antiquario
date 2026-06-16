# 🧠 05-FINDINGS.md: Memória Técnica e Log de Autocura (Versão: Antiquário)

## 🎯 1. Propósito e Uso
Este arquivo funciona como o **Cérebro de Recuperação** e auditoria do projeto. Sempre que ocorrer um erro de execução no backend da Ana, bug visual no frontend do José ou falha de concorrência na reserva de itens, o log de erro deve ser registrado aqui antes de aplicar a correção.

* **Protocolo de Autocura:**

Copie o erro/traceback do terminal (Python) ou do console do navegador (DevTools).

Cole na seção **"Log de Incidentes"** abaixo.

Invoque a IA com o comando: *"Analise os erros no FINDINGS.md, identifique a causa raiz e aplique uma correção cirúrgica no código"*.

## 📋 2. Log de Incidentes e Erros (The Log)

*Utilize esta tabela para registrar falhas técnicas e comportamentais da IA durante as sessões de desenvolvimento.*

|Data|Sessão (VCC)|Descrição do Erro / Traceback|Causa Raiz|Correção Cirúrgica Aplicada|
| :--- | :--- | :--- | :--- | :--- |
|[Data]|[ID-Sessão]|[Cole o erro ou comportamento inesperado aqui]|[Ex: Tentativa de incluir biblioteca externa para carregar imagens][Resumo da mudança isolada na linha X do app.py]

## 🔬 3. Análise de Causa Raiz (Root Cause) e Padrões
*Espaço para documentar por que erros recorrentes ou desvios de escopo (scope creep) estão acontecendo.*

* **Padrão Detectado:** (Ex: A IA tentou criar uma rota de "carrinho de compras", violando o limite de itens únicos do antiquário).

* **Ação Preventiva:** (Ex: Bloquear firmemente no prompt da Ana qualquer estrutura de array para múltiplos produtos por lead).

## 💡 4. Decisões Técnicas e Trade-offs (Findings)

*Conforme as Karpathy Guidelines ("Think Before Coding"), registramos aqui as premissas assumidas e validadas.*

* **Decisão:** Uso de SQLite puro nativo (sem ORMs como SQLAlchemy).

* **Justificativa:** Garantir latência zero, arquivo único de banco de dados e facilidade de deploy em redes locais fechadas.

* **Decisão:** Design Glassmorphism Vintage Mobile-First.

* **Justificativa:** Foco na experiência do Seu Carlos (Comprador) para demonstrar interesse visual rápido via celular dentro da loja física.

* **Decisão:** Bloqueio de novos leads se o status da peça for Vendido.

* **Justificativa:** Evitar que dois clientes gerem expectativa de compra sobre o mesmo item de estoque único.

## 🚧 5. Devedor Técnico e Lições Aprendidas
*O que ficou para o próximo giro do PDCA ou o que aprendemos que não deve ser repetido neste modelo de negócio.*

* **Lição:** Jamais utilizar links de imagens externos (URLs da internet) no catálogo para manter o princípio **Offline-First**. Todas as fotos de antiguidades devem ser armazenadas localmente na pasta /static/images/ e otimizadas em WebP.

* **Dívida:** O sistema de fila/prioridade para o caso de dois clientes clicarem em "Tenho Interesse" quase simultaneamente no mesmo milissegundo será refinado na Fase de Otimização, mantendo por hora o registro sequencial simples do SQLite.

## 🛂 Instrução para a IA
*"Antes de cada correção ou evolução de código, consulte as seções 2 e 4 deste arquivo para garantir que a nova solução não repita erros do passado e mantenha as decisões arquiteturais já validadas para o antiquário"*.