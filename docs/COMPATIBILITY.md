# Compatibilidade

[English](en/COMPATIBILITY.md) · **Português (Brasil)** · [Início](../README.pt-BR.md)


| Item | Paperwhite 4 | Básico 2022 / KT5 |
|---|---|---|
| Geração | 10ª | 11ª |
| Conector | Micro-USB | USB-C |
| Área visível usada nesta receita | 1072 × 1448 | 1072 × 1448 |
| Interface | KOReader + SimpleUI | KOReader + SimpleUI |
| Perfil | `profiles/paperwhite4.json` | `profiles/basic2022.json` |

Mesmo tamanho de tela não significa o mesmo hardware. Controlador de toque, caminho do sensor magnético, kernel, stride do framebuffer e capacidade de suspensão variam. Não copie comandos de eventos de entrada de um modelo para o outro.

## Antes de modificar

1. Identifique o modelo e o firmware pela interface do Kindle e pelo guia de compatibilidade do projeto de jailbreak.
2. Confirme que jailbreak e KUAL já funcionam. Este repositório não ensina a contornar modelos/firmwares não suportados.
3. Consulte as [instruções de instalação do KOReader para Kindle](https://github.com/koreader/koreader/wiki/Installation-on-Kindle-devices). Selecione o pacote indicado para **seu firmware e ABI**. Não escolha apenas pelo nome do modelo.
4. Faça um backup local privado de livros, sidecars, configurações, anotações e extensões antes de substituir uma instalação.
5. Verifique espaço livre e bateria. USB-C não garante, por si só, determinada taxa de transferência.

Na configuração de referência, o pacote KOReader `kindlehf` foi utilizado com firmware compatível. Isso não autoriza utilizá-lo em qualquer Kindle. Não há necessidade de atualizar firmware apenas para igualar a aparência dos aparelhos.

## O que pode ser compartilhado

Compartilhe **preferências de apresentação**, seleção de plugins, regras de organização e fontes com licença adequada. Preserve separadamente para cada aparelho: livros pessoais, anotações, progresso, credenciais de serviços, identidade Tailscale e configuração privada do painel.

## Jailbreak usado na referência

Os dois modelos já estavam desbloqueados com **WinterBreak**, confirmado em registros privados de chaves de desenvolvedor. Os logs não são publicados. WinterBreak, Hotfix, KUAL e KOReader são camadas diferentes. Veja o [roteiro completo](BUILD-THIS-SETUP.md) para entender a ordem e repetir somente o caminho compatível com seu firmware.
