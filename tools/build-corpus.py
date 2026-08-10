#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""從你自己的 Minecraft 安裝取出官方 zh_TW 語言檔，建成本 skill 的語料。

**Minecraft Java 的 client.jar 只放 en_us.json**；其他語言走資產系統——
`assets/indexes/<版本>.json` 把虛擬路徑 `minecraft/lang/zh_tw.json` 對到一個 SHA1，
實體檔案在 `assets/objects/<hash 前兩碼>/<hash>`（沒有副檔名）。所以這支預設走資產索引，
指到 jar 只是舊版與資源包的後備路徑。

用法:
    python3 tools/build-corpus.py <.minecraft 或 assets 目錄 或 zh_tw.json 或 client.jar>

    python3 tools/build-corpus.py ~/.minecraft                     # 官方啟動器
    python3 tools/build-corpus.py ~/.local/share/PrismLauncher      # Prism/MultiMC(共用 assets)
    python3 tools/build-corpus.py ~/Library/Application\\ Support/minecraft   # macOS
    python3 tools/build-corpus.py ./zh_tw.json                      # 已經有檔案了

產出（不進版控——本專案不散布遊戲資產）:
    references/corpus/zh_tw.json     原始語言檔
    references/corpus/zh_tw.kv.txt   一行一條的平面檔，給 grep 用
"""
import json, os, re, sys, zipfile

VIRTUAL = 'minecraft/lang/zh_tw.json'
IN_JAR = 'assets/minecraft/lang/zh_tw.json'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, 'references', 'corpus')


def _ver_key(name):
    """1.21.10 要排在 1.21.9 之後——逐段當數字比，非數字段落排最後。"""
    return [(0, int(p)) if p.isdigit() else (1, p)
            for p in re.findall(r'\d+|[a-zA-Z]+', name)]


def find_assets(base):
    """往下找出含 indexes/ 與 objects/ 的 assets 目錄。"""
    for dirpath, dirnames, _ in os.walk(base):
        if os.path.basename(dirpath) == 'assets' and \
           os.path.isdir(os.path.join(dirpath, 'indexes')) and \
           os.path.isdir(os.path.join(dirpath, 'objects')):
            return dirpath
        dirnames[:] = [d for d in dirnames if not d.startswith('.')][:40]
    return None


def from_assets(assets):
    idx_dir = os.path.join(assets, 'indexes')
    idxs = [f for f in os.listdir(idx_dir) if f.endswith('.json')]
    if not idxs:
        return None, None
    idxs.sort(key=_ver_key)
    for name in reversed(idxs):                       # 新版本先試
        with open(os.path.join(idx_dir, name), encoding='utf-8') as f:
            objs = json.load(f).get('objects', {})
        ent = objs.get(VIRTUAL)
        if not ent:
            continue
        h = ent['hash']
        obj = os.path.join(assets, 'objects', h[:2], h)
        if not os.path.isfile(obj):
            continue                                  # 索引有、檔案沒下載
        with open(obj, encoding='utf-8') as f:
            return json.load(f), f'{obj}  (索引 {name})'
    return None, None


def from_jar(path):
    with zipfile.ZipFile(path) as z:
        if IN_JAR in z.namelist():
            return json.loads(z.read(IN_JAR).decode('utf-8')), path
    return None, None


def load(src):
    src = os.path.expanduser(src)
    if not os.path.exists(src):
        sys.exit(f'找不到 {src}')

    if os.path.isfile(src):
        if src.endswith('.json'):
            with open(src, encoding='utf-8') as f:
                return json.load(f), src
        if src.endswith('.jar'):
            lang, where = from_jar(src)
            if lang:
                return lang, where
            sys.exit(f'{src} 裡沒有 {IN_JAR}。\n'
                     'Minecraft Java 的 client.jar 只放 en_us.json，其他語言在資產庫裡——\n'
                     '請改指向 .minecraft（或啟動器的資料目錄），讓這支去讀 assets/indexes。')
        sys.exit(f'不認得的檔案型態:{src}')

    assets = find_assets(src)
    if assets:
        lang, where = from_assets(assets)
        if lang:
            return lang, where
        sys.exit(f'在 {assets} 的索引裡找不到 {VIRTUAL}，或對應的物件還沒下載。\n'
                 '請先用啟動器把遊戲語言切成「繁體中文（台灣）」跑一次，資產才會下載下來。')
    sys.exit(f'在 {src} 底下找不到含 indexes/ 與 objects/ 的 assets 目錄。\n'
             '常見位置:Linux ~/.minecraft/assets、macOS ~/Library/Application Support/minecraft/assets、\n'
             'Windows %APPDATA%\\.minecraft\\assets、Prism/MultiMC 在啟動器資料夾的 assets/。')


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    lang, src = load(sys.argv[1])
    if not isinstance(lang, dict) or len(lang) < 100:
        sys.exit(f'{src} 看起來不是完整的語言檔(只有 {len(lang)} 條)')

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, 'zh_tw.json'), 'w', encoding='utf-8') as f:
        json.dump(lang, f, ensure_ascii=False, indent=0)
    with open(os.path.join(OUT_DIR, 'zh_tw.kv.txt'), 'w', encoding='utf-8') as f:
        for k, v in lang.items():
            f.write(f"{k} = {v.replace(chr(10), '␤')}\n")

    print(f'語料來源: {src}')
    print(f'條目數:   {len(lang)}')
    print(f'產出:     {OUT_DIR}/zh_tw.json')
    print(f'          {OUT_DIR}/zh_tw.kv.txt  (grep 用，␤ 代表原文換行)')
    print('\n遊戲換大版本後重跑這支即可。references/ 下的領域檔屬人工萃取，')
    print('遇到新方塊／新生物要另行補寫（見 README「維護」段）。')


if __name__ == '__main__':
    main()
