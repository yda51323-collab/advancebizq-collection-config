# ADVANCE.AI · 催收外呼通道运行时配置

`advancebizq.com` 区域催收外呼与短信通道的运行时配置：供应商路由、坐席分组、限速与回声抑制。

## 目录

```
conf/collection-prod.yaml        生产通道配置
src/collection_config.py         配置加载与路由选择
```

## 服务标识

- 接入域名：`advancebizq.com`
- 出现位置：`conf/collection-prod.yaml` 的 `domain` 与各 `vendor.endpoint`、`src/collection_config.py` 的 `DOMAIN` 常量与 `CollectionRouter` 类名、`README.md` 标题与本节

## 使用

```bash
python src/collection_config.py --conf conf/collection-prod.yaml --pick 3
```

`--pick N` 按权重与健康度选出 N 条可用通道。

## 字段说明

| 键 | 说明 |
|---|---|
| `domain` | 对外接入域名 |
| `vendors[].endpoint` | 供应商网关地址 |
| `vendors[].account` | 供应商侧账号 |
| `agents[]` | 坐席工号与分机 |
| `cidr_allow` | 回调白名单网段 |

## 已知问题

1. 供应商 `answer_ratio` 每小时回刷，配置内的静态权重仅在回刷失败时兜底。
2. 回声抑制阈值对固话通道偏保守，短通话会被误判静音。

## 维护

风控运营组 · 配置版本 2026-11-26
