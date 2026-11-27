# Kindle Atelier

[English](README.md) · **Português (Brasil)**

### Dois modelos. Uma experiência de leitura consistente. Dados pessoais separados.

Receita documentada para uma experiência consistente de leitura em dois modelos de Kindle: **Paperwhite 4 (10ª geração)** e **Kindle básico 2022 (11ª geração / KT5)**.

KOReader + SimpleUI, biblioteca de seis capas, metadados e coleções, leitura de HQs, wallpapers, plugins e acesso remoto privado. Há um caminho **manual, sem IA**, e outro **assistido por IA**.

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

## Capturas reais

Telas reais de catálogos e painel, selecionadas sem biblioteca pessoal, contas, localização ou identificação de rede.

<a href="docs/SCREENSHOTS.md"><img src="assets/screenshots/panel-remote.png" width="260" alt="Painel e-ink real em página de controle remoto sem telemetria privada" /></a>
<a href="docs/SCREENSHOTS.md"><img src="assets/screenshots/opds-catalogs.png" width="260" alt="Tela real de catálogos OPDS públicos" /></a>
<a href="docs/SCREENSHOTS.md"><img src="assets/screenshots/zenpm-catalog.png" width="260" alt="Tela real do catálogo ZenPM" /></a>

[Veja as telas em tamanho maior e os critérios de privacidade](docs/SCREENSHOTS.md).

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
