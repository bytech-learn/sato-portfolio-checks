"""ページの中のリンク先（同じリポジトリの .html）があるかを確かめる。ないものがあれば失敗にする"""
import pathlib
import re
import sys

missing = []
for page in sorted(pathlib.Path(".").glob("*.html")):
    text = page.read_text(encoding="utf-8")
    links = re.findall(r'href="([^"#:]+\.html)"', text)
    print(f"--- {page} のリンクを確かめます（{len(links)}件）")
    for link in links:
        if pathlib.Path(link).exists():
            print(f"OK   {page} → {link}")
        else:
            print(f"なし {page} → {link}")
            missing.append((page, link))

print()
if missing:
    for page, link in missing:
        print(f"エラー: {page} のリンク先 {link} が見つかりません")
    sys.exit(1)
print("リンク切れはありません")
