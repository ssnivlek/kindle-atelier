# Rede privada e painel opcional

[English](en/NETWORK-AND-PANEL.md) · **Português (Brasil)** · [Início](../README.pt-BR.md)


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

## Ferramentas no SimpleUI: Wi-Fi e modo avião

Na configuração de referência, o menu nativo **Ferramentas → página 2** recebeu **Rede: Wi-Fi e modo avião**, com escolha de rede, modo avião e reconexão privada. Também há um atalho direto para reconectar. Esses atalhos são uma adaptação local; não aparecem automaticamente ao instalar apenas este repositório.

Para reproduzir sem IA, primeiro use o menu de rede disponível na sua versão do KOReader. Se não houver o atalho desejado, consulte o código/documentação da versão e registre um plugin de Ferramentas usando o gerenciador nativo de rede. Não substitua o teclado e o armazenamento de senhas por scripts próprios.

Na referência KOReader 2026.07.1, o comportamento usado foi:

- Wi-Fi já ativo: solicitar a lista pelo fluxo nativo de seleção, forçando uma varredura explícita quando o usuário abre o seletor.
- Wi-Fi desligado: ativá-lo e então abrir a seleção de redes.
- Rede protegida: usar o campo de senha mascarado e o teclado nativos; cancelar não deve salvar nem trocar a rede.
- Modo avião: pedir confirmação antes de desativar o Wi-Fi, pois isso derruba o acesso remoto.

### Por que só aparecia a rede atual?

O backend Kindle podia retornar rapidamente apenas o perfil conectado quando o estado era `CONNECTED`. Para a ação explícita de escolher rede, foi propagado um argumento opcional de varredura forçada através de `kindleScanThenGetResults` e `kindleGetScanList`, respeitado por `NetworkMgr:getNetworkList()`. O caminho normal de reconexão automática foi preservado.

Não aplique um diff por número de linha em outra release. Inspecione as funções da versão instalada, faça um patch mínimo com verificação do arquivo de origem e teste uma rede não salva na lista. Abra e cancele o teclado sem trocar a conexão só para provar o fluxo.

### Reconectar não é apenas ler o estado local

Um estado local `Running` ou um endereço atribuído pode permanecer em cache quando o peer não está acessível. O atalho deve executar, com timeout, uma sondagem real a um destino escolhido localmente pelo usuário e só então informar conectado.

Fluxo recomendado:

1. Verificar Wi-Fi sem bloquear a interface.
2. Reutilizar o estado autenticado **desse** aparelho; iniciar daemon somente se ele estiver ausente.
3. Pedir conexão com timeout e executar uma sondagem real de peer.
4. Mostrar sucesso somente com resposta positiva; em falha, mostrar erro e permitir nova tentativa.

Não mate um daemon saudável, não copie estado de outro aparelho, não resete autenticação e não inclua destino real ou argumento secreto no repositório. Execute a parte lenta de modo assíncrono no KOReader. Autenticação adicional do SSH é diferente da conexão de rede: conclua o check normal do serviço quando exigido, sem contorná-lo.

Testes mínimos: estado em cache sem peer deve falhar; ausência do destino local deve falhar; peer respondendo deve funcionar. Teste simulado cobre a lógica, mas não substitui abrir o botão no aparelho. Um teste já conectado também não prova recuperação completa de uma desconexão.
