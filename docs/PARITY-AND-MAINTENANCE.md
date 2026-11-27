# Dois aparelhos iguais, sem clonar pessoas

[English](en/PARITY-AND-MAINTENANCE.md) · **Português (Brasil)** · [Início](../README.pt-BR.md)


Objetivo: compartilhar apresentação e padrões de leitura, **não** compartilhar contas, histórico ou identidade de rede. Modelos diferentes continuam precisando de pacotes e caminhos de hardware próprios.

## Matriz de sincronização

| Compartilhar por lista permitida | Preservar em cada dispositivo |
|---|---|
| Grade 3 × 2, legendas e indicadores | Livros, capas específicas e anotações |
| Fonte disponível, tamanho, margens, entrelinha | Posições e tempo de leitura |
| Opções do rodapé e gestos genéricos | Contas, cookies e credenciais |
| Atalhos e plugins compatíveis | Estado da rede privada e identificadores |
| Política de indexação e perfil de HQ | Wallpapers e escolhas individuais |

## Sem IA: repetir pela interface

1. No aparelho de referência, anote apenas os ajustes de aparência e leitura. Não exporte o arquivo completo de configurações.
2. No segundo, confirme modelo, firmware, ABI e versões dos plugins.
3. Instale as mesmas fontes somente se a licença permitir. Uma preferência apontando para uma fonte ausente pode usar fallback e parecer diferente.
4. Replique biblioteca de seis capas, título, autor e progresso. Ajuste escala na tela real, não apenas pelo número de pixels.
5. Em um EPUB de teste, confira fonte, margens, entrelinha, paginação e rodapé. Salve padrões pelos controles nativos.
6. Em uma HQ, confira o perfil separado de página inteira. Não aplique ajustes de texto refluível a páginas fixas.
7. Compare menus, coleções, lojas, rede e jogos. Abra os botões reais.
8. Verifique saída e reabertura normal, fechar/abrir capinha e retorno à biblioteca. Preserve os dados particulares.

## Com IA ou script: comparação controlada

Use uma allowlist de chaves de leitura/apresentação, não um dump completo. Compare também tipo e estrutura Lua, disponibilidade das fontes e versão/estado dos plugins. O método usado nesta configuração conferiu 50 preferências de leitura, 10 opções de estilo, oito registros comuns de plugins e três arquivos de código de rede. Isso é evidência de paridade dessa seleção, não de equivalência de todos os bytes ou testes físicos de cada recurso.

**Cuidado com JSON:** uma tabela Lua com índices numéricos incluindo zero pode virar objeto JSON com chaves string. Ela pode parecer igual em um diff JSON e quebrar ordenação no leitor. Preserve a serialização Lua nativa ou normalize explicitamente apenas os índices esperados; compare os tipos depois. Não importe Lua de fontes não confiáveis: carregar esse formato executa código.

Migrações devem ser pequenas, idempotentes e preservar alterações individuais posteriores. Antes de alterar arquivos, copie somente os arquivos afetados para backup privado no computador. Depois confirme hashes, estrutura e efeito real no leitor.

## Biblioteca única e coleções

A visualização principal deve incluir todos os livros legíveis daquele aparelho. Autores, séries e assuntos são outras formas de navegar a mesma biblioteca. Uma coleção temporária de novidades é opcional; removê-la não deve apagar seus livros nem excluir suas associações por assunto.

Ao remover uma coleção, use a API nativa e confira primeiro que todos os itens estão na biblioteca geral. Não confunda remover associação, apagar arquivo e ocultar um formato incompatível.

## Recarregar sem tela branca

1. Salve o trabalho do leitor.
2. Prefira a saída normal.
3. Se uma manutenção exigir reinício controlado, aguarde terminar **o processo leitor e o wrapper que o lançou**.
4. Confirme que não restou instância antiga antes de iniciar exatamente uma nova.
5. Verifique que o livro ou a biblioteca voltou e que a posição permanece.

O wrapper pode demorar para restaurar serviços depois que o leitor sai. Abrir outra instância nesse intervalo pode deixar uma tela vazia. Processos auxiliares do leitor, por si só, não significam leitores duplicados.

## Arquivos antigos e manutenção futura

- Mantenha arquivos técnicos fora da apresentação, sem apagar dependências.
- Remova somente componentes inventariados como obsoletos, depois de preservar o necessário no computador.
- Atualize índices/capas somente dos itens afetados; não zere bancos para resolver uma capa ausente.
- Reaplique patches somente se ainda forem necessários na versão nova; confira o diff e o código upstream antes.
- Identifique volume e dispositivo novamente após reconectar USB; não continue a escrever em montagem antiga.
- Não mantenha capturas, relatórios ou backups reais dentro do checkout público.
