# Como repetir este setup: roteiro completo

[English](en/BUILD-THIS-SETUP.md) · **Português (Brasil)** · [Início](../README.pt-BR.md)

Este é o roteiro principal, em ordem, não só um checklist. A ideia é montar um leitor que dá gosto de abrir: seis capas grandes, autores e assuntos fáceis de encontrar, texto confortável, HQs bem dimensionadas, arte em rotação e ferramentas úteis sem sair da leitura. O painel e-ink opcional reúne clima, previsão e controles na mesma tela.

## O que dá para reproduzir e o que é configurado à parte

| Você reproduz com este guia | Você configura de forma independente |
|---|---|
| Apresentação KOReader + SimpleUI e padrões de leitura | Jailbreak compatível e autenticação das suas contas |
| Grade, filtros, metadados e coleções | Suas edições legais de livros, capas e fontes |
| Perfil de HQs e wallpapers | Cadastro e regras da sua rede privada |
| Instalação de plugins, lojas e jogos opcionais | Seu servidor, entidades e credenciais de automação |
| Prévias offline reproduzíveis de início e biblioteca | Backend de produção e comandos autenticados |

É uma **receita reproduzível de configuração**, não firmware clonado nem instalação automática do backend privado de referência. A demonstração offline gera imagens: os botões não comandam equipamentos. Essa fronteira é explícita, não um download escondido que está faltando.

## 0. Prepare uma área de trabalho privada

Separe Kindle compatível, cabo, computador, Wi-Fi para recursos de rede e backup privado. Trabalhe em um aparelho por vez. Checkout público, staging, backups e credenciais devem ficar separados.

```text
checkout-publico/      documentação e exemplos genéricos originais
staging-privado/       downloads oficiais e pacotes extraídos
backup-privado/        arquivos originais deste leitor; nunca publicar
```

No Linux, estes comandos ajudam a distinguir dispositivo, sistema de arquivos e montagem. A saída fica local, não em anexos públicos:

```sh
lsblk -o NAME,SIZE,FSTYPE,LABEL,TRAN
findmnt
```

Identifique a montagem real. Não copie nó de dispositivo ou identificador de outra pessoa.

## 1. Entenda a camada do jailbreak

**Os dois aparelhos de referência já tinham WinterBreak**, confirmado por registros de instalação bem-sucedida das chaves de desenvolvedor. Isso descreve a referência, não indica o método para qualquer firmware. Jailbreak permite código externo; não é KOReader, SimpleUI nem outro sistema operacional.

Use o [assistente oficial](https://kindlemodding.org/jailbreaking/) para seu modelo/firmware. A rota [WinterBreak documentada](https://kindlemodding.org/jailbreaking/WinterBreak/) não suporta firmware 5.18.1 ou posterior. Sendo compatível, siga a sequência oficial de modo avião, reinício, extração no computador, cópia da pasta oculta, ejeção e abertura pela Loja/Mesquito. Complete o pós-jailbreak antes de instalar o leitor.

**Já desbloqueado? Não repita o exploit para combinar um tema.** Se o assistente indicar outro método, siga aquele; não tente downgrade por adivinhação nem reutilize arquivos autenticados de outro aparelho.

## 2. Separe jailbreak, hotfix e launcher

A referência usou KUAL/MRInstaller e instalação verificada do Universal Hotfix. O hotfix sustenta o ambiente do jailbreak; não é o método original. Copiar o instalador não comprova instalação.

- Siga o [pós-jailbreak atual do KindleModding](https://kindlemodding.org/) e as [fontes/releases do Hotfix](https://github.com/KindleModding/Hotfix).
- Confira resultado e versão reais, não só um ícone de documento.
- Preserve o mecanismo suportado de proteção contra atualização. Não ligue Wi-Fi durante a preparação ignorando as precauções do guia.
- O launcher da referência foi KUAL. Fluxos novos podem usar gerenciador de pacotes ou scriptlets; veja a [instalação atual do KOReader no Kindle](https://github.com/koreader/koreader/wiki/Installation-on-Kindle-devices).

Não são redistribuídos binários de jailbreak, logs de instalação ou backups.

## 3. Faça backup deste leitor antes de substituir apps

Em um terminal novo, edite os dois placeholders. O comando copia arquivos ao computador; não é backup interno completo nem substitui a recuperação indicada pelo método.

```sh
KINDLE='/caminho/para/kindle-montado'
BACKUP_DIR='/caminho/para/backup-privado'
test -d "$KINDLE/documents" || exit 1
test "$KINDLE" != "$BACKUP_DIR" || exit 1
mkdir -p "$BACKUP_DIR/reader-before"
rsync -a -- "$KINDLE/" "$BACKUP_DIR/reader-before/"
```

Confira a cópia e os sidecars/configurações esperados antes de alterar. Atualizações preservam progresso, anotações, dicionários e ajustes desse leitor. Backup autenticado de outra pessoa não é pacote de instalação.

## 4. Instale o pacote KOReader correto

1. Consulte a [seleção oficial de pacote](https://github.com/koreader/koreader/wiki/Installation-on-Kindle-devices) e as [releases](https://github.com/koreader/koreader/releases).
2. A referência usou `kindlehf`; a orientação upstream direciona esse build a firmware a partir de 5.16.3. Confirme firmware/ABI, não só o modelo.
3. Baixe e extraia no computador. Em instalação manual nova, `koreader/` e o conteúdo `extensions/` fornecido ficam na raiz USB conforme upstream — não em `documents/` nem dentro de uma pasta extra do ZIP.
4. Ao atualizar, faça merge controlado após backup. Não sobrescreva ajustes privados com um arquivo genérico.
5. Finalize o launcher apropriado, sincronize, ejete e abra uma vez. Confira versão em Sobre e resposta do toque.

Estrutura esperada na referência baseada em KUAL:

```text
raiz USB/
  koreader/
    plugins/
    settings/
  extensions/         entradas KUAL compatíveis
  documents/          livros deste leitor e scriptlets necessários
  screensavers/       imagens fora da árvore de livros
```

Versões de referência: KOReader 2026.07.1, SimpleUI 3.1.0 e ZenPM 1.7.3. Não são uma promessa de versões mais recentes.

## 5. Instale SimpleUI e monte a estante

Obtenha o [SimpleUI](https://github.com/doctorhetfield-cmd/simpleui.koplugin) no projeto original. A pasta `.koplugin` deve ficar diretamente em `koreader/plugins/`. Reinicie normalmente e conclua o onboarding.

Abra sua configuração e estabeleça cada grupo:

| Área | Objetivo | Confira imediatamente |
|---|---|---|
| Início | Biblioteca/gerenciador com livros em visão plana | Sem pastas técnicas da raiz |
| Capas | 3 colunas × 2 linhas em retrato | Exatamente seis cartões |
| Legendas | Título e autor | Títulos longos não ocupam o cartão inteiro |
| Progresso | Indicadores de leitura/páginas ativos | Abra e leia um exemplo antes |
| Navegação | Autores, séries, etiquetas/assuntos | Metadados reais nas abas |
| Barra superior | Ativa; relógio 24h | Dimensionamento correto neste modelo |

No SimpleUI 3.1.0, o modo de referência é `simpleui_fc_cover_mode = "2_3"`; a legenda usa `simpleui_fc_captions_content = "title_author"`, com legendas ativas. São diagnósticos específicos da versão, **não instrução para substituir o arquivo inteiro de ajustes**. Prefira a interface. A string interna não significa três linhas.

Abra um livro, volte ao gerenciador e reinicie uma vez. Se pastas técnicas retornarem, uma preferência executada uma vez não resolveu o início: a visão plana precisa valer em cada nova instância de FileManager. Veja [diagnóstico](VALIDATION.md).

## 6. Importe, indexe e classifique os livros

Use uma edição legal e legível por título. O [guia de biblioteca](LIBRARY.md) detalha ZIP/OPF/capas e atualização pontual do índice. EPUB é o formato refluível preferido. Um título do leitor Amazon não é automaticamente legível no KOReader.

A cada importação:

1. Valide integridade e conteúdo real.
2. Confira autor, título, idioma e edição.
3. Preserve a capa real; preencha só a ausente.
4. Adicione assuntos e série/número verificados, sem adivinhar pelo título.
5. Atualize os registros afetados de informações/capas.
6. Inclua na biblioteca geral e nos grupos de assunto correspondentes.
7. Abra, vire página e confirme a posição ao retornar.

Wallpapers, screenshots, instaladores e assets de apps ficam fora de todas as superfícies de navegação/indexação. Preserve originais exclusivos/protegidos da Amazon no leitor nativo; oculte o incompatível no KOReader em vez de apagá-lo para melhorar uma foto.

Coleção é associação, não outra cópia. Remova coleções opcionais de novidades sem apagar arquivos. Coleções de pasta e abas de metadados devem atualizar novas importações; grupos personalizados não surgem sozinhos sem lógica de importação própria.

## 7. Defina padrões de texto e um perfil separado de HQ

Abra um EPUB representativo e ajuste:

| Ajuste | Referência |
|---|---|
| Fonte | Readerly R disponível legalmente, ou alternativa Unicode licenciada |
| Tamanho | 23 |
| Entrelinha | 110% |
| Margens esquerda/direita | 30 / 30, em unidades KOReader |
| Margens superior/inferior | 15 / 15, em unidades KOReader |
| Orientação | Retrato |
| Rodapé | Campos desejados de página/progresso/tempo; fonte existente localmente |

Salve padrões nos controles nativos. Overrides por livro podem prevalecer: confira um livro existente e uma importação nova. Formatação não deve substituir posição nem anotações.

Para CBZ/CBR e página fixa, comece com **página inteira, sem reflow e sem recorte automático**. Desative o rodapé só nesse perfil se desejar. Vire duas páginas sem reajustar zoom. Não aplique fonte/margens de EPUB a HQs.

## 8. Capinha e arte de descanso também fazem parte

Prepare imagens próprias/licenciadas em cinza, 1072 × 1448 nestas telas. Guarde fora de `documents/`, configure screensaver de imagem e rotação/ordem do KOReader e teste dois ciclos. Temas e quantidade são pessoais; nenhum é incluído aqui.

Ative sensor magnético e o comportamento desejado de desbloqueio. Feche alguns segundos, abra e confirme que a interface voltou. Configuração do sensor sozinha não é teste bem-sucedido. Não desative a suspensão como atalho.

## 9. Acrescente lojas, plugins e jogos úteis

Instale [ZenPM](https://github.com/xZenLabs/zen-pm) pelo pacote oficial KOReader. Adicione catálogos OPDS pelos menus nativos. As fontes opcionais Bookdrop, Sudoku e 2048 estão nos [agradecimentos](../ACKNOWLEDGMENTS.pt-BR.md).

Monte atalhos cotidianos de Biblioteca, Coleções, ZenPM, Lojas, painel opcional, Configurações e Energia. Confira os botões reais. Tabela callable encapsulada pelo sandbox continua sendo callable: não desligue o sandbox para resolver falso indisponível.

Autentique contas localmente. Instalação do plugin, disponibilidade do catálogo e permissão de baixar uma obra são verificações diferentes.

## 10. Configure Wi-Fi nativo e acesso privado opcional

Primeiro confira o Wi-Fi no sistema nativo. No KOReader, o seletor deve mostrar redes não salvas e o teclado nativo de senha. Modo avião exige confirmação antes de cortar o acesso remoto.

Para o menu extra de Ferramentas, siga as [notas de implementação de rede](NETWORK-AND-PANEL.md): NetworkMgr nativo, varredura forçada só na escolha explícita e reconexão lenta em execução assíncrona. Preserve o tratamento nativo de senhas.

Instale a [extensão Tailscale KUAL](https://github.com/mitanshu7/tailscale_kual) após conferir kernel/binário. Cadastre cada leitor independentemente. O helper reutiliza o estado daquele aparelho e só diz conectado após **resposta real de peer** com timeout. Conclua a reautenticação SSH normal se exigida; estado local em cache não comprova conexão.

O repo público traz arquitetura e APIs, não plugin pré-configurado nem destino privado. Nunca copie estado, chaves ou ajustes autenticados de outro leitor para pular a preparação.

## 11. Conheça ou construa o painel opcional

A tela inicial combina clima atual grande, três cartões de previsão, resumos de interior/TV e navegação por oito páginas: início, ar, ventilação/luz, timers, TV, controle direcional, teclado numérico e sistema. O [guia de rede/painel](NETWORK-AND-PANEL.md) explica a fronteira de produção e o isolamento entre leitores.

Para ver o visual **sem aparelho, contas nem servidor**, gere as prévias fictícias originais:

```sh
python3 -m venv /tmp/kindle-atelier-venv
. /tmp/kindle-atelier-venv/bin/activate
python3 -m pip install Pillow
python3 examples/render_demos.py --output-dir /tmp/kindle-atelier-demo
```

Se não houver fonte Unicode, acrescente `--font /caminho/para/fonte-licenciada.ttf`. O código não usa dados de aparelhos nem chamadas de rede. As imagens de início/biblioteca estão marcadas como DEMO: não são backend funcional nem prints ao vivo.

Em produção, use seu servidor autorizado e obtenha clima atual **e previsão separadamente**. Guarde credenciais no servidor, use allowlist de ações, autentique pedidos, confirme mudanças de equipamentos e não repita automaticamente comandos com timeout ambíguo. Cada leitor mantém sua própria página, timer e telemetria. Não exponha o painel diretamente na Internet pública.

## 12. Repita no segundo modelo

Siga [paridade e manutenção](PARITY-AND-MAINTENANCE.md). Compartilhe só a allowlist visual/leitura e versões compatíveis — não livros, sidecars, contas, identidade de rede ou wallpapers pessoais.

Confira fontes ausentes, escala própria do modelo e tipos numéricos Lua. JSON pode transformar índices zero do rodapé em strings silenciosamente. Preserve a estrutura tipada e compare após recarregar. Aguarde terminar o leitor **e seu wrapper** antes de iniciar uma única instância nova.

## 13. Aceite o resultado usando o leitor de verdade

Faça o [checklist completo](VALIDATION.md) em **cada** aparelho. Mínimo: seis capas, legendas, progresso, Autores/Coleções, virada EPUB, virada de HQ inteira, lojas carregadas, capinha, saída/reabertura e reconexão real. Confira previsão separadamente do clima atual.

Remova downloads temporários, pastas extras de extração e caches deste trabalho. Inventarie launchers obsoletos antes de removê-los; não apague dependências para esconder pastas. Backups privados de rollback ficam no computador, fora do repositório público.

## Caminho opcional com IA

Forneça este roteiro mais [AI-WORKFLOW.md](AI-WORKFLOW.md). Peça execução por fase, evidências privadas e respeito às condições de compatibilidade. Com agentes paralelos, um só controla reinícios. A exigência de comprovação é a mesma com ou sem IA.
