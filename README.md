# Odysee API

[English](#english) · [中文](#中文)

## English

This repo reads public Odysee data with Python or curl. You can search videos by keyword and read the content under a tag and what is trending. You need one EveryInfra API key. You do not need an Odysee account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 3 capabilities cost $1.39 per 1,000 calls (about $0.0014 per call). Failed calls and empty results are not charged. The EveryInfra Odysee API has 4 capabilities, all listed on the platform page: <https://everyinfra.com/en/odysee-api?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/odysee-api.git
cd odysee-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search bitcoin --out videos.csv
python main.py tag science --out tag.csv
python main.py trending --out trending.csv
```

- For `tag`, pass a content tag (a leading # is fine), not a free-text keyword. `--sort popular` ranks by support received, not by view count.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"odysee","action":"search","params":{"keyword":"bitcoin"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `tag` and `trending` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `tag` | $1.39 |
| `trending` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- `search` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- `trending` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=en_pricing>
- Prices for the 1 other Odysee capability are on the platform page: <https://everyinfra.com/en/odysee-api?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=en_pricing>

### Fields

These are the fields that the 3 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `description` | Summary or description, usually shorter than text. |
| `channel_name` | Channel name. |
| `channel_id` | Channel ID. |
| `url` | Link to the record on the platform. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `published_at` | Publish time. |
| `tags` | Array of tags. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_sec` | Duration in seconds, the same value as duration_seconds (both names are returned); null for content that is not video or audio. |

All parameters and fields: <https://everyinfra.com/en/odysee-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=en_fields_search>

#### `tag` (tag)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `description` | Summary or description, usually shorter than text. |
| `channel_name` | Channel name. |
| `channel_id` | Channel ID. |
| `channel_url` | Channel link. |
| `url` | Link to the record on the platform. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `published_at` | Publish time. |
| `media_type` | Media type. |
| `languages` | Content languages. |
| `tags` | Array of tags. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_sec` | Duration in seconds, the same value as duration_seconds (both names are returned); null for content that is not video or audio. |

All parameters and fields: <https://everyinfra.com/en/odysee-api/tag?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=en_fields_tag>

#### `trending` (trending list)

| Field | Meaning |
|---|---|
| `id` | The record's unique ID on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `description` | Summary or description, usually shorter than text. |
| `channel_name` | Channel name. |
| `channel_id` | Channel ID. |
| `url` | Link to the record on the platform. |
| `thumbnail_url` | Thumbnail link, lower resolution than image_url. |
| `duration_seconds` | Duration in seconds. null for content that is not video or audio. |
| `view_count` | Views or plays. null means not disclosed, not 0. |
| `published_at` | Publish time. |
| `tags` | Array of tags. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `duration_sec` | Duration in seconds, the same value as duration_seconds (both names are returned); null for content that is not video or audio. |

All parameters and fields: <https://everyinfra.com/en/odysee-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=en_fields_trending>

### FAQ

**Do I need an Odysee account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=en_faq>

**Can I connect the Odysee API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=en_faq>.

**What legal points apply when I use Odysee data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Odysee data can I get?**

The EveryInfra Odysee API has 4 capabilities:

- keyword search
- trending list
- user content
- tag

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/odysee-api?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=en_faq>

### Tested

Before release, we ran the 3 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search bitcoin --out videos.csv` | 2026-12-06 09:52 | 20 | $0.001389 |
| `python main.py tag science --out tag.csv` | 2026-12-06 09:52 | 20 | $0.001389 |
| `python main.py trending --out trending.csv` | 2026-12-06 09:52 | 20 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 Odysee 公开数据：按关键词搜视频，读标签下的内容和平台热门。只需一把 EveryInfra API Key，不用 Odysee 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 3 个能力每千次 $1.39（每次约 $0.0014），失败和空结果不收费。Odysee 共 4 个能力：<https://everyinfra.com/odysee-api?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/odysee-api.git
cd odysee-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search bitcoin --out videos.csv
python main.py tag science --out tag.csv
python main.py trending --out trending.csv
```

- `tag` 传内容标签（可带 #），不是全文关键词；`--sort popular` 按内容获得的支持金额排，不是按观看数。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"odysee","action":"search","params":{"keyword":"bitcoin"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`tag`、`trending` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 标签内容 | `tag` | $1.39 |
| 热榜 | `trending` | $1.39 |

- 按调用次数计费，每次约 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- `search` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- `trending` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=zh_pricing>
- Odysee 其他 1 个能力的单价见平台页 <https://everyinfra.com/odysee-api?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=zh_pricing>

### 返回字段

下面是这 3 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `title` | 标题。 |
| `description` | 简介或描述，通常比 text 短。 |
| `channel_name` | 频道名。 |
| `channel_id` | 频道 ID。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `duration_seconds` | 时长，单位秒。 |
| `view_count` | 浏览/播放数。 |
| `published_at` | 发布时间。 |
| `tags` | 标签数组。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_sec` | 内容时长，单位秒，与 duration_seconds 同值（两个名字都返回）；不是视频或音频的内容为 null。 |

完整参数和字段：<https://everyinfra.com/odysee-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=zh_fields_search>

#### `tag`（标签内容）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `title` | 标题。 |
| `description` | 简介或描述，通常比 text 短。 |
| `channel_name` | 频道名。 |
| `channel_id` | 频道 ID。 |
| `channel_url` | 频道链接。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `duration_seconds` | 时长，单位秒。 |
| `published_at` | 发布时间。 |
| `media_type` | 媒体类型。 |
| `languages` | 内容语言。 |
| `tags` | 标签数组。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_sec` | 内容时长，单位秒，与 duration_seconds 同值（两个名字都返回）；不是视频或音频的内容为 null。 |

完整参数和字段：<https://everyinfra.com/odysee-api/tag?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=zh_fields_tag>

#### `trending`（热榜）

| 字段 | 含义 |
|---|---|
| `id` | 该记录在原平台上的唯一标识。 |
| `title` | 标题。 |
| `description` | 简介或描述，通常比 text 短。 |
| `channel_name` | 频道名。 |
| `channel_id` | 频道 ID。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `thumbnail_url` | 缩略图链接，分辨率低于 image_url。 |
| `duration_seconds` | 时长，单位秒。 |
| `view_count` | 浏览/播放数。 |
| `published_at` | 发布时间。 |
| `tags` | 标签数组。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `duration_sec` | 内容时长，单位秒，与 duration_seconds 同值（两个名字都返回）；不是视频或音频的内容为 null。 |

完整参数和字段：<https://everyinfra.com/odysee-api/trending?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=zh_fields_trending>

### 常见问题

**调用时要不要提供 Odysee 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=zh_faq>

**能把 Odysee 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=zh_faq>。

**用 Odysee 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 Odysee 的哪些数据？**

Odysee 有 4 个能力：关键词搜索、热榜、用户内容、标签内容。每个能力的参数和返回字段见平台页 <https://everyinfra.com/odysee-api?utm_source=github&utm_medium=example_repo&utm_campaign=odysee-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 3 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search bitcoin --out videos.csv` | 2026-12-06 09:52 | 20 | $0.001389 |
| `python main.py tag science --out tag.csv` | 2026-12-06 09:52 | 20 | $0.001389 |
| `python main.py trending --out trending.csv` | 2026-12-06 09:52 | 20 | $0.001389 |

`search` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "id": "e31b86a4eddfb16cb548e5ba8878a4661842a232",
  "title": "Why I'm Not Voting in 2024 (hint: the Woman Question)",
  "duration_seconds": "4262",
  "view_count": "110001",
  "published_at": "2024-11-01T18:04:33+00:00",
  "tags": "trump election;incel;manosphere;red pill;christ pill",
  "duration_sec": "4262"
}
```

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
