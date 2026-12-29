# Plano: sistema de day trade simulado (versão 2)

Junta as ideias de três vídeos:

1. **Day Trader Skill** (github.com/Jakeschincariol/day-trader-skill): simular as chances antes de entrar, calcular o tamanho da posição, guarda de risco.
2. **Claude + MetaTrader 5** (github.com/ariadng/metatrader-mcp-server): dados da B3 em tempo real e conta demo.
3. **Desafio dos US$ 10**: regra de entrada clara, baseada em estudo, e avisos no celular.

## Decisões já tomadas

- **Ativo:** mini-índice (WIN) da B3.
- **Execução:** primeiro só no simulador interno; depois, na conta demo do MetaTrader.
- **Avisos:** notificação no celular pelo app do Claude.
- **Computador:** Windows, onde o MetaTrader 5 e a biblioteca Python dele funcionam de forma nativa.

## Regras que não mudam

- Nada de dinheiro real. O código confere o tipo da conta e **recusa qualquer ordem se a conta não for demo**.
- Os limites (perda máxima do dia, tamanho da posição, número de operações) ficam no código. A página e os agentes não conseguem alterá-los.
- **Stop obrigatório** em toda operação (o vídeo 3 perdeu tudo exatamente por não usar stop).
- O botão de parada e os stops funcionam em código, sem depender do Claude responder.
- Proposta vencida, ou com preço fora da faixa prevista, não é executada, mesmo que aprovada.
- Notícia e texto de fora são dados, nunca instrução.
- Sem dado atualizado do MetaTrader, nenhuma proposta.
- A página só aceita cliques seus: mesma origem, cabeçalho Host conferido e token local.

## Lições da leitura do código

- O conector do vídeo 2 entrega ao Claude 26 ferramentas, inclusive "comprar a mercado" e "fechar tudo", **sem trava nenhuma e sem distinguir conta real de demo**.
  Por isso ele **não** vai ser ligado direto ao Claude. O nosso código usa só a biblioteca `MetaTrader5` para **ler** cotações e, na fase da conta demo, envia a ordem ele mesmo, depois de todas as conferências.
- As skills do vídeo 1 só leem dados públicos dos EUA e nunca enviam ordem sozinhas. Vamos reaproveitar as ideias da "máquina do tempo", da calculadora e da guarda de risco, adaptadas ao mini-índice.

## Etapas (cada uma testada antes da próxima)

1. **Conta demo e conexão (no Windows).**
   - *Você:* instala o MetaTrader 5 e abre uma conta demo numa corretora com B3. O login e a senha você mesmo digita no MetaTrader; eu nunca vejo nem digito.
   - *Eu:* código que lê as cotações do WIN, confere se a conta é demo e mostra a última cotação com o horário.
2. **Banco de dados e regras de risco**, com testes automáticos: tamanho da posição, perda máxima do dia, número de operações, stop obrigatório, horários.
3. **Estratégia e teste no histórico.**
   - A regra do vídeo 3: direção dos primeiros 5 minutos e rompimento da faixa normal do dia.
   - Teste nos meses anteriores do WIN, com custos.
   - A "máquina do tempo": milhares de simulações com os dados reais.
   - O resultado é mostrado com honestidade, inclusive se der "cara ou coroa".
4. **Página e avisos.**
   - Propostas com contagem regressiva, posições, resultado do dia e botão de parada.
   - Notificação no celular quando houver proposta.
5. **Agentes:** analista técnico, analista de notícias, gestor de risco (com poder de veto) e auditor.
6. **Simulador interno funcionando ao vivo** por algumas semanas.
7. **Conta demo:** a mesma decisão também envia a ordem para a conta demo do MetaTrader, só se a conta for demo.
8. **Relatório diário e README** com o passo a passo para ligar e desligar tudo.

Antes da etapa 1, mostro a lista mínima de permissões do `.claude/settings.json` para sua aprovação.
