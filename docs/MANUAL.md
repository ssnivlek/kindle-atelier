# Configuração manual, sem IA

[English](en/MANUAL.md) · **Português (Brasil)** · [Início](../README.pt-BR.md)


As etapas abaixo podem ser executadas pelo gerenciador de arquivos do computador e pelos menus do Kindle. Nomes de menus podem variar conforme a versão; use o manual do plugin quando diferirem.

## 1. Preparar pelo USB

1. Conecte um aparelho por vez e confirme qual volume pertence a ele. Não execute operações sobre um volume antigo desconectado.
2. Copie um backup para uma pasta **privada** do computador, fora deste repositório.
3. Baixe o KOReader de uma release oficial compatível. Extraia a aplicação para o local indicado pelas instruções de instalação; normalmente ela fica em `koreader/` na área de usuário.
4. Ao atualizar, preserve as configurações desse aparelho, bancos de leitura, dicionários, fontes e sidecars dos livros. Substitua a aplicação de forma controlada: não sobreponha vários launchers antigos sem inventário.
5. Instale a extensão KUAL indicada pela documentação do KOReader. Preserve os componentes do jailbreak e MRInstaller.
6. Baixe SimpleUI da fonte oficial e coloque a pasta `.koplugin` extraída dentro de `koreader/plugins/`. Não deixe uma pasta extra de ZIP entre `plugins/` e o plugin.
7. Para ZenPM, utilize o [pacote de plugin KOReader da plataforma correta](https://github.com/xZenLabs/zen-pm/blob/main/docs/installation.md). Não instale simultaneamente outro launcher completo apenas para ter uma loja.
8. Ejetar com segurança. Inicie KOReader e finalize o onboarding do SimpleUI antes de ajustar o visual.

No Linux, se o gerenciador de arquivos pedir privilégio para montar, confira o dispositivo correto antes de usar `sudo`. O tamanho do **dispositivo** e o do **sistema de arquivos** podem diferir; não use um como se fosse o outro. Após reconexão, identifique o volume novamente. Para nomes acentuados em FAT, use montagem compatível com UTF-8.

## 2. Interface e biblioteca

- Configure início no gerenciador de arquivos/biblioteca.
- Ative o navegador de biblioteca do SimpleUI e sua visualização plana de livros.
- Use mosaico de capas, **3 colunas e 2 linhas** em retrato, legendas de título e autor e indicadores de progresso.
- Configure a pasta de livros como raiz da biblioteca ou a função de visualização plana; não apresente a raiz inteira do armazenamento como se fosse uma estante.
- Ative abas de autores, séries e etiquetas. Agrupe séries somente com metadados coerentes.
- Teste tanto uma inicialização nova quanto o retorno de um livro. Uma preferência salva ou migração executada uma vez pode não impedir o navegador de voltar à raiz real depois.
- Adicione atalhos de biblioteca, coleções, ZenPM, catálogos, configurações e energia. Um painel privado é opcional e exige configuração própria.

Mantenha habilitada apenas uma interface substituta principal. Para remover componentes antigos, faça uma lista do que está obsoleto: não apague assets, diretórios de trabalho ou binários apenas porque parecem estranhos.

## 3. Leitura de texto

Abra um EPUB e escolha uma fonte instalada legalmente. O perfil desta receita usa família `Readerly R` quando disponível, tamanho **23**, entrelinha **110%**, margens laterais **30** e superior/inferior **15** nas unidades do KOReader. Uma fonte livre compatível pode ser usada no lugar.

Defina os valores como padrão pelos controles da versão instalada. Ajuste barra de progresso, paginação, gestos e orientação pela interface. Um livro que já possui opções próprias pode manter overrides: revise-o separadamente. Ao copiar preferências entre aparelhos, copie só uma lista explícita de opções de leitura, nunca o arquivo completo de configurações ou a pasta de histórico.

## 4. HQs e documentos de página fixa

Use CBZ/CBR/PDF legíveis sem proteção, com páginas e créditos válidos. Comece com ajuste de página inteira, sem reflow e sem recorte automático. O zoom manual permanece disponível. Se desejar uma área de página maior, desative o rodapé **nesse perfil**, não em todos os romances.

Salve essas opções como padrão por tipo/perfil conforme os recursos da versão instalada. Não aplique margens e fonte de EPUB a uma HQ. Teste pelo menos uma virada de página sem precisar ajustar o zoom novamente.

## 5. Wallpapers e capinha

Prepare imagens para **1072 × 1448**, escala de cinza, com separação tonal forte. Coloque-as em uma pasta própria de screensavers, fora da árvore dos livros. Escolha imagem aleatória/rotação e, se desejado, ciclo alfabético no KOReader. Não crie um serviço de fundo para algo que o leitor já oferece.

Na capinha magnética, mantenha o sensor habilitado e configure o desbloqueio do screensaver sem gesto adicional, se essa for a preferência. Teste fechar por alguns segundos e reabrir. O caminho do sensor depende do modelo; não escreva em um caminho copiado de outro dispositivo.

## 6. Plugins, lojas e jogos

Instale apenas versões compatíveis pelo ZenPM ou pela fonte oficial. OPDS faz parte do KOReader; adicione catálogos públicos/autorizados pelos próprios menus. Bookdrop, Sudoku e 2048 são exemplos opcionais, não requisitos de leitura.

Confirme que cada **botão** abre o plugin, que a loja carrega seu catálogo e que cada jogo inicia. Plugin instalado no disco não comprova funcionamento. Cadastre contas de catálogos autenticados localmente no cliente; não coloque login em JSON, shell, issue ou documentação pública.

## 7. Encerrar a fase USB

Finalize as cópias, sincronize e ejete com segurança. O modo de armazenamento USB impede parte dos testes de runtime. Só depois valide leitura, suspensão, capinha e rede privada usando o [checklist](VALIDATION.md).

## 8. Menu de lançamento e manutenção

Mantenha no KUAL somente entradas úteis e compatíveis: abrir KOReader, conectar rede privada quando configurada, backup local opcional e manutenção/MRInstaller. Os nomes são escolhas da interface, não funções que este repositório instala. Não remova os componentes do jailbreak ou de recuperação para simplificar o menu.

Depois de iniciar, a operação cotidiana deve acontecer pelo KOReader/SimpleUI. O [guia de rede](NETWORK-AND-PANEL.md) explica como o fluxo de Wi-Fi, modo avião e reconexão usa o gerenciador nativo; o [guia de paridade](PARITY-AND-MAINTENANCE.md) explica a replicação segura entre modelos.

## 9. Atualizar sem perder o resultado

Registre versões e ajustes antes da atualização, preserve dados privados fora do checkout público e instale uma release compatível de cada componente. Revise patches locais contra a nova fonte: se a correção já existir upstream, remova o patch redundante. Teste novamente biblioteca plana, seis capas, leitura, coleções, lojas, capinha, saída/reabertura e rede. Nunca clone o backup autenticado de um aparelho no outro.
