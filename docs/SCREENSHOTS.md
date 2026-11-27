# Capturas reais, sem dados privados

[English](en/SCREENSHOTS.md) · **Português (Brasil)** · [Início](../README.pt-BR.md)


| Imagem | Tipo | Dados |
|---|---|---|
| Início do painel | Demonstração gerada pelo código público | Inteiramente fictícios |
| Grade de seis livros | Demonstração gerada pelo código público | Inteiramente fictícios |
| Controle remoto | Captura real, sem rodapé | Apenas navegação genérica |
| OPDS | Captura real integral | Catálogos públicos |
| ZenPM | Captura real integral | Catálogo público de pacotes |

Estas capturas vieram da interface do Kindle básico 2022 durante a configuração. Não são mockups nem imagens geradas por IA. Mostram páginas genéricas de catálogo e uma página de navegação do painel; não mostram a biblioteca pessoal, redes, contas, dispositivos, endpoints ou configurações autenticadas. A seleção é deliberadamente limitada para preservar a privacidade.

Os catálogos são capturas integrais; o painel é uma captura parcial dos primeiros 1340 pixels de altura, excluindo o rodapé de telemetria. Nenhum pixel dentro das áreas capturadas foi retocado. Não contêm metadados textuais PNG/EXIF. Horário e número de itens podem mudar. Uma captura comprova a página exibida naquele momento, não a disponibilidade futura de todo serviço listado.

## Catálogos OPDS

**Aviso de idioma: português brasileiro (PT-BR).** A interface dos aparelhos de referência, as três capturas reais e as duas demonstrações fictícias usam PT-BR. Os guias são bilíngues; as imagens mantêm os rótulos da interface em português.

![Página nativa de catálogos OPDS públicos](../assets/screenshots/opds-catalogs.png)

Página inicial do módulo OPDS do KOReader, aberta pelo atalho da interface. As fontes listadas são opções de catálogo; o licenciamento e a disponibilidade de cada obra devem ser conferidos na própria fonte.

## ZenPM

![Catálogo carregado no ZenPM com menu de operações](../assets/screenshots/zenpm-catalog.png)

Catálogo real do ZenPM, com menu de recarregar, fontes e configurações. Os números de versão dentro dos cards pertencem aos pacotes exibidos, não à versão do gerenciador.

Não publicamos telas de Wi-Fi, autenticação, estados privados do painel, biblioteca ou histórico. Para mostrar uma biblioteca em futuras contribuições, use uma instalação de demonstração independente com livros de domínio público e sem contas pessoais.

## Painel e-ink inspirado em TRMNL

![Página real de controle remoto do painel e-ink](../assets/screenshots/panel-remote.png)

Captura real da página de navegação, no Kindle básico 2022. O rodapé de bateria/sinal não foi capturado. A página mostra somente comandos genéricos, sem localização, estados de equipamentos, nome de rede, endereço de serviço, identificação de aparelho ou credencial. O nome de fabricante no título é um rótulo genérico da implementação, sem modelo ou identificação individual. Nenhum comando de equipamento foi executado para produzir esta captura; apenas navegação entre páginas.

Este painel é uma implementação local inspirada em dashboards e-ink, não um produto/cliente oficial TRMNL. A imagem demonstra o visual: o backend privado, sua configuração autenticada e os dados reais não são distribuídos. Veja a [arquitetura e o fluxo de rede](NETWORK-AND-PANEL.md).

## Início e biblioteca: demonstrações públicas reproduzíveis

![Início com clima e previsão fictícios](../assets/demos/dashboard-home-demo.png)

![Grade de seis livros fictícios](../assets/demos/library-grid-demo.png)

Estas duas imagens **não são screenshots do aparelho**. São ilustrações de layout produzidas pelo [gerador original](../examples/render_demos.py), sem dados de dispositivo, servidor ou contas. Local, temperatura, previsão, estado de equipamentos, livros, autores e progresso são exemplos inventados. As capas geométricas foram desenhadas pelo código e não representam edições comerciais. A tipografia segue a fonte Unicode disponível localmente e não comprova a fonte do aparelho.

A tela inicial demonstra a composição clima/previsão/resumos/navegação. A biblioteca demonstra 3 × 2, legendas e progresso; não é uma cópia exata de todos os detalhes do SimpleUI. O rodapé DEMO permanece visível. Para gerar novamente, veja a etapa 11 do [roteiro completo](BUILD-THIS-SETUP.md). O gerador não se conecta a nada nem implementa controles reais.
