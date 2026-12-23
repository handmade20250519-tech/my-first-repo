import json, re, statistics, subprocess, sys, time, urllib.parse
D = "/tmp/claude-0/s/545190752136/scratchpad/minne"
CJ = D + "/cj.txt"
def get(q):
    u = "https://minne.com/category/saleonly?q=" + urllib.parse.quote(q)
    out = subprocess.run(["curl", "-sL", "-c", CJ, "-b", CJ, "-A", "Mozilla/5.0", u], capture_output=True, text=True).stdout
    return out
rows = []
for q in sys.argv[1:]:
    h = get(q)
    tot = re.search(r'"totalCount":(\d+)', h)
    items = re.findall(r'"productName":"((?:[^"\\]|\\.)*)","saleFlg":(?:true|false),"sellingType":"[A-Z_]*","price":(\d+).*?"nickName":"((?:[^"\\]|\\.)*)","reviewHistogram":\{"__typename":"ReviewHistogram","reviewsCount":(\d+)', h)
    prices = [int(p) for _, p, _, _ in items]
    revs = sorted({(c, int(r)) for _, _, c, r in items}, key=lambda x: -x[1])
    med = statistics.median(prices) if prices else 0
    many = sum(1 for c, r in revs if r >= 100)
    print(f"## {q}  件数={tot.group(1) if tot else '?'}  1ページ目{len(items)}件  値段中央={med:.0f}円 ({min(prices) if prices else 0}〜{max(prices) if prices else 0})  レビュー100以上の作家={many}/{len(revs)}")
    for n, p, c, r in items[:6]:
        print(f"   {p}円 | {c} (レビュー{r}) | {n[:50]}")
    time.sleep(2)
