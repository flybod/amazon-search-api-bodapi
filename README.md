# Bodapi Amazon Search API

使用 Bodapi Amazon Search API 按关键词发起 Amazon 商品搜索请求，并把响应接入选品研究、商品发现或内部监控流程。接口文档提供 GET 请求示例、可选查询参数和 API Key 鉴权方式。

Use the Bodapi Amazon Search API to search Amazon products by keyword and connect the response to product research, discovery, or internal monitoring workflows. The official docs provide a GET example, optional query parameters, and API-key authentication.

**接口文档 / API docs:** [Amazon Search API](https://bodapi.com/apis/amazon/v1/api-v1-amazon-search)

**Bodapi Amazon 产品页 / Product page:** [Amazon API](https://bodapi.com/apis/amazon)

**套餐 / Pricing:** [Plans and pricing](https://bodapi.com/apis/amazon/plans)

**端点目录 / Endpoint guide:** [docu/README.md](docu/README.md)

## 快速开始 | Quick start

官方页面列出的接口名为 `GET /api/v1/amazon/search`。官方 cURL 示例使用下方的完整 Gateway URL。请以官方页面当前生成的请求为准。

The docs label the endpoint `GET /api/v1/amazon/search`. Their cURL example uses the full Gateway URL below. Follow the current request shown on the official page.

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

不要把 API Key 写入仓库、日志或公开截图。所有查询参数在公开文档中均标记为可选，`X-Bodapi-Key` 请求头为必填。

Do not commit an API key or expose it in logs or screenshots. The public docs mark all listed query parameters as optional and require the `X-Bodapi-Key` header.

## 请求参数 | Request parameters

| 参数 / Parameter | 类型 / Type | 文档示例 / Doc example |
|---|---|---|
| `pages` | string | `1` |
| `query` | string | `Pride+and+prejudice` |
| `device` | string | `desktop` |
| `domain` | string | `com` |
| `sort_by` | string | `bestsellers` |
| `start_page` | string | `1` |
| `light_request` | boolean | `true` |

## 产品与套餐 | Product and plans

Bodapi 将 Amazon 产品 API 描述为按搜索词查找商品列表。该端点页面当前显示每次调用消耗 1 credit。套餐页在 **2026-12-21** 显示：免费试用为 31 天、100 credits；PRO 为 `$99/月`、20,000 credits；ULTRA 为 `$199/月`、50,000 credits。价格和额度可能调整，请在使用前查看[官方套餐页](https://bodapi.com/apis/amazon/plans)。

Bodapi describes its Amazon API as searching Amazon for a list of products. The endpoint page currently lists a cost of 1 credit per call. On **2026-12-21**, the plans page showed a 31-day free trial with 100 credits, PRO at `$99/month` with 20,000 credits, and ULTRA at `$199/month` with 50,000 credits. Pricing and quotas can change; check the [official plans page](https://bodapi.com/apis/amazon/plans) before use.

## 示例模板 | Example templates

- [`examples/search-request.template.json`](examples/search-request.template.json)：使用官方文档参数的请求模板。 / Request template using documented parameters.
- [`examples/response-capture.template.json`](examples/response-capture.template.json)：记录真实请求与响应的空模板，不是 API 响应样例。 / Blank capture template for a real request and response; it is not an API response sample.
- [`examples/fetch_sample.py`](examples/fetch_sample.py)：用自己的环境变量 API Key 发起一次示例请求，并将真实响应保存到本地。 / Make one sample request with your own environment-variable API key and save the actual response locally.

公开 Playground 要求登录后运行。公开端点文档没有提供响应 Schema 或业务字段示例，因此本仓库不伪造返回 JSON。获得真实响应后，请先核对内容与 Bodapi 使用条款，再决定是否公开发布。

The public Playground requires sign-in to run. The public endpoint docs do not publish a response schema or business-field example, so this repository does not fabricate response JSON. Review the actual payload and Bodapi terms before publishing any response data.

## 目录 | Contents

- [中文端点介绍](docu/zh/amazon-search.md) / [Chinese endpoint guide](docu/zh/amazon-search.md)
- [English endpoint guide](docu/en/amazon-search.md)
- [全部端点文章 | All endpoint articles](docu/README.md)

## 关于商标 | Trademark

Amazon 及相关标识归其各自权利人所有。本仓库用于介绍 Bodapi 上的 API，不代表 Amazon 背书或与 Amazon 存在官方关联。Amazon and related marks belong to their respective owners. This repository describes an API offered through Bodapi and does not imply Amazon endorsement or affiliation.
