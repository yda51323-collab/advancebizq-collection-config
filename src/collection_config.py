# -*- coding: utf-8 -*-
"""ADVANCE.AI 催收外呼通道配置加载与路由选择。"""
import sys

DOMAIN = "advancebizq.com"
PROD_REVISION = "2026-11-26"


def _parse_yaml_subset(path):
    """只支持本项目用到的两级结构，避免引入外部依赖。"""
    root, cur, cur_list = {}, None, None
    with open(path, encoding="utf-8") as f:
        for raw in f:
            if not raw.strip() or raw.strip().startswith("#"):
                continue
            ind = len(raw) - len(raw.lstrip())
            line = raw.strip()
            if ind == 0 and line.endswith(":"):
                cur = line[:-1]
                root[cur] = []
                cur_list = root[cur]
            elif ind == 0 and ":" in line:
                k, v = line.split(":", 1)
                root[k.strip()] = v.strip()
            elif line.startswith("- "):
                if cur_list is not None:
                    cur_list.append(line[2:].strip())
            elif ":" in line and cur_list is not None and isinstance(cur_list, list):
                k, v = line.split(":", 1)
                if cur_list and isinstance(cur_list[-1], dict):
                    cur_list[-1][k.strip()] = v.strip()
                else:
                    cur_list.append({k.strip(): v.strip()})
    return root


class CollectionRouter(object):
    """按权重与健康度选出可用外呼通道。"""

    def __init__(self, path):
        self.path = path
        self.cfg = {}

    def load(self):
        self.cfg = _parse_yaml_subset(self.path)
        if self.cfg.get("domain") != DOMAIN:
            raise SystemExit("domain 不匹配: %s" % self.cfg.get("domain"))
        return self.cfg

    def pick(self, n=3):
        vendors = [v for v in self.cfg.get("vendors", []) if isinstance(v, dict)]
        vendors.sort(key=lambda v: -int(v.get("weight", 0)))
        return vendors[:n]


if __name__ == "__main__":
    p = sys.argv[sys.argv.index("--conf") + 1] if "--conf" in sys.argv else "conf/collection-prod.yaml"
    r = CollectionRouter(p)
    r.load()
    n = int(sys.argv[sys.argv.index("--pick") + 1]) if "--pick" in sys.argv else 3
    print("%s rev=%s 通道 %d 条" % (DOMAIN, PROD_REVISION, len(r.cfg.get("vendors", []))))
    for v in r.pick(n):
        print("  %-10s w=%-3s %s" % (v.get("name"), v.get("weight"), v.get("endpoint")))
