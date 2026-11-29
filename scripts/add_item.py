#!/usr/bin/env python3
"""Adiciona um resumo de patch ao feed RSS de um jogo, sem duplicar.

Uso:
  python3 scripts/add_item.py <jogo> <id_unico> <titulo> <link> <arquivo_resumo.md>

<jogo>: lol | wow | poe2 | wardogs | fc | futebol
<id_unico>: identificador estável do patch (ex.: lol-26.24, wow-hotfix-2026-11-27)
O resumo vai como texto (Markdown simples) na descrição do item.
Sai com código 3 se o id já existir (nada é alterado).
"""
import sys, os, html, datetime, re
from email.utils import format_datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAMES = {
    "lol": "League of Legends",
    "wow": "World of Warcraft",
    "poe2": "Path of Exile 2",
    "wardogs": "WARDOGS",
    "fc": "EA SPORTS FC",
    "futebol": "Futebol",
}
MAX_ITEMS = 30


def feed_path(game):
    return os.path.join(ROOT, "feeds", f"{game}.xml")


def empty_feed(game):
    name = GAMES[game]
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n<channel>\n'
        f"<title>{'Placares e notícias de futebol' if game == 'futebol' else 'Patch notes ' + name} — QG da Resenha</title>\n"
        "<link>https://github.com/ryancidrao70-commits/qg-patch-notes</link>\n"
        f"<description>{'Placares e notícias importantes dos principais times' if game == 'futebol' else 'Resumos em português dos patches de ' + name}</description>\n"
        "<language>pt-br</language>\n"
        "<!--ITEMS-->\n"
        "</channel>\n</rss>\n"
    )


def main():
    if len(sys.argv) != 6:
        print(__doc__)
        sys.exit(2)
    game, uid, title, link, summary_file = sys.argv[1:]
    if game not in GAMES:
        sys.exit(f"jogo inválido: {game}")
    path = feed_path(game)
    xml = open(path, encoding="utf-8").read() if os.path.exists(path) else empty_feed(game)
    if f"<guid isPermaLink=\"false\">{html.escape(uid)}</guid>" in xml:
        print(f"já existe: {uid}")
        sys.exit(3)
    summary = open(summary_file, encoding="utf-8").read().strip()
    now = format_datetime(datetime.datetime.now(datetime.timezone.utc))
    item = (
        "<item>\n"
        f"<title>{html.escape(title)}</title>\n"
        f"<link>{html.escape(link)}</link>\n"
        f"<guid isPermaLink=\"false\">{html.escape(uid)}</guid>\n"
        f"<pubDate>{now}</pubDate>\n"
        f"<description>{html.escape(summary)}</description>\n"
        "</item>\n"
    )
    head, tail = xml.split("<!--ITEMS-->\n", 1)
    items = re.findall(r"<item>.*?</item>\n", tail, flags=re.S)
    rest = re.sub(r"<item>.*?</item>\n", "", tail, flags=re.S)
    items = [item] + items[: MAX_ITEMS - 1]
    xml = head + "<!--ITEMS-->\n" + "".join(items) + rest
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(xml)
    print(f"adicionado: {uid} em feeds/{game}.xml")


if __name__ == "__main__":
    main()
