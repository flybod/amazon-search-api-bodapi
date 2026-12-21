# 用一个 HTTP 请求搜索 Amazon 商品：Bodapi Amazon Search API 上手

做电商选品、商品发现或市场研究时，开发者经常需要把 Amazon 搜索结果接进自己的工具。自己维护搜索请求和数据处理流程，会占用不少开发时间。

Bodapi 提供了 Amazon Search API。它通过 REST 接口按关键词发起商品搜索请求，并支持传入站点域名、设备、排序方式等查询参数。本文用 cURL 和 Python 示例介绍基本接入方式，并给出几个可尝试的应用场景。

## 先发起一次请求

在 Bodapi 控制台创建 API Key，再把它放进环境变量。不要把密钥写进代码仓库。

```bash
export BODAPI_API_KEY="your_api_key"

curl -G 'https://gateway.bodapi.com/api/amazon/v1/api-v1-amazon-search' \
  -H "X-Bodapi-Key: ${BODAPI_API_KEY}" \
  --data-urlencode 'pages=1' \
  --data-urlencode 'query=Pride and prejudice' \
  --data-urlencode 'device=desktop' \
  --data-urlencode 'domain=com' \
  --data-urlencode 'sort_by=bestsellers' \
  --data-urlencode 'start_page=1' \
  --data-urlencode 'light_request=true'
```

这个请求使用了官方文档里的参数示例。把 `query` 换成你要搜索的关键词；需要时也可以调整 `domain`、`device`、`sort_by`、`pages`、`start_page` 和 `light_request`。公开文档将这些查询参数标记为可选，`X-Bodapi-Key` 请求头为必填。

官方端点页面显示的名称是 `GET /api/v1/amazon/search`，其 cURL 示例则使用上面的完整 Gateway URL。集成时请以[官方端点文档](https://bodapi.com/apis/amazon/v1/api-v1-amazon-search)展示的当前请求为准。

## 把搜索请求接进自己的程序

下面是使用 Python `requests` 的最小示例：

```python
import os
import requests

url = "https://gateway.bodapi.com/api/amazon/v1/api-v1-amazon-search"
headers = {"X-Bodapi-Key": os.environ["BODAPI_API_KEY"]}
params = {
    "pages": "1",
    "query": "Pride and prejudice",
    "device": "desktop",
    "domain": "com",
    "sort_by": "bestsellers",
    "start_page": "1",
    "light_request": "true",
}

response = requests.get(url, headers=headers, params=params, timeout=60)
response.raise_for_status()
data = response.json()
print(data)
```

程序先读取 API Key，再发送 GET 请求并解析 JSON。解析后先检查真实响应，再编写对应的数据模型或界面逻辑。

## 三个可以动手验证的搜索场景

以下关键词是用于构造请求的示例，不代表 API 已返回这些商品或字段。先从少量关键词试跑，查看真实响应，再决定是否把结果接入自己的工作流。

### 1. 做一个商品发现原型

把 `query` 改成你所在品类的候选商品词，例如 `wireless mechanical keyboard`。将请求结果交给内部原型展示，观察搜索流程是否满足团队的商品发现需求。

### 2. 比较不同搜索词的结果

准备几条意图不同的查询词，例如 `ceramic pour over coffee dripper` 和 `stainless steel travel mug`。分别发起搜索，并在自己的程序中按查询词保存原始响应，方便后续人工比较。

每次 API 调用都会消耗额度。先用少量关键词验证，再扩大查询集合。不要假设所有查询都会返回相同结构或相同数量的数据。

### 3. 生成团队内部的搜索记录

把业务团队提交的关键词作为 `query` 参数，将实际响应按请求时间和关键词保存在自己的存储中。后续可以基于真实存在的字段编写筛选、可视化或历史对比逻辑。若要定时运行，请自行控制调用频率和额度。

可以把多个关键词放进一个简单循环。下面的示例会逐个发送请求，并按查询词将原始 JSON 保存到本地文件。运行前确认你有可用额度；脚本不会假定响应中存在特定字段。

```python
import json
import os
import re
from pathlib import Path

import requests

URL = "https://gateway.bodapi.com/api/amazon/v1/api-v1-amazon-search"
API_KEY = os.environ["BODAPI_API_KEY"]
QUERIES = [
    "wireless mechanical keyboard",
    "ceramic pour over coffee dripper",
    "stainless steel travel mug",
]

output_dir = Path("amazon-search-results")
output_dir.mkdir(exist_ok=True)

for query in QUERIES:
    params = {
        "pages": "1",
        "query": query,
        "device": "desktop",
        "domain": "com",
        "sort_by": "bestsellers",
        "start_page": "1",
        "light_request": "true",
    }
    response = requests.get(
        URL,
        headers={"X-Bodapi-Key": API_KEY},
        params=params,
        timeout=60,
    )
    response.raise_for_status()
    payload = response.json()

    filename = re.sub(r"[^a-z0-9]+", "-", query.lower()).strip("-")
    (output_dir / f"{filename}.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Saved response for: {query}")
```

把本地响应目录加入 `.gitignore`，发布代码时不要意外提交 API Key 或未经检查的 API 数据。若需要把响应样例放到公开仓库，先核对 Bodapi 的使用条款，并移除敏感或不适合公开的内容。

## 先确认响应字段，再设计数据模型

公开端点文档说明，`200 OK` 表示请求成功并返回响应载荷，但没有公布业务字段 Schema。Bodapi Playground 需要登录后才能发送实时请求并查看响应。因此，接入初期建议先通过 Playground 或自己的 API Key 获取一份实际响应，再据此定义类型、数据库字段和异常处理逻辑。

不要先假设响应里一定包含价格、评论、商品链接或排名。先看真实响应，再决定下游功能，可以减少接口字段变化带来的返工。

## 费用与测试额度

截至 2026 年 12 月 21 日，Amazon Search API 页面显示每次调用消耗 1 credit。Bodapi 的 Amazon 套餐页列出 31 天、100 credits 的免费试用；PRO 为每月 99 美元、20,000 credits，ULTRA 为每月 199 美元、50,000 credits。价格和额度可能调整，开始测试前请查看[官方套餐页](https://bodapi.com/apis/amazon/plans)。

## 适合从小型原型开始

如果你正在构建商品发现、选品研究或内部电商数据工具，可以先用一组关键词验证请求参数、真实响应和下游流程，再决定是否扩大调用范围。

- [查看 Bodapi Amazon Search API 文档](https://bodapi.com/apis/amazon/v1/api-v1-amazon-search)
- [查看 Amazon API 产品页](https://bodapi.com/apis/amazon)
- [浏览中英双语接入指南与模板](https://github.com/flybod/amazon-search-api-bodapi)

Amazon 是其权利人的商标。本文介绍 Bodapi 提供的 API，不代表 Amazon 对 Bodapi 或相关项目的背书。

---

**发布说明：**本文基于 Bodapi 官方页面在 2026-12-21 展示的接口与套餐信息。发布前建议再次核对[接口文档](https://bodapi.com/apis/amazon/v1/api-v1-amazon-search)和[价格页面](https://bodapi.com/apis/amazon/plans)。