# qg-patch-notes

Resumos em português dos patch notes dos jogos do **QG da Resenha** (Discord).
O bot Readybot lê os feeds abaixo e posta cada resumo na sala do jogo.

| Jogo | Feed | Sala no Discord |
|---|---|---|
| League of Legends | `feeds/lol.xml` | #lol-chat |
| World of Warcraft | `feeds/wow.xml` | #wow-chat |
| Path of Exile 2 | `feeds/poe2.xml` | #poe2-builds |
| WARDOGS | `feeds/wardogs.xml` | #wardogs-chat |
| EA SPORTS FC | `feeds/fc.xml` | #fifa-chat |

## Como um resumo é adicionado

```
python3 scripts/add_item.py <jogo> <id_unico> "<titulo>" "<link oficial>" resumo.md
```

O script não duplica: se o `id_unico` já estiver no feed, ele sai com código 3 e não muda nada.

## Padrão do resumo

- Português do Brasil, direto, sem enrolação.
- Seções curtas com emoji: 🟢 Buffs, 🔴 Nerfs, 🟡 Ajustes, 🆕 Novidades, 🛠️ Correções (só as que existirem).
- Uma linha por campeão/classe/item: nome + o que mudou em poucas palavras.
- No máximo ~1500 caracteres (o Discord corta textos longos); o resto fica no link oficial.
