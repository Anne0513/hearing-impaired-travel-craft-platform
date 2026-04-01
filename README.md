# Hearing-impaired Travel & Craft Platform · 听障人士旅行与手作平台

**Languages / 语言:** [English](#english) · [中文](#中文)

---

## English

### Overview

A web practice project for a **hearing-impaired travel and handmade-craft** theme: travel and craft showcase, fundraising-related flows, separate user-facing pages and an admin-style backend, with Docker, MySQL, and front-end page design.

### Demo video

**[Watch the project demo (Tencent Meeting recording)](http://meeting.tencent.com/crm/16bBGoXocf)**

### Features

| Area | Description |
|------|-------------|
| Users | Registration, login (including sample admin 2FA), profile, user management |
| Travel & content | Home, touring, Xi’an-related pages, visualization, survey |
| Crafts & commerce | Products, inventory, travel projects, artwork payment, donations, orders, sales statistics |
| Admin | Admin home at `homepage` vs. user home at `home` |

Sample routes: `/`, `/home`, `/login`, `/register`, `/touring`, `/xian`, `/products`, `/visual`, `/inventory`, `/travel_projects`, `/survey`, `/homepage`, `/payment_artwork`, `/payment_donation`, `/order_records`, `/sales_statistics`, and more.

### Tech stack

- **Backend:** Python 3, Flask  
- **Database:** MySQL via PyMySQL  
- **Templates / UI:** Jinja2, HTML, CSS, JavaScript  
- **Deploy:** `Dockerfile`, Gunicorn, `Procfile` (use as needed for your host)

### Run locally

**Requirements:** Python 3.8+ and a reachable **MySQL** instance (schema must match the app).

```bash
cd /path/to/project
python -m venv .venv
# Windows: .\.venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Configure MySQL **host, port, user, password, database** in `app/__init__.py`. Do not commit real credentials; prefer environment variables or untracked local config.

```bash
export FLASK_APP=run.py
export FLASK_ENV=development
flask run --host=0.0.0.0 --port=5000
```

**Windows (PowerShell):**

```powershell
$env:FLASK_APP = "run.py"
$env:FLASK_ENV = "development"
flask run --host=0.0.0.0 --port=5000
```

Open **http://127.0.0.1:5000/** in your browser.

### Docker (optional)

The repo includes a `Dockerfile` and sample `nginx` config; adjust for your course or host before build/run.

### License

See `LICENSE.md`.

### Acknowledgements

Built on a Flask template structure; UI and business logic were extended by the course team.

---

## 中文

### 项目简介

**听障人士旅行与手作平台** Web 练习项目：面向听障群体的旅行与手工艺品展示、筹款相关流程；包含用户端页面与管理端后台，并涉及 Docker、MySQL 与前端页面设计。

### 演示视频

**[点击观看项目演示（腾讯会议录制）](http://meeting.tencent.com/crm/16bBGoXocf)**

### 功能概览

| 模块 | 说明 |
|------|------|
| 用户 | 注册、登录（含管理员二次验证示例）、个人中心、用户管理 |
| 旅行与内容 | 首页、旅行导览、西安相关页、可视化页、问卷 |
| 手作与商业 | 产品展示、库存、旅行项目管理、艺术品付款、捐赠、订单记录、销售统计 |
| 管理端 | 管理员首页 `homepage`、与普通用户首页 `home` 区分 |

主要路由包括：`/`、`/home`、`/login`、`/register`、`/touring`、`/xian`、`/products`、`/visual`、`/inventory`、`/travel_projects`、`/survey`、`/homepage`、`/payment_artwork`、`/payment_donation`、`/order_records`、`/sales_statistics` 等。

### 技术栈

- **后端**：Python 3、Flask  
- **数据库**：MySQL（PyMySQL）  
- **模板与前端**：Jinja2、HTML / CSS / JavaScript  
- **部署**：`Dockerfile`、Gunicorn、`Procfile`（按部署平台选用）

### 本地运行

**环境要求：** Python 3.8+、可访问的 **MySQL**（表结构需与项目一致）。

```powershell
cd "你的项目根目录"
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

在 `app/__init__.py` 中配置 MySQL **主机、端口、用户名、密码、数据库名**。请勿将真实密码提交到公开仓库，建议使用环境变量或本地未跟踪配置。

```powershell
$env:FLASK_APP = "run.py"
$env:FLASK_ENV = "development"
flask run --host=0.0.0.0 --port=5000
```

**macOS / Linux：**

```bash
export FLASK_APP=run.py
export FLASK_ENV=development
flask run --host=0.0.0.0 --port=5000
```

浏览器访问：**http://127.0.0.1:5000/**

### Docker（可选）

仓库内提供 `Dockerfile` 与 `nginx` 配置示例，可按课程或部署环境自行调整后再构建运行。

### 许可证

见仓库内 `LICENSE.md`。

### 致谢

项目基于 Flask 模板结构演进，界面与业务逻辑由课程小组扩展实现。
