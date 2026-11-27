# Rede privada e painel opcional

## Tailscale por aparelho

Use a [extensão KUAL](https://github.com/mitanshu7/tailscale_kual) conforme sua documentação e confirme que o binário escolhido funciona no kernel/ABI reais. A versão de Go usada para compilar um cliente pode elevar o requisito mínimo de kernel. Não conclua compatibilidade só porque um ZIP foi copiado.

Cada Kindle deve ter seu próprio cadastro e seu próprio estado. Não copie o estado autenticado de um para o outro. Se usar um daemon temporário no computador para preparação, encerre-o antes de transferir o estado ao dispositivo: duas instâncias não devem operar com a mesma identidade.

Configure apenas o acesso necessário, com regras de acesso na tailnet. Não exponha SSH ou painel diretamente na Internet. Guarde credenciais fora do repositório e restrinja permissões dos arquivos locais. Confira conexão após retirar USB e após suspensão. Um atalho KUAL de conexão manual não é uma promessa de reconexão automática no boot.

## Painel e-ink inspirado em dashboards

É opcional e independente da leitura. O projeto de referência usa um backend privado para buscar estados reais e renderizar páginas apropriadas ao e-ink; o leitor recebe imagens e navega por ações autenticadas.

Para replicar:

1. Use seu servidor e sua integração de automação, com credenciais armazenadas somente no servidor quando possível.
2. Gere uma identidade de cliente separada para cada leitor.
3. Separe seleção de página, timers e telemetria por dispositivo. Não use uma variável global compartilhada que faça um leitor navegar o outro.
4. Exponha o serviço apenas pela rede privada; confira autenticação antes de renderizar ou executar ações.
5. Monte cartões de relógio 24h, localização configurada, temperatura, clima atual e previsão. Não publique a localização real ou a URL privada em exemplos.
6. Controles de equipamentos são opcionais e devem usar a API autorizada da sua instalação, sem segredos no dispositivo quando não forem necessários.

Este repositório documenta a arquitetura; **não inclui o backend privado, mapa de equipamentos, endpoints reais ou tokens**. Não é um cliente oficial TRMNL.

## Clima atual não é previsão

Confirme separadamente resposta atual e lista de previsão. Integrações modernas podem obter previsão por uma ação/API própria, não por um atributo antigo da entidade. Consulte a documentação da integração instalada.

Não armazene uma falha como “previsão vazia” por muito tempo. Use TTL curto para erro e maior para sucesso. Se exibir dado anterior, marque-o como desatualizado. O botão Atualizar deve buscar novamente, não apenas reapresentar uma imagem antiga. Nunca mostre valores simulados como telemetria real.
