# Mesmo resultado com assistência de IA

[English](en/AI-WORKFLOW.md) · **Português (Brasil)** · [Início](../README.pt-BR.md)


A IA auxilia inventário, comparação de preferências e validação. Não substitui compatibilidade do dispositivo nem um teste físico. O [caminho manual](MANUAL.md) continua disponível e não exige conta de IA.

## Preparação privada

Use uma pasta privada fora de qualquer repositório público para backups e inventários. Forneça ao agente somente acesso necessário ao aparelho e instruções explícitas. Autentique serviços pelos mecanismos locais do cliente, não por prompts salvos ou arquivos públicos.

## Prompt inicial genérico

```text
Configure um Kindle já desbloqueado com KOReader e SimpleUI.
Primeiro identifique modelo, firmware, arquitetura e volume USB.
Leia a configuração atual antes de alterar. Preserve livros, anotações e progresso.
Use versões oficiais compatíveis e prefira USB para preparação.
Quero grade de 3 colunas por 2 linhas, título/autor/progresso,
biblioteca plana, abas de autores/séries/assuntos, capas reais,
HQs com perfil separado e wallpapers fora da biblioteca.
Não copie identidades de rede ou contas de outro aparelho.
Apresente evidências reais; não trate teste simulado como teste no Kindle.
```

## Trabalhar em dois modelos

Passe os perfis públicos deste repositório, não um backup completo de outra pessoa. Peça uma lista permitida de preferências compartilháveis: fonte, tamanho, espaçamento, margens, paginação e gestos que não contêm caminhos ou ações privadas. Preserve a capacidade de ajustes individuais posteriores.

Quando houver agentes paralelos, divida por propriedade de arquivos: um para biblioteca, um para interface e um para rede/energia. **Um único responsável reinicia a aplicação.** Vários agentes não devem editar o mesmo banco ou iniciar KOReader ao mesmo tempo.

## Evidência exigida

- Cópias conferidas por hash, sem imprimir arquivos privados.
- Metadados de amostra verificados, incluindo imagem real de capa.
- Captura da interface local mostrando seis livros e autores; mantenha-a privada.
- Abrir Coleções, catálogos e loja; testar leitura e virada de página.
- Fechar/reabrir capinha e confirmar sinal do sensor **e** retorno da interface.
- Quando aplicável, reconectar a rede privada após suspensão.

Para recarregar patches, espere o processo leitor **e o wrapper antigo** encerrarem completamente antes de iniciar uma única instância. O cleanup tardio do wrapper anterior pode interferir na nova instância.

## Prompt para publicação

```text
Escreva documentação nova e genérica em uma pasta isolada.
Não copie backups, logs, fotos de tela, bancos, credenciais,
estados de rede, livros, histórico ou configuração real dos aparelhos.
Inclua instruções manuais, exemplos com placeholders e limitações verificadas.
Revise todos os arquivos, nomes, metadados Git e o primeiro commit antes de publicar.
```

Não publique transcrições de conversa. A versão pública deve explicar o método, não reconstruir a vida de quem usa os aparelhos.
