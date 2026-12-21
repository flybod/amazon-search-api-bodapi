# 用 Bodapi Amazon Search API 按关键词查找商品

Bodapi 的 Amazon Search API 为应用提供一个按搜索词查询 Amazon 商品列表的 REST 接口。电商团队可以将它接入商品发现或类目研究流程，再根据实际响应设计自己的筛选与记录逻辑。

接口文档标记为 `GET /api/v1/amazon/search`，并提供 Gateway 请求示例。鉴权通过 `X-Bodapi-Key` 请求头完成。官方页面列出的查询参数包括 `query`、`domain`、`device`、`sort_by`、`pages`、`start_page` 和 `light_request`。

## 适用场景

- 根据关键词启动商品发现或选品研究。
- 按目标 Amazon 域名和设备参数构造搜索请求。
- 将接口响应接入团队自己的分析、存档或监控流程。

这些是可能的集成方式，不是接口保证返回特定的价格、评价、商品链接或排名字段。公开文档没有展示响应 Schema；请在 Bodapi Playground 登录后运行请求，以确认实际返回字段。

## 请求示例

```bash
export BODAPI_API_KEY="your_api_key"
curl -G 'https://gateway.bodapi.com/api/amazon/v1/api-v1-amazon-search' \\
  -H "X-Bodapi-Key: ${BODAPI_API_KEY}" \\
  --data-urlencode 'pages=1' \\
  --data-urlencode 'query=Pride and prejudice' \\
  --data-urlencode 'device=desktop' \\
  --data-urlencode 'domain=com' \\
  --data-urlencode 'sort_by=bestsellers' \\
  --data-urlencode 'start_page=1' \\
  --data-urlencode 'light_request=true'
```

`Pride and prejudice`、`desktop`、`com`、`bestsellers` 和 `true` 均来自官方请求示例或参数示例。所有查询参数在文档中标记为可选；API Key 请求头为必填。

## 如何使用真实响应

运行请求后，请把实际响应粘贴到 [`examples/response-capture.template.json`](../../examples/response-capture.template.json) 的 `response_body` 字段，或使用 [`fetch_sample.py`](../../examples/fetch_sample.py) 将响应保存到本地文件。该脚本不会把响应上传到 GitHub。

目前公开文档只说明 `200 OK` 表示请求成功并返回端点响应载荷，没有列出载荷字段。本仓库不提供虚构的业务字段或模拟的响应样例。

## 费用与开始使用

端点页面显示每次调用消耗 1 credit。官方 Amazon 套餐页在 2026-12-21 显示：免费试用 31 天、100 credits；PRO 为 `$99/月`、20,000 credits；ULTRA 为 `$199/月`、50,000 credits。额度和价格可能变化，请查看[官方套餐页](https://bodapi.com/apis/amazon/plans)。

[查看 Amazon Search API 文档](https://bodapi.com/apis/amazon/v1/api-v1-amazon-search) · [查看 Amazon API 产品页](https://bodapi.com/apis/amazon) · [联系 Bodapi](https://bodapi.com/contact)

## 使用边界

Amazon 是其权利人的商标。本页介绍 Bodapi 提供的 API，不代表 Amazon 对 Bodapi 或本项目的背书。
