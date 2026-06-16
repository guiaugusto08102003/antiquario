## 🎨 6. Mock Data e Estética (The Vibe - Versão: Antiquário)

Para validar a interface do catálogo e o fluxo de captura antes da conexão real com o backend da Ana, o Agente José deve seguir estas diretrizes de atmosfera:

* **Paleta de Cores (Classic Luxury):** Gradientes lineares profundos e sutis que simulam iluminação de galeria (ex: do Cinza-Gráfite ao Preto-Asfalto #1a1a1a para #0d0d0d) contrastando com acentos em Dourado Envelhecido (#d4af37 ou #c5a059) para botões e badges de destaque.

* **Comportamento (Micro-interações):** * Ao passar o mouse (ou tocar) em um card, a foto da antiguidade ganha um leve zoom suave (transition: transform 0.3s ease).

Ao clicar em "Tenho Interesse", o formulário modal surge com efeito blur de fundo acentuado.

Ao enviar os dados de contato, o formulário some com uma transição linear opaca, exibindo uma mensagem de sucesso premium com um ícone de "Selo de Cera" ou "Check Elegante" animado via SVG embutido.

* **Resiliência e Carregamento:** O catálogo inicial de testes deve conter 3 peças icônicas fictícias (ex: Relógio de Bolso em Ouro 18k (1889), Vitrola Portátil Victor (1920) e Luneta Astronômica em Latão (Séc. XVIII)) com imagens mockadas salvas localmente e já otimizadas. Nenhuma imagem deve quebrar em modo **Offline-First**.

## 🛂 Instrução para a IA
*"José, use esta identidade estética como base inegociável para o index.html. Não adicione scripts de animação externos (GSAP/Animate.css) que aumentem a latência ou o consumo de dados em conexões locais. Ana, certifique-se de que o motor backend suporte exatamente o fluxo de reserva e mudança de status 'Disponível/Vendido' descrito na regra de negócio."*