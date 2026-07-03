# 植集 MVP — 最小可行产品

> 版本 1.0 | 2026-07-03 | 状态：规划中

---

## 一句话定位

**拍照识别植物，点亮个人图鉴，记录养护物种。**

---

## 核心用户故事

> 作为植物新手，我想用拍照识别我知道/养护的植物，这样我可以了解它是什么品种、点亮图鉴、以后快速找到它的养护信息。

---

## MVP 功能清单

### 1. 用户登录
- 邮箱 + 密码注册/登录
- 数据云同步（登录后可见所有数据）
- **砍掉：** 匿名浏览、第三方登录（微信/苹果/Google）、数据合并

### 2. 首页仪表盘
- 每日认识一种植物（随机推荐未点亮物种）
- 统计概览：我的植物数 / 物种收集进度 / 品种收集进度
- 快速操作入口：拍照识别、查看我的植物、浏览图鉴
- **砍掉：** 最近养护活动、待办提醒

### 3. 图鉴百科
- 物种列表：网格视图 + 分类 Tab + 中英文搜索
- 物种详情页：
  - 基础信息（学名、科属、原产地、毒性）
  - 养护要求（光照、水分、温度）
  - 品种列表 + 当前物种的品种收集进度
- 品种详情页：
  - 品种特征
  - 继承/特有的养护要求
  - 贡献者信息（系统内置品种不显示）
- **砍掉：** 用户贡献品种、审核流程、AI 生成插图

### 4. 拍照识别
- 入口：底部 Tab 中间按钮、首页快捷操作
- 识别流程（两阶段）：
  1. **物种识别** → 展示 Top5 候选 → 用户确认物种
  2. **品种识别** → 展示该物种下的品种候选 → 用户确认品种（可跳过）
- 点亮图鉴：确认后点亮物种 + 品种
- 结果操作（二选一）：
  - 📕 收录图鉴（仅点亮，不添加养护）
  - 🌱 收录并养护（点亮 + 添加到我的植物）
- 边界情况处理：
  - 置信度 < 60% 标注"可能不对"
  - 超时 15s 提示重试
  - 图片模糊提示换照片
  - "以上都不是"提供手动搜索兜底
- **砍掉：** AI 诊断功能、问题报告联动

### 5. 我的植物
- 植物列表：网格视图 + 搜索 + 筛选（按物种）
- 添加植物：
  - 识别完成后自动进入
  - 手动选择物种/品种（搜索）
  - 必填：昵称
  - 选填：照片、盆器尺寸、位置、获取日期
- 植物详情页：
  - 照片 + 昵称 + 品种名
  - 基本信息（物种、养护要求、上次浇水时间）
  - 编辑/删除
- **砍掉：** 健康状态判定、养护历史时间线、浇水快捷入口

### 6. 图鉴收集进度（两个维度）

#### 物种收集进度
- 定义：已点亮物种数 / 图鉴中物种总数
- 展示位置：首页、个人资料页

#### 品种收集进度（物种内）
- 定义：同物种下已点亮品种数 / 该物种品种总数
- 展示位置：物种详情页

#### 图鉴卡片状态
| 状态 | badge | 含义 |
|------|-------|------|
| `undiscovered` | 🔒 未发现 | 灰色剪影，从未识别过 |
| `collected` | 📕 已收集 | 点亮物种，但该物种下无养护品种 |
| `owned` | 🌱 已拥有 | 点亮物种 + 至少一个品种正在养护 |

---

## 不做的功能（Phase 2+）

| 功能 | 原因 |
|------|------|
| AI 诊断 | 复杂度高，依赖更多数据 |
| 养护日记/时间线 | MVP 聚焦"识别和收集" |
| 浇水提醒/推送通知 | 需要用户持续参与 |
| 天气 API 集成 | 增加复杂度，MVP 用静态建议 |
| 用户贡献品种 | 需要审核流程和运营人力 |
| 管理后台 | 用 Supabase Dashboard 代替 |
| 匿名浏览 + 数据合并 | 增加账号系统复杂度 |
| 第三方登录 | 增加接入工作量 |
| 离线同步 | Phase 2 |

---

## 数据模型

### plant_species（物种 + 品种）
```
id                UUID PK
parent_id         UUID FK → plant_species(id)  -- 品种指向物种，物种为 NULL
rank              TEXT  -- 'species' | 'cultivar'
scientific_name   TEXT
common_names      TEXT[]
cultivar_name     TEXT  -- 品种名，如"笔尖茉莉"，物种为 NULL
family            TEXT
category          TEXT  -- foliage/flowering/succulent/fern/palm/herb
summary           TEXT
description       TEXT
origin            TEXT
light_requirement TEXT
water_requirement TEXT
temperature_min   INTEGER
temperature_max   INTEGER
difficulty        INTEGER  -- 1-3
toxicity          TEXT
image_url         TEXT
illustration_url  TEXT
status            TEXT  -- 'approved'（MVP 全部预置）
created_at        TIMESTAMPTZ
```

### user_encyclopedia（图鉴点亮记录）
```
id             UUID PK
user_id        UUID FK → auth.users(id)
species_id     UUID FK → plant_species(id)
identified_at  TIMESTAMPTZ
UNIQUE(user_id, species_id)
```

### user_plants（我的植物）
```
id             UUID PK
user_id        UUID FK → auth.users(id)
species_id     UUID FK → plant_species(id)
nickname       TEXT
photo_url      TEXT
pot_size       TEXT
location       TEXT
acquired_at    DATE
created_at     TIMESTAMPTZ
UNIQUE(user_id, species_id)
```

---

## 图鉴状态派生逻辑

```
物种状态判定：
  - owned：user_plants 中存在该 species_id 的记录
  - collected：user_encyclopedia 中存在但 user_plants 中不存在
  - undiscovered：以上皆否

品种收集进度（物种详情页）：
  SELECT COUNT(*) FROM plant_species
  WHERE parent_id = :speciesId AND rank = 'cultivar' AND status = 'approved'
  → 品种总数

  SELECT COUNT(DISTINCT ps.id) FROM plant_species ps
  JOIN user_encyclopedia ue ON ue.species_id = ps.id
  WHERE ps.parent_id = :speciesId AND ps.rank = 'cultivar'
  → 已点亮品种数
```

---

## 页面结构

```
app/
├── (auth)/
│   ├── login.tsx
│   └── register.tsx
│
├── (tabs)/
│   ├── _layout.tsx
│   ├── index.tsx          # 首页：每日推荐 + 统计 + 快捷入口
│   ├── encyclopedia.tsx    # 图鉴：物种列表
│   ├── collection.tsx     # 我的植物
│   └── profile.tsx         # 个人：登录状态 + 进度统计
│
├── species/
│   └── [id].tsx            # 物种详情：品种列表 + 品种收集进度
│
├── cultivar/
│   └── [id].tsx            # 品种详情
│
└── identify/
    ├── index.tsx           # 拍照入口
    ├── scanning.tsx        # 识别中
    ├── species-result.tsx   # 物种确认
    ├── cultivar-result.tsx  # 品种确认
    └── result.tsx          # 结果：收录图鉴 / 收录并养护
```

---

## 技术选型

| 层 | 选型 | 说明 |
|---|------|------|
| App 框架 | Expo (React Native) | 快速开发 |
| 路由 | expo-router | 文件路由 |
| 语言 | TypeScript | |
| 后端 | Supabase | Auth + PostgreSQL + Storage |
| AI 识别 | 智谱 GLM-4V-Flash | 免费额度，物种 + 品种两阶段 |
| 状态管理 | React Context | 够用 |
| 本地存储 | AsyncStorage | 简单缓存 |

**砍掉：** Spring Boot 管理后台、天气 API、离线同步、Sentry、BigQuery

---

## MVP 验收标准

| 标准 | 指标 |
|------|------|
| 识别准确率 | 用户确认后的正确率 > 80% |
| 图鉴覆盖率 | 预置 ≥ 50 个物种，≥ 100 个品种 |
| 核心路径完成率 | 拍照 → 识别 → 点亮图鉴 > 70% |
| 留存 | 7 日留存 > 30%（次周再次识别新植物） |

---

## 开发顺序建议

1. **登录** → 数据库表 + Supabase Auth
2. **图鉴浏览** → plant_species 数据 + 列表 + 详情
3. **拍照识别** → AI 调用 + 两阶段确认 + 点亮
4. **我的植物** → CRUD
5. **首页仪表盘** → 统计 + 每日推荐
6. **体验优化** → 加载状态 + 空状态 + 错误处理

---

## 后续扩展方向（Phase 2）

- AI 诊断（健康问题识别）
- 养护日记 + 时间线
- 浇水提醒 + 推送通知
- 天气 API 集成
- 用户贡献品种 + 审核
- 管理后台
