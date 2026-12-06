"""Odysee API 示例（Odysee API in Python）。

  python main.py search bitcoin --out videos.csv # 搜视频 / search videos
  python main.py tag science --out tag.csv       # 标签内容 / tag
  python main.py trending --out trending.csv     # 热门 / trending
"""
import argparse

from everyinfra import fetch, report

SORTS = ["newest", "popular"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜视频 / search videos")
    s.add_argument("keyword")
    t = sub.add_parser("tag", help="标签下的内容 / content under a tag")
    t.add_argument("tag")
    t.add_argument("--sort", choices=SORTS, help="newest / popular")
    tr = sub.add_parser("trending", help="平台热门 / trending")
    for x in (s, t, tr):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "tag":
        params = {"tag": a.tag, **({"sort": a.sort} if a.sort else {})}
        rows, charged = fetch("tag", params)
    else:
        rows, charged = fetch("trending", {})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()
