# 赣游记 · 全球文旅路线智能规划系统

数据结构与算法课程设计项目。外壳为「地图 + 点评社区 + 短视频 + 超链接」全栈应用，
内核为手写数据结构与算法，不调用 NetworkX 等图算法库。

## 技术栈

- 后端：Flask 3 + Flask-SQLAlchemy + SQLite（可迁移 PostgreSQL/PostGIS）
- 前端：Vue3 + Vite + Pinia + Vue Router + Element Plus + Leaflet
- 算法内核：纯 Python 手写，独立于 Web 框架，可单独运行与测试

## 覆盖城市（11 城，56 景点）

国内：北京、上海、南昌、成都、重庆、西安、杭州、三亚
海外：东京、巴黎、纽约

## 核心手写数据结构与算法

| 模块 | 技术点 |
|---|---|
| 路线规划 | 邻接表图、手写二叉堆、Dijkstra、A*、Floyd |
| 全球架构 | 网格空间索引、图分区、两级分层图、Haversine 球面距离 |
| 点评社区 | 评论多叉树（楼中楼） |
| 视频 Feed | 链表、队列、TopK 堆排序 |
| 搜索与关系 | Trie 树、并查集、快速排序 |

## 目录结构

```
gan-travel/
├── backend/
│   ├── algorithms/   # 手写算法内核
│   ├── models/       # 数据库模型
│   ├── api/          # 路由蓝图
│   ├── services/     # 业务层
│   ├── data/         # 种子数据与导入脚本
│   └── tests/        # pytest 测试
├── frontend/
│   └── src/
│       ├── views/    # 7 个页面
│       └── components/
└── docs/
```

## 运行步骤

### 1. 后端（端口 5000）

```bash
cd backend
pip install -r requirements.txt
python -m data.seed        # 初始化数据库与种子数据
python app.py              # 启动服务
```

### 2. 前端（端口 3000）

```bash
cd frontend
npm install
npm run dev
```

浏览器打开 http://localhost:3000，前端通过 Vite 代理转发 `/api` 到后端。

## 测试

```bash
cd backend
python -m pytest
```

## 说明

- 视频 url 为占位静态资源，可替换为真实 mp4 后由前端播放。
- 核心算法均为手写，报告需附 AI 使用说明与开源参考来源。
