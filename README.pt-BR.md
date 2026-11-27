# Kindle Atelier

[English](README.md) · **Português (Brasil)**

### Um estúdio de leitura de bolso. Um pequeno painel e-paper. Duas gerações de Kindle.

Tem algo muito legal em dar novas funções cotidianas a uma tela e-ink. Abrir uma estante com seis capas grandes, explorar autores, entrar em um romance com leitura ajustada, virar uma HQ em página inteira e depois conferir clima e previsão de três dias — tudo no mesmo display.

**O Kindle Atelier é a receita dessa experiência.** Reunimos Paperwhite 4 e básico 2022 em um fluxo consistente de KOReader + SimpleUI, com bibliotecas independentes, arte em rotação, ferramentas no leitor e um painel opcional de oito páginas. O interessante é como as peças se conectam: metadados viram navegação, capas viram estante e a reconexão verifica resposta real em vez de confiar em estado antigo.

**Quer fazer igual? Comece pelo [roteiro completo, em ordem](docs/BUILD-THIS-SETUP.md).** Ele explica a base WinterBreak, hotfix e launcher, preparação USB, ajustes visuais exatos, perfis de leitura e testes. Dá para seguir manualmente ou executar as mesmas fases com um agente de IA.

> Este é um guia com perfis declarativos e exemplos, não uma imagem de sistema nem um instalador universal. Nenhum backup, configuração privada ou binário de dispositivo é distribuído. O jailbreak é um pré-requisito separado e depende do modelo e firmware.

## O resultado

- Grade **3 colunas × 2 linhas**, com capa, título, autor e progresso.
- Biblioteca plana de livros; pastas de aplicativos, wallpapers e arquivos exclusivos do leitor Amazon ficam fora dessa visualização.
- Navegação por autores, séries verificadas, assuntos e coleções.
- Preferências de texto consistentes entre aparelhos, sem compartilhar histórico ou posição de leitura.
- Perfil separado para HQs, com página inteira e sem recorte automático destrutivo.
- Wallpapers em escala de cinza e rotação pelo KOReader, sem serviço de fundo adicional.
- ZenPM, catálogos OPDS, plugins opcionais e atalhos usando ações nativas.
- Tailscale com identidade independente por aparelho e painel privado opcional.
- Ferramentas de Wi-Fi, modo avião e reconexão com verificação real, sem copiar identidades.

## Comece aqui

**Comece pelo [roteiro completo para repetir o setup](docs/BUILD-THIS-SETUP.md).** Depois aprofunde cada área:

1. [Compatibilidade dos dois modelos](docs/COMPATIBILITY.md).
2. [Instalação e configuração manual](docs/MANUAL.md).
3. [Biblioteca, capas e automação](docs/LIBRARY.md).
4. [Fluxo assistido por IA](docs/AI-WORKFLOW.md).
5. [Rede privada e painel opcional](docs/NETWORK-AND-PANEL.md).
6. [Validação e solução de problemas](docs/VALIDATION.md).
7. [Paridade, manutenção e atualização dos dois aparelhos](docs/PARITY-AND-MAINTENANCE.md).
8. [Capturas reais e revisadas](docs/SCREENSHOTS.md).
9. [Privacidade e publicação](docs/PRIVACY.md).

Os [perfis JSON](profiles/) descrevem objetivos de configuração: **não são arquivos que o KOReader importe diretamente**. Ajuste pela interface e confirme os nomes das opções na sua versão. Os [exemplos Lua](examples/) são utilitários independentes, não patches prontos para sobrepor plugins.

## A experiência: início do painel e estante

<a href="docs/SCREENSHOTS.md"><img src="assets/demos/dashboard-home-demo.png" width="390" alt="Demonstração fictícia do início: clima, três previsões e navegação" /></a>
<a href="docs/SCREENSHOTS.md"><img src="assets/demos/library-grid-demo.png" width="390" alt="Demonstração fictícia de seis capas com título, autor e progresso" /></a>

**Essas duas imagens são demonstrações reproduzíveis de layout, não prints nem leituras reais.** Local, medidas, títulos, autores e progresso são fictícios; o rodapé avisa DEMO. Assim mostramos a composição do início e da estante sem exportar biblioteca ou telemetria de ninguém. O [gerador original](examples/render_demos.py) está incluído; a fonte pode diferir da instalada no aparelho.

O painel funcional de referência tem oito páginas: **início, ar, ventilação/luz, timers, TV, controle, teclado e sistema**. Clima atual e previsão têm fontes/fluxos distintos. O backend privado não é distribuído; o [guia](docs/NETWORK-AND-PANEL.md) explica a arquitetura e essa fronteira.

### Prints reais dos aparelhos

**Idioma da interface: português brasileiro (PT-BR).** O setup de referência, os prints reais e as demonstrações mostradas aqui estão em PT-BR. A documentação está disponível em inglês e PT-BR; seguir o guia em inglês não altera o idioma da interface do aparelho.

<a href="docs/SCREENSHOTS.md"><img src="assets/screenshots/panel-remote.png" width="245" alt="Página real de controle remoto capturada no Kindle" /></a>
<a href="docs/SCREENSHOTS.md"><img src="assets/screenshots/opds-catalogs.png" width="245" alt="Tela real de catálogos OPDS públicos" /></a>
<a href="docs/SCREENSHOTS.md"><img src="assets/screenshots/zenpm-catalog.png" width="245" alt="Tela real do catálogo e menu ZenPM" /></a>

[Imagens grandes, origem e revisão de privacidade](docs/SCREENSHOTS.md). Os três prints acima são reais; as duas imagens de destaque são demonstrações. Não há conta, localização, lista pessoal de livros ou identificador de rede publicado. O painel é uma adaptação local independente, não produto oficial TRMNL.

## Os detalhes que fecham a experiência

- **Uma estante com cara de estante:** seis capas legíveis, legendas, navegação por autor/série/assunto e progresso visível, sem despejar a raiz do armazenamento na tela.
- **Duas leituras, dois perfis:** EPUB com espaçamento cuidado e HQ de página inteira, preservando posição e anotações de cada livro.
- **Um início que dá vontade de deixar aberto:** clima, cartões de previsão, resumos do ambiente e navegação por oito páginas do painel.
- **Ferramentas à mão:** lojas, jogos opcionais, escolha de Wi-Fi/senha, modo avião confirmado e reconexão que exige resposta real.
- **Arte e capinha:** rotação de wallpapers em cinza, retomada magnética e saída/reabertura conferidas nos leitores de referência.
- **Processo repetível:** preparo por modelo, mudanças pequenas, APIs nativas e testes no aparelho. [Siga cada fase](docs/BUILD-THIS-SETUP.md).

## Open source e agradecimentos

Documentação e exemplos originais sob **licença MIT**. [Contribuições são bem-vindas](CONTRIBUTING.pt-BR.md). Os [agradecimentos e fontes originais](ACKNOWLEDGMENTS.pt-BR.md) preservam autoria e licenças upstream.

## Projetos utilizados

Prefira versões oficiais compatíveis em vez de redistribuições de backups:

- [KOReader e instalação](https://github.com/koreader/koreader) / [manual](https://koreader.rocks/user_guide/).
- [SimpleUI](https://github.com/doctorhetfield-cmd/simpleui.koplugin).
- [ZenPM](https://github.com/xZenLabs/zen-pm).
- [Kindle Modding Wiki](https://kindlemodding.org/) para identificar suporte de jailbreak e KUAL.
- [Extensão Tailscale para KUAL](https://github.com/mitanshu7/tailscale_kual) e [documentação oficial Tailscale](https://tailscale.com/kb/).

As instruções locais resumem decisões de configuração; projetos externos e suas licenças continuam sendo dos respectivos autores. Não há vínculo com Amazon ou com esses projetos.

## Estado e limites

Referência de software desta receita: KOReader **2026.07.1**, SimpleUI **3.1.0**, ZenPM **1.7.3**. Não são uma declaração de “última versão”. Antes de instalar, consulte as releases e a compatibilidade atual.

A configuração de referência foi exercitada nos dois modelos. Os arquivos genéricos deste repositório passaram por verificações locais de formato e exemplos; não substituem validação no seu aparelho. Não há livros, capas comerciais, fontes, wallpapers temáticos ou screenshots de bibliotecas pessoais neste repositório.

## Verificações locais

Requer Python 3; não instala dependências e não acessa a rede:

```sh
python3 tools/check_publication.py
python3 tools/validate_profiles.py
```

Licença do material original deste repositório: [MIT](LICENSE). Não se aplica aos projetos externos.
