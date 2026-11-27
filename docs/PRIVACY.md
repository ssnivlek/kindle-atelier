# Privacidade e publicação

[English](en/PRIVACY.md) · **Português (Brasil)** · [Início](../README.pt-BR.md)


Este repositório foi escrito do zero como documentação genérica. Não é um export dos aparelhos ou do ambiente onde a configuração foi realizada.

## Fora do repositório

- Senhas, tokens, cookies, chaves SSH e credenciais de catálogo.
- Identidades/estado Tailscale, IPs, nomes de dispositivos e topologia privada.
- Seriais, identificadores de volume e configurações reais de Wi-Fi.
- Endereços, localização, pessoas, nomes de livros de uma biblioteca particular ou histórico de leitura.
- Backups, logs, screenshots de uso pessoal, bancos SQLite e sidecars reais.
- Livros, capas de terceiros, fontes e wallpapers temáticos sem licença de redistribuição.
- Transcrições de conversa, arquivos de configuração de agentes e prompts com dados privados.

O nome do proprietário do repositório e os metadados públicos do GitHub são naturalmente visíveis ao publicar. Commits usam o endereço noreply público da conta, não uma caixa de email pessoal.

## Fluxo recomendado

1. Crie uma pasta nova, fora dos diretórios privados de backup.
2. Escreva guias novos; use placeholders em vez de copiar e censurar arquivos de produção.
3. Adicione somente uma lista explícita de arquivos esperados.
4. Revise conteúdos, nomes e metadados Git antes do primeiro push.
5. Execute `tools/check_publication.py` e um scanner de segredos de sua escolha. Verificação automatizada é defesa adicional, não garantia absoluta.
6. Não reutilize um histórico Git que já tenha incluído dados privados.

O checker fornecido bloqueia arquivos não previstos, binários não revisados, emails, endereços IP literais, caminhos de usuário, chaves privadas e padrões comuns de tokens. Não procura segredos de contas reais nem acessa serviços. Não imprima valores encontrados: reporte apenas caminho e categoria.

A `.gitignore` é uma barreira auxiliar. Ela não remove arquivos já rastreados; confira sempre o conteúdo efetivo do commit.

## Imagens públicas

O verificador permite três capturas reais revisadas e duas demonstrações fictícias identificadas. As capturas reais são de OPDS, ZenPM e da página de navegação do painel, revisadas visualmente e sem metadados textuais. O painel exclui o rodapé de telemetria. O verificador exige hashes fixos: qualquer alteração exige nova revisão antes de atualizar a allowlist. Isso não substitui revisão humana da imagem. Nenhuma tela de biblioteca pessoal, rede, autenticação ou estados privados do painel foi incluída.

Também são permitidas duas demonstrações de layout geradas apenas com dados fictícios, identificadas como DEMO e fixadas por hash. Não devem ser descritas como prints reais. O gerador público não lê arquivos de aparelho, credenciais ou telemetria.
