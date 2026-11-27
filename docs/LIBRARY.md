# Biblioteca, capas e automação

## Separar armazenamento de apresentação

Uma biblioteca deve mostrar livros, não todos os arquivos do dispositivo. O navegador pode manter pastas técnicas fisicamente presentes e **ocultá-las da estante**.

Exclua da indexação diretórios de aplicativos, extensões, pacotes de instalação, screenshots e screensavers. Arquivos de interface como Python, SVG, Lua e documentação de plugins não são livros. A exclusão deve valer para biblioteca normal, busca, abas de metadados, coleções e histórico.

Mantenha livros exclusivos do leitor Amazon, protegidos ou sem formato suportado fora do KOReader. Preserve os originais para o aplicativo Amazon. Extensão de arquivo sozinha não prova que ele é legível: abra o contêiner e teste no leitor. Não automatize conversão de conteúdo protegido.

Pastas vazias podem ter função legítima. Para ocultá-las, confirme ausência de descendentes legíveis com limites de profundidade/quantidade e cache por alteração da pasta. Em erro de IO ou limite excedido, prefira não afirmar que a pasta está vazia. Não faça exclusão recursiva para resolver um problema visual.

## Importar um livro

1. Use arquivo próprio, comprado em formato compatível ou disponibilizado legalmente pelo autor/editor/biblioteca.
2. Confirme título, autoria e edição. Não confunda tradução, organização e autoria.
3. Escolha uma edição/idioma por vez; não baixe duplicatas automaticamente.
4. Valide o EPUB como ZIP e verifique OPF, conteúdo e imagem de capa. Para CBZ, verifique páginas e, quando disponível, ComicInfo.
5. Preserve a capa existente; complete somente a ausente com uma imagem real e apropriada para a edição.
6. Registre autor, título, idioma, assuntos e série/número apenas quando verificados.
7. Atualize o índice de informações e capas pelo mecanismo suportado da versão instalada.
8. Confira o livro em Autores, Séries/Etiquetas e Coleções. Abra o arquivo e vire uma página.

Sidecars com metadados não garantem que a interface já atualizou seu banco de informações. Reindexe somente os itens afetados; não limpe todo o cache de capas como primeira tentativa. Preserve IDs, progresso, marcações e anotações.

## Coleções e futuro automático

Configure coleções de pasta com varredura ao abrir, quando suportado. Use as abas nativas de autores, séries e etiquetas derivadas do índice para acompanhar novos títulos. Isso não é o mesmo que prometer uma coleção personalizada nomeada para cada autor futuro.

Ao importar coleções programaticamente, use a API nativa. Os campos de ordenação devem ser numéricos; preserve a ordem manual e normalize apenas valores ausentes/inválidos. Uma coleção sem ordem pode quebrar a abertura do diálogo.

Defina uma rotina de importação: validar arquivo → completar metadados/capa → atualizar índice → atualizar associação em coleções → verificar na interface. Cache deve reagir a mudanças, não depender de um marcador que rodou só no primeiro dia.

O exemplo `examples/book_filter.py` é apenas uma política demonstrativa de caminhos/extensões. Ele não detecta DRM, não converte livros e não instala um indexador.
