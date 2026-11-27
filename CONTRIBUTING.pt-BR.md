# Como contribuir com o Kindle Atelier

[English](CONTRIBUTING.md) · **Português (Brasil)** · [Início](README.pt-BR.md)

São bem-vindas correções de documentação, notas de compatibilidade verificadas e exemplos genéricos originais. Este é um guia independente da comunidade, não um instalador universal.

## Antes de abrir um pull request

1. Mantenha guias em inglês e português brasileiro alinhados e os links de idioma funcionando.
2. Use um checkout isolado. Não inclua configurações reais, backups, logs, bancos, credenciais, identificadores de rede privada, livros ou histórico de leitura.
3. Documente modelo/firmware sem serial nem screenshots pessoais. Diferencie testes no aparelho de simulações.
4. Credite projetos originais e siga suas licenças. Não adicione código de terceiros ou binários sem conferir as condições de redistribuição.
5. Mantenha mudanças pontuais. Não troque a allowlist explícita por um curinga amplo.
6. Execute as verificações e revise o diff real e a identidade Git antes do commit.

```sh
python3 tools/check_publication.py
python3 tools/validate_profiles.py
git diff --check
```

Use um scanner de segredos nos arquivos e no histórico antes da publicação. Só são permitidos os três PNGs genéricos revisados e fixados por hash. Um novo print exige revisão visual de privacidade/direitos e inclusão explícita na allowlist; não publique uma tela pessoal para pedir censura depois.

Issues devem conter reprodução genérica, versões e a fonte pública relevante — nunca endpoints privados, links de autenticação ou tokens. Se credenciais forem commitadas por engano, interrompa a publicação, revogue-as pelo serviço correspondente e limpe o histórico antes de continuar; não cole os valores em uma issue.

Contribuições originais seguem a [licença MIT](LICENSE), sem substituir direitos upstream. Preserve os [agradecimentos](ACKNOWLEDGMENTS.pt-BR.md).
