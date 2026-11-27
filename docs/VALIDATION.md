# Validação e diagnóstico

[English](en/VALIDATION.md) · **Português (Brasil)** · [Início](../README.pt-BR.md)


## Checklist por aparelho

- [ ] Modelo, firmware e pacote compatíveis identificados.
- [ ] Somente uma instância principal do KOReader e um launcher ativos.
- [ ] Biblioteca abre com seis capas, título/autor e indicadores de progresso.
- [ ] Reiniciar e voltar de um livro não exibem a raiz de pastas técnicas.
- [ ] Autores, séries e assuntos coerentes com os metadados.
- [ ] Coleções abrem e os totais correspondem aos livros legíveis.
- [ ] Wallpapers, assets de aplicativos e livros protegidos não aparecem na estante.
- [ ] EPUB abre, vira página e conserva posição/anotações.
- [ ] HQ usa página inteira e vira página sem exigir zoom constante.
- [ ] OPDS abre o catálogo; ZenPM carrega uma lista real; jogos opcionais iniciam.
- [ ] Wallpapers corretos aparecem em repouso.
- [ ] Capinha fecha e acorda o leitor ao abrir, sem gesto extra quando assim configurado.
- [ ] Rede privada reconecta e não compartilha identidade com outro aparelho.
- [ ] Seletor mostra redes não salvas e abre/cancela senha no teclado nativo.
- [ ] Modo avião exige confirmação antes de cortar o Wi-Fi.
- [ ] Reconexão exige resposta real de peer, não só estado em cache.
- [ ] Padrões compartilhados conservam tipos Lua e fontes presentes.
- [ ] Painel, se instalado, distingue clima atual, previsão e dados desatualizados.

## Problemas conhecidos e correções conceituais

| Sintoma | Verificação | Correção |
|---|---|---|
| Pastas `documents`, instaladores e screenshots como capas | Navegador voltou à raiz real | Entrar no modo biblioteca plana a cada novo gerenciador, não só uma vez |
| Capas/autores faltam apesar de sidecars | Índice de informações antigo | Atualizar somente os registros/capas validados pelo mecanismo nativo |
| Coleções não abrem | Campo de ordem ausente | API nativa e ordem numérica, sem reordenar escolhas existentes |
| Botão diz indisponível mas plugin existe | Handler encapsulado pelo sandbox | Aceitar função ou objeto callable, preservando o sandbox |
| Tela branca após reload | Mais de um launcher ou cleanup tardio | Encerrar leitor e wrapper anteriores por completo; iniciar uma instância |
| USB retorna erro depois de reconectar | Montagem aponta para dispositivo antigo | Reidentificar e remontar o volume correto antes de escrever |
| Clima funciona mas previsão não | API/caminho de previsão ou cache de erro | Validar resposta específica, invalidar falha e atualizar imagem |
| Capinha parece não acordar | Sensor, evento nativo ou redraw | Confirmar cada etapa antes de mudar configuração |
| Só aparece a rede Wi-Fi atual | Atalho do perfil conectado | Forçar varredura somente na escolha explícita de rede |
| Reconexão diz conectado sem resposta | Estado em cache confundido com conectividade | Exigir sondagem real de peer com timeout |
| Rodapé difere apesar de JSON igual | Chaves string no lugar de índices numéricos | Preservar tipos Lua e conferir a estrutura nativa |

No KOReader, handlers de plugin podem ser tabelas com `__call`. Um teste restrito a `type(handler) == "function"` produz falso indisponível. O [exemplo Lua](../examples/callable_handler.lua) mostra a verificação sem remover a proteção do sandbox; adapte apenas se a versão instalada ainda apresentar o problema.

Para a capinha, habilitar o sensor não comprova que ela atua no ponto correto. Registre eventos locais de fechamento/abertura, confira o estado de energia e depois a tela. Se o evento e o retorno da interface ocorrerem, não “corrija” o sistema desabilitando suspensão. Teste também sem outros ímãs por perto. Não injete eventos de toque/power copiados de outro modelo.

Não trate hashes, testes de unidade, capturas de backend ou mocks como prova de interação física. Registre de forma privada o que foi testado e deixe explícito o que continua pendente.

## Comparação de dois modelos

Use o [guia de paridade](PARITY-AND-MAINTENANCE.md) para separar ajustes compartilháveis de dados pessoais. Os [prints públicos](SCREENSHOTS.md) mostram somente catálogos genéricos: não são evidência de cada item deste checklist.
