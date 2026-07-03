# 植集 — 植物收集与养护 App

> 版本 3.0 | 2026-07-03 | 状态：草案（MVP 规划中）

> **MVP 版本说明：** 本文档同时包含完整产品愿景和 MVP 范围。
> `[MVP]` = Phase 1 实现，`[Phase 2+]` = 后续版本。
> 详见"产品概述"章节下的"MVP 范围说明"。

---

## 文档导读

| 章节 | 适合谁看 | 内容 |
|------|---------|------|
| 产品概述 ~ 功能详细说明 | 所有人 | 产品定位、竞品分析、核心功能 |
| 管理后台 | 后端/全栈 | Spring Boot + 独立部署 + API 设计 |
| UI/UX ~ 技术架构 | 产品 + 设计 | 用户旅程、交互流程、UI 规范 |
| 数据模型 ~ 搜索实现 | 后端/数据 | 数据模型、RLS 策略、搜索架构 |
| 导航与路由 ~ 图片存储 | 前端 | 组件树、状态管理、导航、离线策略、图片处理 |
| LLM 集成设计 | AI/LLM | Prompt 设计、成本优化、降级策略 |
| 部署与运维 ~ 种子数据 | 所有人 | CI/CD、错误码、隐私合规、数据生成 |

---

## 产品概述

### 产品定位

一款面向植物爱好者的 **AI 驱动的植物收集与养护助手 App**。帮助用户拍照识别植物、建立个人植物图鉴、记录养护过程、AI 智能诊断植物问题并给出养护建议。

### 产品 Slogan

**「你的私人植物养护专家」**

### 目标用户

| 类型 | 描述 | 典型用户画像 | 占比预估 |
|------|------|-------------|---------|
| **核心用户** | 植物新手，正在学习养植物的入门者 | 都市白领，首次养植物，记不住浇水频率 | 60% |
| **次级用户** | 有一定经验，想系统化管理多盆植物的爱好者 | 阳台党，有 5-20 盆植物，希望追踪养护记录 | 30% |
| **扩展用户** | 进阶玩家，追求品种收集 | 有 20+ 盆植物，追求稀有品种，愿分享 | 10% |

### 用户痛点与方案

| 痛点 | 频率 | 强度 | 产品方案 |
|------|------|------|---------|
| 不知道买到的是什么植物 | 高频 | 高 | 拍照 AI 识别 + 图鉴百科 |
| 记不住每盆植物什么时候浇水施肥 | 高频 | 高 | 养护日记 + 时间线 + 推送提醒 |
| 植物出了问题不知道怎么处理 | 低频 | 极高 | AI 拍照诊断 + 治疗步骤 |
| 同一品种买重复了 | 中频 | 中 | 我的植物列表 + 品种管理 |
| 想查植物的习性但信息分散 | 中频 | 中 | 内置图鉴百科，集中展示 |
| 想收集不同品种但记不清进度 | 低频 | 中 | 品种收集进度 + 图鉴完成度 |

### 竞品分析

| 竞品 | 优势 | 劣势 | 我们的机会 |
|------|------|------|-----------|
| **PictureThis** | 识别准确率高，植物库大 | 付费订阅贵 (~¥200/年)，无中文养护社区 | 免费基础识别 + 品种收集游戏化 |
| **花伴侣** | 中文植物库，免费 | 体验粗糙，无 AI 诊断，无品种层级 | 体验碾压 + AI 诊断 + 品种追踪 |
| **Notion 植物模板** | 自定义强 | 无 AI 识别、无提醒、需手动维护 | AI 驱动 + 自动化 + 一站式 |
| **小红书/Instagram** | 社区氛围好 | 非工具，无法系统化管理 | 工具属性 + 未来可做社区 |

**差异化策略：**
- 品种收集游戏化（Pokémon 式图鉴收集）
- **明确区分"收集"与"养护"**：图鉴记录"见过"的植物，我的植物记录"养着"的植物，两者不再混淆
- AI 诊断 + 养护建议一站式
- 用户贡献品种 + 社区审核

---

## MVP 范围说明

> **版本：1.0 | 2026-07-03**

### 核心闭环

> 拍照 → AI 识别物种 + 品种 → 点亮图鉴 → 记录到"我的植物"

### MVP 功能清单

| 模块 | 功能点 | 范围 |
|------|--------|------|
| **登录** | 邮箱注册/登录 | [MVP] |
| | 第三方登录（微信/苹果/Google） | [Phase 2+] |
| | 匿名浏览 + 数据合并 | [Phase 2+] |
| **首页** | 每日认识推荐 | [MVP] |
| | 统计概览（植物数/进度） | [MVP] |
| | 最近养护活动 | [Phase 2+] |
| | 待办提醒 | [Phase 2+] |
| **图鉴百科** | 物种列表 + 搜索 | [MVP] |
| | 物种详情 + 品种列表 | [MVP] |
| | 品种详情 | [MVP] |
| | 用户贡献品种 + 审核 | [Phase 2+] |
| **拍照识别** | AI 物种识别 | [MVP] |
| | AI 品种识别 | [MVP] |
| | 点亮图鉴 | [MVP] |
| | AI 诊断 | [Phase 2+] |
| | 问题报告联动 | [Phase 2+] |
| **我的植物** | 植物列表 + CRUD | [MVP] |
| | 植物详情页 | [MVP] |
| | 健康状态判定 | [Phase 2+] |
| | 养护历史时间线 | [Phase 2+] |
| **图鉴进度** | 物种收集进度 | [MVP] |
| | 品种收集进度（物种内） | [MVP] |
| **提醒系统** | 浇水/施肥提醒 | [Phase 2+] |
| | 推送通知 | [Phase 2+] |
| **天气集成** | 天气 API + 个性化建议 | [Phase 2+] |
| **管理后台** | Spring Boot + JWT | [Phase 2+] |
| **离线同步** | 本地存储 + 同步队列 | [Phase 2+] |

### 砍掉的功能（Phase 2+）

| 功能 | 原因 |
|------|------|
| AI 诊断 | Phase 2，依赖更多数据积累 |
| 养护日记/时间线 | MVP 聚焦"识别和收集" |
| 浇水提醒 | Phase 2，需要用户持续参与 |
| 天气 API 集成 | Phase 2，增加复杂度 |
| 用户贡献品种 | Phase 2，需要审核运营 |
| 管理后台 | Phase 2，用 Supabase Dashboard 代替 |
| 匿名浏览 | MVP 强制登录简化复杂度 |
| 第三方登录 | Phase 2 |
| 离线同步 | Phase 2 |

### MVP 验收标准

| 标准 | 指标 |
|------|------|
| 识别准确率 | 用户确认后的正确率 > 80% |
| 图鉴覆盖率 | 预置 ≥ 50 个物种，≥ 100 个品种 |
| 核心路径完成率 | 拍照 → 识别 → 点亮图鉴 > 70% |
| 留存 | 7 日留存 > 30% |

---

### 变现模式（预留）

| 模式 | 说明 | 时机 |
|------|------|------|
| 免费增值 (Freemium) | 基础识别 + 基础图鉴免费，高级功能付费 | Phase 1 免费，Phase 3 评估 |
| 付费功能候选 | 无限 AI 诊断次数、高级数据分析、品种勋章、去水印 | 用户量 > 10K 后评估 |
| 注意 | MVP 阶段不做付费墙，优先积累用户 | — |

---

## 核心功能总览

### 功能全景图

```
植集 App
├── 📖 图鉴百科 (公开数据)                    [MVP]
│   ├── 🌟 每日认识 (首页推荐)                [MVP]
│   ├── 植物物种列表 (分类/搜索/筛选)          [MVP]
│   ├── 物种详情 (介绍/养护/品种列表)          [MVP]
│   ├── 品种详情 (特性/继承养护/贡献者)        [MVP]
│   └── 品种收集进度追踪                      [MVP]
│
├── 🌱 我的植物 (用户数据)                    [MVP]
│   ├── 植物列表 (网格/搜索)                  [MVP]
│   ├── 植物详情 (照片/基本信息)               [MVP]
│   ├── 添加植物 (自动识别 / 手动选择)          [MVP]
│   └── 编辑/删除                            [MVP]
│
├── 📷 拍照识别 (AI 流程)                     [MVP]
│   ├── 拍照/选图                            [MVP]
│   ├── 物种识别 → 确认 → 点亮图鉴            [MVP]
│   ├── 品种识别 → 确认 → 点亮品种图鉴        [MVP]
│   └── 结果页：二选一操作                    [MVP]
│       ├── 📕 收录图鉴（仅点亮图鉴）
│       └── 🌱 收录并养护（点亮图鉴 + 添加到我的植物）
│
├── 📝 养护日记                              [Phase 2+]
│   ├── 时间线 (按日期分组/筛选)
│   ├── 新建记录 (选择植物 + 类型 + 文字 + 照片)
│   └── 编辑/删除
│
├── 🏥 AI 诊断                              [Phase 2+]
│   ├── 拍照 + 描述症状
│   ├── AI 分析 → 病症/原因/治疗步骤
│   └── 一键记录为养护日记
│
├── 💡 AI 养护建议                          [Phase 2+]
│   ├── 基于品种 + 季节 + 养护历史的个性化建议
│   └── 植物详情页内嵌展示
│
├── 🔔 提醒系统                             [Phase 2+]
│   ├── 浇水提醒 (基于品种 + 上次浇水时间)
│   ├── 施肥提醒
│   └── 季节性养护提醒
│
├── ✨ 用户贡献                             [Phase 2+]
│   ├── 创建新品种 (上传照片 + AI 生成插图)
│   ├── 自动查重 (精确 + 模糊匹配)
│   └── 审核流程 (自动 + 人工)
│
├── 👤 用户系统                             [MVP]
│   ├── 邮箱注册/登录                       [MVP]
│   ├── 个人资料 + 统计                      [MVP]
│   └── 云同步                              [MVP]
│   ├── 第三方登录                          [Phase 2+]
│   └── 匿名浏览 + 数据合并                 [Phase 2+]
│
└── 🏠 首页仪表盘                           [MVP]
    ├── 🌟 每日认识 (每日随机推荐一个植物)      [MVP]
    │   ├── 推荐逻辑：随机选取图鉴中未点亮物种，展示简短介绍
    │   ├── 卡片样式：图片 + 名称 + 学名 + "认识它"按钮
    │   ├── 点击进入物种详情页
    │   └── 展示一次后标记"已读"，次日更新
    ├── 统计概览 (我的植物/图鉴收集)          [MVP]
    │   ├── 我的植物 = owned 数量（user_plants 中该用户的记录数）
    │   └── 图鉴收集 = species 收集进度 + 品种收集进度
    ├── 最近养护活动                         [Phase 2+]
    ├── 待办养护提示                         [Phase 2+]
    └── 快速操作入口                         [MVP]
```

---

## 功能详细说明

### 用户系统

**F1.1 注册/登录** [MVP]
- 邮箱 + 密码注册登录
- **P0:** 邮箱注册/登录 [MVP]
- **P1:** 匿名使用（不登录可浏览图鉴，添加植物提示注册）[Phase 2+]
- **P2:** 第三方登录（微信/苹果/Google）[Phase 2+]

**F1.2 匿名浏览策略** [Phase 2+]
- 未登录用户：可浏览图鉴百科、查看物种详情
- 触发登录的场景：拍照识别、添加植物到收藏、记录养护日记
- 登录后数据合并：匿名期间产生的本地数据，登录后合并到云端账号

**F1.3 个人资料** [MVP]
- 头像、用户名、邮箱
- 个人统计：植物数量、图鉴收集进度（物种数/品种数）
- **砍掉：** 养护记录数、连续养护天数 [Phase 2+]

**F1.4 账户管理** [MVP]
- 退出登录
- 注销账户（确认弹窗 + 倒计时 7 天冷静期）
- 数据导出 [Phase 2+]

### 图鉴百科 [MVP]

**F2.0 每日认识一种植物** [MVP]

位于首页顶部的植物推荐模块，通过随机展示图鉴中的未发现物种，鼓励用户探索新植物。

**推荐逻辑**：
```
1. 每日 0 点更新（本地时间）
2. 从图鉴中随机选取一个 `undiscovered` 状态的物种
3. 如果全部已发现/已收集 → 改为推荐 `collected` 状态物种
4. 展示后标记"今日已读"，次日重新随机
```

**UI 样式**：
```
┌────────────────────────────────────┐
│ 🌟 今日认识                        │
├────────────────────────────────────┤
│ ┌──────┐                          │
│ │      │  龟背竹                   │
│ │ [图片]│  Monstera deliciosa     │
│ │      │                          │
│ └──────┘  原产地：墨西哥、中美洲     │
│           毒性：对猫狗有毒           │
│                              [认识它]│
└────────────────────────────────────┘
```

**交互**：
- 点击卡片/按钮 → 跳转物种详情页
- 展示信息：图片、中文名、学名、原产地、毒性提示
- 每日自动更新，无需用户操作

**数据结构**：
```typescript
interface DailyPlant {
  date: string;          // "2026-07-03"
  speciesId: number;     // 物种 ID
  shown: boolean;        // 今日是否已展示
  viewed: boolean;       // 用户是否点击查看
}
```

**数据存储**：
- 本地 AsyncStorage 存储已展示记录
- 每日 0 点检查并更新推荐

**F2.1 图鉴列表页** [MVP]
- 网格视图，每行 2 列
- 分类 Tab：（全部/观叶植物/多肉/开花植物/蕨类/棕榈/香草）
- 搜索（中英文名模糊搜索）
- 筛选（按难度/光照/水分）
- 排序（默认按分类 + 名称排序）
- 卡片状态（三态枚举）：

| 状态 | badge | 说明 | 示例植物 |
|------|-------|------|---------|
| `undiscovered` | 🔒 未发现 | 从未见过，灰色剪影 | 琴叶榕、蝴蝶兰 |
| `collected` | 📕 已收集 | 拍过照收录了图鉴，但未养护 | 茉莉花、绿萝、龟背竹 |
| `owned` | 🌱 已拥有 | 图鉴已收录 + 正在养护 | 彩叶芋（有小粉/小红） |

- `owned` 状态同时显示品种收集进度（如 3/8 品种）
- 点击 `owned` → 跳转物种详情，点击 `collected` → toast 提示，点击 `undiscovered` → 引导拍照识别

**F2.2 物种详情页** [MVP]
- 顶部：彩绘大图 + 层级面包屑
- 基础信息：学名、别名、科属、原产地
- 品种收集区：进度条 + 品种卡片网格
- 养护要求卡片组（光照/水分/温度/湿度）
- 植物介绍（富文本）
- 生长信息 + 毒性信息
- "我也有这棵植物" 按钮
- **砍掉：** 用户贡献标记 [Phase 2+]

**F2.3 品种详情页** [MVP]
- 彩绘插图 + 层级面包屑（← 返回物种）
- 品种特征标签
- 养护要求（标注：继承自父级/本品种特有）
- **砍掉：** 用户贡献标记 + 创建者信息 [Phase 2+]
- **砍掉：** 原始照片 vs AI 插画切换 [Phase 2+]

### 拍照识别 (核心流程) [MVP]

**F3.1 入口** [MVP]
- 底部 Tab 中间的拍照按钮
- 首页快捷操作
- 我的植物列表 FAB

**F3.2 识别流程状态机** [MVP]

```
                    ┌─────────────┐
                    │  拍照/选图   │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │  LLM 识别中  │ ← 扫描动画 + 分步提示
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │  候选结果    │
                    │  展示 Top5  │
                    └───┬────┬────┘
                       ╱    │    ╲
                      ╱     │     ╲
            ┌─────────▼┐ ┌──▼───┐ ┌──────────────┐
            │ 选择候选  │ │都不对 │ │ 以上都不是    │
            │ (点击确认)│ │重拍   │ │ 去植物库搜索  │
            └─────┬─────┘ └──────┘ └──────┬───────┘
                  │                       │
           ┌──────▼──────┐               │
           │ 图鉴点亮庆祝  │               │
           │ (图鉴+1)    │               │
           └──────┬──────┘               │
                  │                      │
           ┌──────▼──────┐               │
           │ 品种识别    │               │
           │ (可跳过)    │               │
           └──────┬──────┘               │
             ╱    │    ╲                 │
            ╱     │     ╲                │
      ┌────▼┐ ┌──▼──┐ ┌─▼────┐          │
      │确认  │ │不对 │ │跳过  │          │
      │品种  │ │选其他│ │→收藏 │          │
      └──┬───┘ └─────┘ └──────┘          │
         │                                │
    ┌────▼──────────┐                    │
    │ 品种图鉴点亮   │                    │
    └─────┬─────────┘                    │
          │                              │
    ┌─────▼──────────┐                  │
    │ 结果操作 (二选一)│                  │
    │                │                  │
    │ 📕 收录图鉴     │                  │
    │ 🌱 收录并养护   │                  │
    └────────────────┘                  │
          │                              │
          └──────────┬───────────────────┘
                     │
            ┌────────▼────────┐
            │ 植物库搜索      │ ← "以上都不是"时
            │ (模糊搜索)      │
            └────────┬────────┘
                     │
              ┌──────▼──────┐
              │ 搜索结果列表  │
              │ (分页加载)   │
              └──────┬──────┘
                     │
              ┌──────▼──────┐
              │ 选择物种     │
              │ 添加到图鉴   │
              └─────────────┘
```

**F3.3 候选选择页** [MVP]

识别完成后，展示 **5 个候选结果**：

```
┌─────────────────────────────┐
│  [图片区域 - 显示拍照内容]     │
├─────────────────────────────┤
│  "这是你拍的植物吗？"          │
│                              │
│  ┌─────────────────────────┐ │
│  │ 🌿 龟背竹               │ │
│  │ Monstera deliciosa      │ │
│  │ 置信度: 92%             │ │
│  └─────────────────────────┘ │
│  ┌─────────────────────────┐ │
│  │ 🌿 绿萝                 │ │
│  │ Epipremnum aureum       │ │
│  │ 置信度: 78%             │ │
│  └─────────────────────────┘ │
│  ┌─────────────────────────┐ │
│  │ 🌿 虎皮兰               │ │
│  │ Sansevieria trifasciata │ │
│  │ 置信度: 65%             │ │
│  └─────────────────────────┘ │
│  ┌─────────────────────────┐ │
│  │ 🌿 吊兰                 │ │
│  │ Chlorophytum comosum    │ │
│  │ 置信度: 52%             │ │
│  └─────────────────────────┘ │
│  ┌─────────────────────────┐ │
│  │ 🌿 万年青               │ │
│  │ Dieffenbachia seguine   │ │
│  │ 置信度: 41%             │ │
│  └─────────────────────────┘ │
│                              │
│  ─────── 分隔线 ───────      │
│                              │
│  [以上都不是，去植物库搜索]    │
│                              │
│  [🔄 重拍]                   │
└─────────────────────────────┘
```

**候选卡片交互**：
- 点击卡片 → 进入品种确认 → 点亮图鉴 → 结果操作
- 卡片显示：植物图片（AI 裁剪）、中文名、学名、置信度百分比
- 按置信度从高到低排序

**植物库搜索**：
- 触发条件：点击"以上都不是"
- 展示植物库搜索页，支持中文/英文名称搜索
- 搜索结果可滚动加载
- 选择物种后 → 点亮图鉴 → 结果操作

**F3.4 识别中的边界情况** [MVP]

| 场景 | 处理方式 |
|------|---------|
| LLM 返回物种不在图鉴中 | 展示候选列表 + "以上都不是"选项，用户可搜索植物库 |
| LLM 置信度 < 60% | 仍展示 Top 5 候选，但置信度低于 30% 的标注"可能不对" |
| LLM 超时 (>15s) | 提示网络问题，提供重试 + 手动搜索兜底 |
| 图片模糊/无植物 | LLM 无法识别时提示"没找到植物，请换一张清晰的照片" |
| 图片>20MB | 前端压缩至 <4MB 再上传 |
| 完全离线 | 提示需要网络 [Phase 2+ 支持本地队列] |

### 我的植物收藏 [MVP]

**F4.1 我的植物列表** [MVP]
- 网格视图
- 搜索（按昵称/品种名）
- 排序：添加时间
- **砍掉：** 健康状态筛选 [Phase 2+]
- 空状态：插画 + "扫描你的第一棵植物" CTA

**F4.2 添加植物** [MVP]
- 识别流程走完后自动进入
- 手动添加：搜索图鉴 → 选择物种/品种 → 填写信息
- 必填：昵称
- 选填：盆器尺寸、位置（阳台/客厅/卧室等）、获取日期、照片

**F4.3 植物详情页** [MVP]

页面结构从上到下：

1. **顶部区域**
   - 植物 emoji/照片 + 昵称 + 品种名（含品种）
   - **砍掉：** 健康状态指示器 [Phase 2+]

2. **基本信息卡片**（📋）
   - 昵称、品种、上次养护时间、健康状态

3. **养护要求卡片**（🪴）
   - 光照、水分、温度、湿度四格展示

4. **植物知识卡片**（📖）
   - 该物种的科普介绍（学名、原产地、习性等）
   - 数据来源：`MOCK.knowledge` 物种知识库

5. **当前养护建议卡片**（🌤️）
   - 顶部：季节 + 天气状况 + 温度（如 "夏季 · ☀️ 晴 32°C"）
   - 📍 定位状态 badge + 上次更新时间
   - 🔄 刷新按钮（模拟实时获取）
   - 2×2 网格展示 4 条物种特定养护建议
   - 天气数据来源：GPS 定位 → 天气 API（缓存 30 分钟）
   - 降级策略：拒绝定位 → 季节基准

6. **操作按钮**
   - 📝 养护记录（跳转日记页）
   - 💧 浇水（快速记录）
   - "诊断问题"入口（P1）
   - 编辑/删除（P2）

**F4.4 健康状态判定规则** [Phase 2+]

| 状态 | 判定条件 |
|------|---------|
| ✅ 健康 | 最近 7 天有养护记录 + 无未解决的问题诊断 |
| ⚠️ 需要注意 | 超过建议浇水周期 1.5 倍未浇水 / 最近诊断出轻度问题 |
| 🚨 有问题 | 有未处理的中度/重度诊断记录 / 用户手动标记 |

### 养护日记 [Phase 2+]

**F5.1 时间线**
- 按日期倒序分组
- 筛选：按植物 / 按养护类型
- 养护类型：浇水 💧、施肥 🧪、换盆 🪴、修剪 ✂️、喷水 💦、病虫害处理 🐛、其他 📌

**F5.2 新建养护记录**
- 选择植物（搜索式下拉）
- 养护类型（图标选择器）
- 日期（默认今天）
- 文字笔记（最多 1000 字）
- 照片（0-3 张，支持拍照/相册）
- "标记为问题报告" → 跳转到 AI 诊断

**F5.3 空状态文案**
- 无任何记录："还没有养护记录，给你的植物浇个水吧！"
- 已添加植物但无记录："{植物昵称} 在等你照顾呢～"

### AI 诊断 [Phase 2+]

**F6.1 触发入口**
- 植物详情页 → "诊断问题" 按钮
- 养护记录 → 勾选"标记为问题报告"

**F6.2 诊断流程**
1. 拍照（问题部位特写）+ 可选文字描述症状
2. 发送到智谱 GLM-4V（图片 + 植物品种 + 养护历史）
3. 返回诊断结果

**F6.3 诊断结果展示**
- 病症名称（如"叶斑病"）
- 严重程度：🟢 轻度 / 🟡 中度 / 🔴 严重
- 症状描述
- 可能原因（按可能性从高到低排序）
- 治疗步骤（分步，可操作）
- 预防建议
- ⚠️ AI 免责声明："本诊断仅供参考，严重情况建议咨询专业园艺师"

**F6.4 诊断后的操作**
- "记录为养护记录"（自动创建一条 CareRecord + 关联 Diagnosis）
- "分享诊断结果"（生成长图分享）
- "标记为已处理"（关闭问题状态）

### AI 养护建议 [Phase 2+]

**F7.1 触发方式**
- 植物详情页内嵌建议卡片
- 下拉刷新获取最新建议

**F7.2 建议内容**
- 浇水建议：基于品种默认频率 + 上次浇水时间 + 当前季节 + **实时天气**
- 光照建议：当前光照条件是否合适
- 季节性注意事项：如"冬季减少浇水"、"夏季避免暴晒"
- **天气相关提醒**：如"今日暴雨，暂勿搬到室外"、"高温预警，注意遮荫"
- 当前最重要操作：如"该施肥了"、"该换盆了"
- 生成时机：打开植物详情页时请求

**F7.3 天气数据集成** [Phase 2+]

| 数据项 | 来源 | 用途 |
|--------|------|------|
| 室外温度 | 🌤️ 天气 API | 判断是否适合搬出室外、低温预警 |
| 天气状况（晴/雨/雪） | 🌤️ 天气 API | 户外植物养护提醒 |
| 空气湿度 | 🌤️ 天气 API | 调整浇水/喷雾频率 |
| 用户室内位置（阳台/客厅） | 📍 用户设置 | 结合室外天气给出室内养护建议 |

**获取流程：**
1. 用户首次进入需要天气的页面 → 请求位置权限
2. 获取经纬度 → 调用天气 API（和风天气 / OpenWeatherMap）
3. 缓存天气数据 30 分钟，避免频繁请求
4. 用户拒绝定位 → 手动选择城市，或无天气数据时仅展示季节通用建议

**降级策略：**

| 场景 | 处理 |
|------|------|
| 用户拒绝定位权限 | 退化为季节基准（根据当前月份） |
| 天气 API 请求失败 | 使用上次缓存数据，超过 24h 则退化为季节基准 |
| 网络离线 | 使用缓存天气数据 |

### 提醒系统 [Phase 2+]

**F8.1 提醒类型**

| 类型 | 触发条件 | 默认 |
|------|---------|------|
| 浇水提醒 | 超过建议浇水周期 | 开启 |
| 施肥提醒 | 超过建议施肥周期 | 关闭 |
| 换盆提醒 | 上次换盆超过 12 个月 | 开启 |
| 季节性提醒 | 换季时（如入冬提醒减少浇水） | 开启 |

**F8.2 提醒策略**
- 推送通知 (iOS/Android)
- 提醒时间：默认上午 9:00，用户可设置
- 不做过度打扰：同一天同一植物不重复推送
- 静默模式：App 内徽章 + 首页待办卡片

### 用户贡献品种 [Phase 2+]

**F9.1 入口**
- 拍照识别结果 → LLM 识别到物种级别但无法匹配现有品种 → "创建新品种"
- 物种详情页 → "添加新品种"
- 品种详情页 → "提交近似品种"

**F9.2 创建流程**
1. 填写品种信息（品种名 *、所属物种 *、品种特征、备注）
2. 上传照片（必填，至少 1 张）
3. 自动查重（精确匹配 → 模糊匹配 → 跨物种匹配）
4. AI 生成彩绘插图（Seedream 4.5）
5. 提交 → 状态 pending_review
6. 审核通过后对其他用户可见

**F9.3 查重算法**

```
精确匹配: LOWER(cultivar_name) = LOWER(input) AND parent_id = :speciesId
模糊匹配: similarity(cultivar_name, input) > 0.4 (pg_trgm)
跨物种查重: 在其他物种下查找同名品种
合并处理: 如果匹配到 status='merged' 的条目，重定向到 merged_into_id
```

**F9.4 审核流程**

| 步骤 | 方式 | 标准 |
|------|------|------|
| 自动审核 | 脚本 | 品种名无敏感词 + 图片质量检测（清晰度、内容相关） |
| 人工审核 | 后台 | 品种名合理性、品种特征准确性、与现有品种是否重复 |
| 合并 | 人工 | 当新品种与现有品种重复时，合并到已有条目 |

---

## 管理后台 [Phase 2+]

### 后台定位

| 维度 | 说明 |
|------|------|
| 用户 | 运营人员 / 管理员（非 App 用户） |
| 认证 | 独立于 App，使用 Spring Security + JWT |
| 数据库连接 | JDBC 直连 Supabase PostgreSQL（service_role） |
| 部署 | 独立服务，独立部署 |

### 页面结构

```
/admin                    # 后台首页 → 重定向到 /dashboard
├── /login                # 管理员登录
│
├── /dashboard            # 仪表盘
│   ├── 今日概览卡片
│   │   ├── 新增用户数 (今日/昨日/本周)
│   │   ├── 新增植物数
│   │   ├── 识别调用次数
│   │   └── 待审核品种数 (带 badge 提醒)
│   ├── 趋势图 (ECharts/Chart.js)
│   │   ├── 用户增长趋势 (7日/30日)
│   │   ├── 识别成功率趋势
│   │   └── 图鉴覆盖度 (已内置物种数 / 目标数)
│   └── 最近审核活动
│
├── /species              # 图鉴管理
│   ├── 物种列表 (分页表格)
│   │   ├── 字段: 学名、常用名、科属、品类、难度、状态、创建时间
│   │   ├── 搜索: 中英文名 / 科属
│   │   ├── 筛选: 品类 / 层级 (物种/品种) / 状态
│   │   └── 操作: [编辑] [删除] [查看品种]
│   ├── 创建新物种 (表单页面)
│   │   ├── 必填: 学名、常用名、科属、品类、光照/水分/温度
│   │   └── 选填: 描述、原产地、土壤、湿度、难度、毒性
│   ├── 编辑物种 (同创建表单，预填数据)
│   ├── 品种管理 (在物种详情下)
│   │   ├── 品种列表
│   │   ├── 添加品种 (手动输入品种名 + 特征)
│   │   └── 编辑/删除品种
│   └── 批量导入
│       ├── 上传 JSON/CSV
│       ├── 预览导入数据
│       ├── 冲突检测（同名/同学名的处理策略：跳过/覆盖/新建）
│       └── 导入结果（成功数/失败数/失败原因）
│
├── /review               # 品种审核
│   ├── 审核队列 (Tab: 待审核 / 已审核 / 已拒绝)
│   ├── 审核详情页
│   │   ├── 用户提交的品种名 + 所属物种
│   │   ├── 用户上传的原图 (大图预览)
│   │   ├── Seedream 生成的彩绘插图
│   │   ├── 品种特征标签
│   │   ├── 创建者信息 (用户名、邮箱)
│   │   ├── 查重结果 (自动检测的相似品种列表)
│   │   └── 操作按钮
│   │       ├── [✓ 通过] → 状态改为 approved，对 App 用户可见
│   │       ├── [✗ 拒绝] → 填写拒绝原因，通知创建者
│   │       └── [⇄ 合并] → 选择目标条目，合并并标记 merged
│   └── 审核统计 (通过率、平均审核时间、待处理量)
│
├── /users                # 用户管理
│   ├── 用户列表 (分页表格)
│   │   ├── 字段: 头像、用户名、邮箱、注册时间、植物数、记录数、状态
│   │   ├── 搜索: 用户名/邮箱
│   │   └── 操作: [禁用] [激活] [查看详情]
│   └── 用户详情页
│       ├── 基本信息
│       ├── 该用户的植物列表
│       ├── 该用户的养护记录
│       └── 该用户的品种贡献历史
│
└── /settings             # 系统设置
    ├── 品类管理 (CRUD 品类标签)
    ├── 管理员管理 (添加/移除管理员)
    ├── AI 模型配置 (智谱 API Key 等)
    └── 数据导出 (导出植物数据/用户数据为 CSV)

### 认证方案

```
┌─────────────────────────────────────────────────┐
│               Spring Security Chain               │
├─────────────────────────────────────────────────┤
│                                                   │
│  Login: POST /api/admin/login                     │
│  ├── 用户名/密码 → 校验数据库管理员表               │
│  └── 成功 → 返回 JWT Token (有效期 8h)            │
│                                                   │
│  鉴权: OncePerRequestFilter                       │
│  ├── 从 Header 提取 Bearer Token                  │
│  ├── 验证 JWT 签名 + 有效期                       │
│  └── 设置 SecurityContext                         │
│                                                   │
│  管理员表独立于 Supabase Auth:                      │
│  CREATE TABLE admin_users (                       │
│    id          SERIAL PRIMARY KEY,                │
│    username    TEXT UNIQUE NOT NULL,              │
│    password    TEXT NOT NULL,        -- bcrypt    │
│    display_name TEXT NOT NULL,                    │
│    role        TEXT DEFAULT 'admin',              │
│    is_active   BOOLEAN DEFAULT true,              │
│    last_login  TIMESTAMPTZ,                       │
│    created_at  TIMESTAMPTZ DEFAULT NOW()          │
│  );                                               │
└─────────────────────────────────────────────────┘
```

> **为什么不复用 user_profiles 的 role 字段？** 管理员和 App 用户是两个独立的身份体系。管理员登录后台用的是独立的用户名/密码，不经过 Supabase Auth，所以需要独立的管理员表。App 用户表的 `role` 字段可以留作后续扩展（如"普通用户 vs 付费用户"）。

### API 设计

所有后台 API 以 `/api/admin/` 为前缀，需要 JWT 认证。

| 方法 | 路径 | 功能 |
|------|------|------|
| POST | /api/admin/login | 管理员登录 |
| POST | /api/admin/logout | 管理员登出 |
| GET | /api/admin/dashboard/stats | 仪表盘统计数据 |
| | | |
| GET | /api/admin/species | 物种列表 (分页+搜索+筛选) |
| POST | /api/admin/species | 创建物种 |
| GET | /api/admin/species/{id} | 物种详情 |
| PUT | /api/admin/species/{id} | 更新物种 |
| DELETE | /api/admin/species/{id} | 删除物种 |
| POST | /api/admin/species/import | 批量导入 |
| | | |
| GET | /api/admin/reviews | 审核列表 (分页+状态筛选) |
| GET | /api/admin/reviews/{id} | 审核详情 |
| POST | /api/admin/reviews/{id}/approve | 通过审核 |
| POST | /api/admin/reviews/{id}/reject | 拒绝（需填写原因） |
| POST | /api/admin/reviews/{id}/merge | 合并到已有条目 |
| | | |
| GET | /api/admin/users | 用户列表 |
| GET | /api/admin/users/{id} | 用户详情 |
| POST | /api/admin/users/{id}/disable | 禁用用户 |
| POST | /api/admin/users/{id}/enable | 启用用户 |
| | | |
| GET | /api/admin/settings/categories | 品类列表 |
| POST | /api/admin/settings/categories | 创建品类 |
| PUT | /api/admin/settings/categories/{id} | 更新品类 |
| DELETE | /api/admin/settings/categories/{id} | 删除品类 |
| GET | /api/admin/settings/export | 数据导出 |

### 数据库直连安全说明

| 安全措施 | 说明 |
|---------|------|
| 独立认证 | 后台 JWT 与 App 的 Supabase Auth 完全隔离 |
| 网络隔离 | Spring Boot 部署在内部网络或 VPN 后，不对公网暴露 |
| 最小权限 | `service_role` 有全部权限，所以必须做好鉴权 |
| 操作审计 | 所有写操作记录操作人、操作时间、操作内容 |
| 密码策略 | 管理员密码 bcrypt 加密，最低 12 位

---

## UI/UX 设计规范

### 视觉风格

- **配色方案**

| 角色 | 色值 | 用途 |
|------|------|------|
| 主色 | #2D7D46 (森林绿) | 品牌色、主要按钮、选中态 |
| 辅色 | #8BC34A (嫩绿) | 次要元素、进度条 |
| 强调色 | #FF8C5A (暖橙) | CTA、重要提醒、勋章 |
| 背景 | #F8FBF5 (柔白绿) | 页面背景 |
| 卡片 | #FFFFFF | 卡片背景 |
| 文字主 | #2C3E2D | 正文 |
| 文字辅 | #7A9A7A | 辅助文字 |
| 分割线 | #E8F0E5 | 边框/分割线 |

- **字体**：系统字体（SF Pro / PingFang SC），无自定义字体以减小包体积
- **图标**：Ionicons
- **圆角**：卡片 16px，按钮 10px，标签 20px

### 页面状态统一规范

每个页面必须处理 5 种状态：

| 状态 | 表现 | 示例文案 |
|------|------|---------|
| **Loading** | Skeleton 骨架屏（非转圈） | — |
| **Empty** | 插画 + 文案 + CTA | "还没有植物，拍照识别你的第一棵植物吧！" |
| **Error** | 错误提示 + 重试按钮 | "加载失败，请检查网络后重试" |
| **Offline** | 顶部 Banner + 数据标记 | "你已离线，部分功能不可用" |
| **Normal** | 正常内容 | — |

### 交互微动效

| 元素 | 动效 | 触发 |
|------|------|------|
| 图鉴卡片 | 淡入 + 上移 (FadeInUp) | 页面进入 |
| 品种收集完成 | 缩放 + 粒子效果 | 新品种点亮 |
| 按钮点击 | 缩小回弹 (Scale 0.95→1) | 点击 |
| Tab 切换 | 无过渡（即刻切换） | 点击 Tab |
| 列表 | 惯性滚动 | 滑动手势 |
| 拍照识别 | 逐行扫描动画 | 识别中 |

---

## 技术架构

### 系统架构图

**MVP 架构（Phase 1）：**

```
                    ┌───────────────────────────┐
                    │       Supabase             │
                    │  (PostgreSQL + Auth        │
                    │   + Storage + Edge Func)   │
                    └────┬──────────────┬────────┘
                         │              │
                     anon key      Edge Functions
                   + RLS 鉴权        (LLM 代理)
                         │              │
                   ┌─────▼──────┐ ┌─────▼──────────────┐
                   │  Expo RN   │ │  Supabase Edge    │
                   │   (App)    │ │  Functions        │
                   │            │ │  (AI 识别调用)     │
                   └────────────┘ └───────────────────┘
```

**完整架构（Phase 2+）：**

```
                    ┌───────────────────────────┐
                    │       Supabase             │
                    │  (PostgreSQL + Auth        │
                    │   + Storage + Edge Func)   │
                    └────┬──────────────┬────────┘
                         │              │
                     anon key      JDBC 直连
                   + RLS 鉴权     (service_role)
                         │              │
                   ┌─────▼──────┐ ┌─────▼──────────────┐
                   │  Expo RN   │ │  Spring Boot Admin │
                   │   (App)    │ │  (后台管理系统)      │
                   │            │ │  Spring Security    │
                   │  + RLS     │ │  + JWT 独立认证     │
                   └────────────┘ └────────────────────┘
                                        │
                                   ┌────▼────┐
                                   │ 后台页面  │
                                   │Thymeleaf │
                                   │/模板引擎  │
                                   └─────────┘
```

### 技术选型

**MVP 技术栈（Phase 1）：**

| 层 | 选型 | 版本 | 选型理由 |
|---|------|------|---------|
| 前端框架 | Expo (React Native) | SDK 56 | 三端复用、快速迭代 |
| 路由 | expo-router | 最新 | 文件路由、类型安全 |
| 语言 (App) | TypeScript | 5.x | 类型安全 |
| 后端 BaaS | Supabase | 最新 | Auth + PostgreSQL + Storage 一体化 |
| AI / LLM | 智谱 GLM-4V-Flash | 最新 | 多模态视觉理解，国内直连，免费 |
| 状态管理 (App) | React Context + useReducer | — | 够用、不引入额外依赖 |
| 本地存储 (App) | AsyncStorage | — | 简单缓存 |
| 图片处理 (App) | expo-image-picker + expo-image-manipulator | — | 拍照 + 压缩 |

**Phase 2+ 技术栈：**

| 层 | 选型 | 版本 | 选型理由 |
|---|------|------|---------|
| 语言 (后台) | Java | 17+ | 熟悉 Spring Boot 生态 |
| 后台框架 | Spring Boot | 3.x | 成熟的 Web MVC + Security |
| 后台 UI | Thymeleaf / 或其他模板引擎 | — | 后台页面渲染 |
| 插图生成 | Seedream 4.5 | — | 统一的彩绘风格输出 |
| 本地存储 (App) | AsyncStorage + SQLite (expo-sqlite) | — | 离线数据持久化 |
| 通知 (App) | expo-notifications | — | 推送通知 |

### 项目结构

**MVP 项目结构（Phase 1）：**

```
plant-care-app/
├── app/                          # expo-router 路由
│   ├── _layout.tsx               # 根布局
│   ├── (auth)/
│   │   ├── _layout.tsx
│   │   ├── login.tsx
│   │   └── register.tsx
│   ├── (tabs)/
│   │   ├── _layout.tsx
│   │   ├── index.tsx             # 首页
│   │   ├── collection.tsx        # 我的植物
│   │   ├── encyclopedia.tsx      # 图鉴
│   │   └── profile.tsx           # 个人
│   ├── identify/
│   │   ├── index.tsx
│   │   ├── scanning.tsx
│   │   ├── result.tsx
│   │   ├── cultivar-result.tsx
│   │   ├── celebrate.tsx
│   │   └── add-to-collection.tsx
│   └── plant/
│       ├── [id].tsx
│       └── species/
│           └── [speciesId].tsx
│
├── src/
│   ├── components/               # 共享组件
│   │   ├── ui/                   # Button, Card, SearchBar, EmptyState, ErrorState
│   │   ├── plant/                # PlantCard, SpeciesCard, CultivarCard
│   │   └── animations/           # FadeInView, ScaleButton, SkeletonLoader
│   │
│   ├── contexts/                 # React Context
│   │   ├── AuthContext.tsx
│   │   ├── CollectionContext.tsx
│   │   └── ThemeContext.tsx
│   │
│   ├── hooks/                    # 自定义 Hooks
│   │   ├── useAuth.ts
│   │   ├── usePlants.ts
│   │   ├── useSpecies.ts
│   │   ├── useIdentify.ts
│   │
│   ├── services/
│   │   ├── supabase/
│   │   │   ├── client.ts        # Supabase 客户端初始化
│   │   │   ├── auth.ts          # 认证服务
│   │   │   ├── species.ts       # 图鉴数据访问
│   │   │   ├── plants.ts        # 用户植物 CRUD
│   │   │   ├── storage.ts       # 文件上传
│   │   │   └── sync.ts          # 离线同步 [Phase 2+]
│   │   │
│   │   ├── llm/
│   │   │   ├── client.ts        # LLM 客户端（含重试/超时）
│   │   │   └── identify.ts      # 植物识别
│   │   │   ├── diagnose.ts      # 问题诊断 [Phase 2+]
│   │   │   └── care-suggest.ts  # 养护建议 [Phase 2+]
│   │   │
│   │   ├── weather.ts           # 天气 API [Phase 2+]
│   │   └── illustration.ts      # Seedream 4.5 插图生成 [Phase 2+]
│   │
│   ├── types/
│   │   ├── index.ts             # 所有类型定义
│   │   ├── supabase.ts          # Supabase 生成的类型
│   │   └── llm.ts               # LLM 交互类型
│   │
│   ├── theme/
│   │   └── index.ts             # 主题令牌
│   │
│   ├── data/
│   │   └── species.json         # Phase 1 种子数据
│   │
│   └── utils/
│       ├── date.ts              # 日期工具
│       ├── image.ts             # 图片压缩
│       ├── validation.ts        # 表单校验
│       └── error-handler.ts     # 统一错误处理
│
├── scripts/
│   └── generate-species-data.ts # 图鉴种子数据生成脚本
│
├── supabase/
│   ├── migrations/
│   └── seed.sql
│
└── assets/
    └── images/
        └── illustrations/       # 彩绘插图 [Phase 2+]

#### 管理后台项目结构 [Phase 2+]

```
plant-admin/
├── src/main/java/com/plantadmin/
│   ├── PlantAdminApplication.java       # Spring Boot 入口
│   │
│   ├── config/
│   │   ├── SecurityConfig.java          # Spring Security + JWT
│   │   ├── SupabaseConfig.java          # JDBC 连接配置
│   │   └── CorsConfig.java              # CORS（预留 API 扩展）
│   │
│   ├── controller/
│   │   ├── AuthController.java          # 后台登录/登出
│   │   ├── SpeciesController.java       # 图鉴 CRUD
│   │   ├── ReviewController.java        # 品种审核
│   │   ├── UserController.java          # 用户管理
│   │   └── StatsController.java         # 数据统计
│   │
│   ├── service/
│   │   ├── SpeciesService.java
│   │   ├── ReviewService.java
│   │   ├── UserService.java
│   │   └── StatsService.java
│   │
│   ├── repository/
│   │   ├── SpeciesRepository.java
│   │   ├── UserPlantRepository.java
│   │   ├── CareRecordRepository.java
│   │   └── UserProfileRepository.java
│   │
│   ├── model/
│   │   ├── PlantSpecies.java
│   │   ├── UserPlant.java
│   │   ├── UserProfile.java
│   │   └── AdminUser.java
│   │
│   ├── dto/
│   │   ├── ReviewRequest.java
│   │   ├── SpeciesCreateRequest.java
│   │   └── StatsResponse.java
│   │
│   └── security/
│       ├── JwtTokenProvider.java
│       ├── AdminAuthenticationFilter.java
│       └── AdminUserDetailsService.java
│
├── src/main/resources/
│   ├── application.yml                 # 数据库连接 + 应用配置
│   ├── templates/                      # Thymeleaf 页面模板
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── species-list.html
│   │   ├── species-edit.html
│   │   ├── review-list.html
│   │   ├── review-detail.html
│   │   ├── user-list.html
│   │   └── stats.html
│   └── static/
│       └── css/                        # 后台样式
│
├── pom.xml
└── Dockerfile
```

### 数据库直连配置

```yaml
# application.yml
spring:
  datasource:
    url: jdbc:postgresql://db.<project-ref>.supabase.co:5432/postgres
    username: postgres
    password: ${SUPABASE_SERVICE_ROLE_KEY}
    driver-class-name: org.postgresql.Driver
  jpa:
    hibernate:
      ddl-auto: validate      # 不自动建表，使用 Supabase 的 migration
    properties:
      hibernate:
        dialect: org.hibernate.dialect.PostgreSQLDialect
```

> ⚠️ Spring Boot 使用 `service_role` 密钥直连 PostgreSQL，绕过 RLS，拥有所有权限。
> 所以后台必须是独立认证体系，不能暴露给普通用户。

#### ⚠️ 连接注意事项（实测记录）

**1. 新版 Supabase 项目 `db.<ref>.supabase.co` DNS 不解析**

较新的 Supabase 平台项目不再支持传统 `db.<project-ref>.supabase.co:5432` 格式的直连。DNS 查询返回 `ENOTFOUND`。解决途径：

| 方式 | 说明 | 可用性 |
|------|------|--------|
| Connection Pooler (Session 模式) | `aws-0-{region}.pooler.supabase.com:5432`，用户格式 `postgres.{ref}` | ❌ 部分项目 tenant 未注册 |
| Connection Pooler (Transaction 模式) | `aws-0-{region}.pooler.supabase.com:6543` | ❌ 同上 |
| Supabase Dashboard Connection URI | Project Settings → Database → Connection string → URI 模式 | ✅ 推荐 |
| `psql` 直连 | 使用 Dashboard 提供的完整 URI | ✅ |

**2. Pooler 租户识别问题**

使用 `postgres.{project-ref}` 作为用户名连接 pooler 时，部分项目出现 `(ENOTFOUND) tenant/user postgres.{ref} not found`。实测 14 个 AWS 区域均无法识别该租户，说明该项目的 pooler tenant 可能未启用或需在 Dashboard 中手动开启。

**3. RLS 限制 anon key 写入**

`plant_species` 表的 RLS 策略 `species_insert_auth` 要求 `auth.role() = 'authenticated'`，这意味着：
- anon key 无法 INSERT（包括 Supabase JS SDK 的 `from('plant_species').insert()`）
- 种子数据灌入必须使用 `service_role` key 或直连数据库
- 开发阶段建议：从 Supabase Dashboard 获取 Connection URI，通过 `psql` 执行 INSERT

```
App
└── Providers (AuthProvider + CollectionProvider + SyncProvider)
    └── RootLayout (Stack)
        ├── (auth)               # 未登录
        │   ├── LoginScreen
        │   └── RegisterScreen
        │
        ├── (tabs)/              # 已登录
        │   ├── TabsLayout (TabBar)
        │   │   ├── HomeScreen
        │   │   │   ├── StatsGrid
        │   │   │   ├── QuickActions
        │   │   │   └── ActivityList
        │   │   │       └── ActivityItem
        │   │   │
        │   │   ├── EncyclopediaScreen
        │   │   │   ├── SearchBar
        │   │   │   ├── CategoryTabs
        │   │   │   └── PlantGrid
        │   │   │       └── SpeciesCard
        │   │   │           ├── Illustration (彩绘)
        │   │   │           └── Badge (收集状态)
        │   │   │
        │   │   ├── CollectionScreen
        │   │   │   ├── PlantGrid
        │   │   │   │   └── PlantCard (我的植物)
        │   │   │   └── FAB (拍照)
        │   │   │
        │   │   ├── DiaryScreen
        │   │   │   ├── DiaryFilter
        │   │   │   └── DiaryTimeline
        │   │   │       └── DiaryEntry
        │   │   │
        │   │   └── ProfileScreen
        │   │
        │   └── PlantDetailScreen
        │       ├── PhotoSection
        │       ├── HealthIndicator
        │       ├── BasicInfoCard (昵称/品种/养护/状态)
        │       ├── CareRequirementCards (光照/水分/温度/湿度)
        │       ├── KnowledgeBlock (📖 植物知识)
        │       ├── WeatherTipsCard (🌤️ 当前养护建议)
        │       │   ├── WeatherHeader (季节+天气+定位)
        │       │   ├── TipsGrid (2×2 建议网格)
        │       │   └── RefreshFooter (更新时间+刷新)
        │       ├── QuickCareButtons (浇水/记录)
        │       ├── CareHistoryList
        │       └── ActionButtons (诊断/建议/编辑/删除)
        │
        ├── IdentifyFlow (Modal)
        │   ├── IdentifyCameraScreen
        │   ├── IdentifyingScreen (扫描动画)
        │   ├── SpeciesResultScreen (确认/纠错)
        │   ├── CultivarResultScreen (品种/跳过)
        │   ├── CelebrateScreen (点亮图鉴+品种进度)
        │   └── ResultActionScreen (二选一)
        │       ├── 📕 收录图鉴 (btn-outline, 仅点亮)
        │       └── 🌱 收录并养护 (btn-primary, 点亮+加入养护)
        │
        ├── DiagnoseFlow (Modal)
        │   ├── DiagnoseCameraScreen
        │   └── DiagnoseResultScreen
        │
        ├── SpeciesDetailScreen
        │   ├── SpeciesHero (大图)
        │   ├── CultivarProgress
        │   ├── CultivarGrid
        │   │   └── CultivarCard
        │   ├── CareRequirementCards
        │   └── DescriptionBlock
        │
        └── CultivarDetailScreen
            ├── CultivarHero
            ├── FeatureTags
            └── ContributorInfo
```

### 状态管理架构

```
Context 分层:
├── AuthContext          # 用户认证状态
│   ├── user: User | null
│   ├── session: Session | null
│   ├── isLoading: boolean
│   └── signIn, signUp, signOut
│
├── CollectionContext    # 我的植物数据
│   ├── plants: UserPlant[]
│   ├── selectedPlant: UserPlant | null
│   ├── isLoading: boolean
│   ├── error: Error | null
│   └── addPlant, updatePlant, deletePlant
│
└── SyncContext          # 离线同步队列
    ├── isOnline: boolean
    ├── pendingSyncCount: number
    ├── syncQueue: SyncTask[]
    └── enqueueSync, processQueue
```

**数据流原则：**
- Context 只放跨页面共享的数据
- 页面级状态用组件内 useState
- 服务端数据通过 hooks 获取（自定义 useXxx hooks）
- LLM 调用结果不存入全局状态

---

## 数据模型

### ER 图

```
┌──────────────┐     ┌───────────────┐
│ plant_species│     │  user_plants   │
├──────────────┤     ├───────────────┤
│ id (PK)      │←──┐ │ id (PK)       │
│ parent_id    │   └─│ species_id(FK)│
│ rank         │     │ user_id (FK)  │
│ scientific_  │     │ nickname      │
│   name       │     │ photo_url     │
│ common_names │     │ health        │
│ ...          │     │ pot_size      │
│ illustration_│     │ location      │
│   url        │     │ acquired_at   │
│ created_by   │     │ created_at    │
│ status       │     └───────┬───────┘
└──────────────┘             │
                             │
                    ┌────────▼────────┐
                    │   care_records   │
                    ├─────────────────┤
                    │ id (PK)         │
                    │ plant_id (FK)   │
                    │ user_id (FK)    │
                    │ care_type       │
                    │ performed_at    │
                    │ notes           │
                    │ photo_urls[]    │
                    │ is_problem      │──┐
                    └─────────────────┘  │
                              │          │
                     ┌────────▼──┐  ┌────▼──────────┐
                     │diagnoses  │  │ sync_queue     │
                     ├───────────┤  ├────────────────┤
                     │ id (PK)   │  │ id (PK)       │
                     │ care_id   │  │ user_id (FK)  │
                     │ condition │  │ table_name    │
                     │ severity  │  │ operation     │
                     │ causes[]  │  │ payload (JSONB)│
                     │ treatment │  │ status        │
                     │ steps[]   │  │ created_at    │
                     │ disclaimer│  └────────────────┘
                     └───────────┘
```

### plant_species 表

```sql
CREATE TABLE plant_species (
  id                UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  parent_id         UUID REFERENCES plant_species(id) ON DELETE CASCADE,
  rank              TEXT NOT NULL CHECK (rank IN ('species', 'cultivar', 'variety')),
  scientific_name   TEXT NOT NULL,
  common_names      TEXT[] NOT NULL DEFAULT '{}',
  cultivar_name     TEXT DEFAULT NULL,
  family            TEXT NOT NULL DEFAULT '',
  category          TEXT NOT NULL DEFAULT 'foliage',
  summary           TEXT NOT NULL DEFAULT '',
  description       TEXT NOT NULL DEFAULT '',
  origin            TEXT NOT NULL DEFAULT '',

  -- 养护要求
  light_requirement TEXT CHECK (light_requirement IN ('low_indirect','medium_indirect','bright_indirect','direct_sun')) DEFAULT NULL,
  water_requirement TEXT CHECK (water_requirement IN ('low','moderate','high')) DEFAULT NULL,
  humidity          TEXT DEFAULT NULL,
  soil_type         TEXT DEFAULT NULL,
  temperature_min   INTEGER DEFAULT NULL,
  temperature_max   INTEGER DEFAULT NULL,
  difficulty        INTEGER CHECK (difficulty BETWEEN 1 AND 3) DEFAULT NULL,
  toxicity          TEXT DEFAULT NULL,
  mature_size       TEXT DEFAULT NULL,
  growth_rate       TEXT DEFAULT NULL,
  blooming_season   TEXT DEFAULT NULL,

  -- 品种特征
  distinctive_features TEXT[] NOT NULL DEFAULT '{}',

  -- 媒体
  image_url          TEXT NOT NULL DEFAULT '',
  image_urls         TEXT[] NOT NULL DEFAULT '{}',
  illustration_url   TEXT NOT NULL DEFAULT '',
  illustration_thumb TEXT NOT NULL DEFAULT '',

  -- 用户提交
  is_user_submitted  BOOLEAN NOT NULL DEFAULT false,
  created_by         UUID REFERENCES auth.users(id) ON DELETE SET NULL,
  source_photo_url   TEXT NOT NULL DEFAULT '',
  status             TEXT NOT NULL DEFAULT 'approved'
                     CHECK (status IN ('pending_review', 'approved', 'rejected', 'merged')),
  merged_into_id     UUID REFERENCES plant_species(id) ON DELETE SET NULL,

  -- 搜索向量（用于全文检索）
  search_vector      TSVECTOR,

  created_at         TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at         TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- 索引
CREATE UNIQUE INDEX idx_cultivar_unique_per_species
  ON plant_species(parent_id, cultivar_name)
  WHERE rank = 'cultivar' AND status != 'merged';

CREATE INDEX idx_species_parent ON plant_species(parent_id);
CREATE INDEX idx_species_rank ON plant_species(rank);
CREATE INDEX idx_species_category ON plant_species(category);
CREATE INDEX idx_species_status ON plant_species(status);

-- 全文搜索索引
CREATE INDEX idx_species_search ON plant_species USING GIN(search_vector);

-- 模糊匹配索引（需要启用 pg_trgm）
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE INDEX idx_cultivar_name_trgm ON plant_species
  USING GIN (cultivar_name gin_trgm_ops)
  WHERE rank = 'cultivar';

-- 自动更新 search_vector 的触发器
CREATE OR REPLACE FUNCTION update_species_search_vector()
RETURNS TRIGGER AS $$
BEGIN
  NEW.search_vector :=
    setweight(to_tsvector('simple', coalesce(NEW.scientific_name, '')), 'A') ||
    setweight(to_tsvector('simple', coalesce(array_to_string(NEW.common_names, ' '), '')), 'A') ||
    setweight(to_tsvector('simple', coalesce(NEW.cultivar_name, '')), 'B') ||
    setweight(to_tsvector('simple', coalesce(NEW.family, '')), 'C');
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_update_species_search
  BEFORE INSERT OR UPDATE ON plant_species
  FOR EACH ROW EXECUTE FUNCTION update_species_search_vector();
```

### 继承查询

获取品种的最终养护数据：

```sql
SELECT
  c.id AS cultivar_id,
  c.cultivar_name,
  c.distinctive_features,
  COALESCE(c.light_requirement, p.light_requirement) AS light_requirement,
  COALESCE(c.water_requirement, p.water_requirement) AS water_requirement,
  COALESCE(c.temperature_min, p.temperature_min) AS temperature_min,
  COALESCE(c.temperature_max, p.temperature_max) AS temperature_max,
  COALESCE(c.humidity, p.humidity) AS humidity,
  COALESCE(c.soil_type, p.soil_type) AS soil_type,
  COALESCE(c.difficulty, p.difficulty) AS difficulty,
  COALESCE(c.toxicity, p.toxicity) AS toxicity,
  c.is_user_submitted,
  p.scientific_name AS parent_scientific_name,
  p.common_names AS parent_common_names
FROM plant_species c
LEFT JOIN plant_species p ON c.parent_id = p.id
WHERE c.id = :cultivarId;
```

### 图鉴收集状态（派生数据）

图鉴卡片的三种状态（`undiscovered` / `collected` / `owned`）不直接存储，而是通过以下规则派生：

| 状态 | 判定条件 |
|------|---------|
| `owned` | `user_plants` 中存在该 `species_id` 的记录 |
| `collected` | `user_encyclopedia` 表中有该 `species_id` 的记录（即用户曾经识别过） |
| `undiscovered` | 以上皆否 |

```sql
-- 记录用户点亮过的图鉴（识别即点亮，不论是否养护）
CREATE TABLE user_encyclopedia (
  id             UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id        UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  species_id     UUID NOT NULL REFERENCES plant_species(id) ON DELETE RESTRICT,
  identified_at  TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  unique(user_id, species_id)
);

CREATE INDEX idx_user_encyclopedia_user ON user_encyclopedia(user_id);
```

查询图鉴状态的示例 SQL：

```sql
SELECT
  ps.id,
  ps.common_names,
  CASE
    WHEN up.id IS NOT NULL THEN 'owned'
    WHEN ue.id IS NOT NULL THEN 'collected'
    ELSE 'undiscovered'
  END AS collection_status,
  up.nickname,
  ue.identified_at
FROM plant_species ps
LEFT JOIN user_encyclopedia ue
  ON ue.species_id = ps.id AND ue.user_id = auth.uid()
LEFT JOIN user_plants up
  ON up.species_id = ps.id AND up.user_id = auth.uid()
WHERE ps.rank = 'species' AND ps.status = 'approved';
```

### 其他表

```sql
CREATE TABLE user_plants (
  id             UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id        UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  species_id     UUID NOT NULL REFERENCES plant_species(id) ON DELETE RESTRICT,
  nickname       TEXT NOT NULL,
  photo_url      TEXT NOT NULL DEFAULT '',
  health         TEXT NOT NULL DEFAULT 'good' CHECK (health IN ('good','fair','poor')),
  pot_size       TEXT DEFAULT '',
  location       TEXT DEFAULT '',
  acquired_at    DATE DEFAULT CURRENT_DATE,
  last_watered_at TIMESTAMPTZ,
  last_fertilized_at TIMESTAMPTZ,
  care_count     INTEGER NOT NULL DEFAULT 0,
  created_at     TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at     TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_user_plants_user ON user_plants(user_id);
CREATE INDEX idx_user_plants_species ON user_plants(species_id);

-- 每用户每物种最多一条（同一品种不重复添加）
CREATE UNIQUE INDEX idx_user_plant_unique
  ON user_plants(user_id, species_id);


CREATE TABLE care_records (
  id             UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id        UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  plant_id       UUID NOT NULL REFERENCES user_plants(id) ON DELETE CASCADE,
  care_type      TEXT NOT NULL CHECK (care_type IN ('watering','fertilizing','repotting','pruning','misting','pest_treatment','other')),
  performed_at   TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  notes          TEXT NOT NULL DEFAULT '',
  photo_urls     TEXT[] NOT NULL DEFAULT '{}',
  is_problem     BOOLEAN NOT NULL DEFAULT false,
  created_at     TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_care_records_plant ON care_records(plant_id);
CREATE INDEX idx_care_records_user ON care_records(user_id);
CREATE INDEX idx_care_records_date ON care_records(performed_at DESC);


CREATE TABLE diagnoses (
  id               UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  care_record_id   UUID REFERENCES care_records(id) ON DELETE SET NULL,
  plant_id         UUID NOT NULL REFERENCES user_plants(id) ON DELETE CASCADE,
  user_id          UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  condition_name   TEXT NOT NULL,
  severity         TEXT NOT NULL CHECK (severity IN ('mild','moderate','severe')),
  description      TEXT NOT NULL DEFAULT '',
  possible_causes  TEXT[] NOT NULL DEFAULT '{}',
  treatment_steps  TEXT[] NOT NULL DEFAULT '{}',
  prevention_tips  TEXT[] NOT NULL DEFAULT '{}',
  confidence       REAL,
  disclaimer       TEXT NOT NULL DEFAULT '',
  is_resolved      BOOLEAN NOT NULL DEFAULT false,
  created_at       TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_diagnoses_plant ON diagnoses(plant_id);
CREATE INDEX idx_diagnoses_user ON diagnoses(user_id);


-- 离线同步队列
CREATE TABLE sync_queue (
  id             UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id        UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  table_name     TEXT NOT NULL,
  operation      TEXT NOT NULL CHECK (operation IN ('insert','update','delete')),
  record_id      UUID NOT NULL,
  payload        JSONB NOT NULL,
  status         TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','processing','done','failed')),
  retry_count    INTEGER NOT NULL DEFAULT 0,
  error_message  TEXT DEFAULT '',
  created_at     TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_sync_queue_user_status ON sync_queue(user_id, status);


CREATE TABLE user_profiles (
  id            UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
  username      TEXT UNIQUE NOT NULL,
  display_name  TEXT NOT NULL DEFAULT '',
  avatar_url    TEXT NOT NULL DEFAULT '',
  role          TEXT NOT NULL DEFAULT 'user'
                CHECK (role IN ('user', 'admin', 'super_admin')),
  is_disabled   BOOLEAN NOT NULL DEFAULT false,
  created_at    TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

### RLS 策略

```sql
-- plant_species: 公开读取，认证用户提交
ALTER TABLE plant_species ENABLE ROW LEVEL SECURITY;

CREATE POLICY "species_select_public" ON plant_species
  FOR SELECT USING (status IN ('approved', 'pending_review'));

CREATE POLICY "species_insert_auth" ON plant_species
  FOR INSERT WITH CHECK (auth.role() = 'authenticated');
-- ⚠️ 该策略意味着：anon key 无法 INSERT，种子数据灌入需要 service_role 或直连

CREATE POLICY "species_update_owner" ON plant_species
  FOR UPDATE USING (created_by = auth.uid());


-- user_plants: 仅本人可见
ALTER TABLE user_plants ENABLE ROW LEVEL SECURITY;

CREATE POLICY "plants_select_own" ON user_plants
  FOR SELECT USING (user_id = auth.uid());

CREATE POLICY "plants_insert_own" ON user_plants
  FOR INSERT WITH CHECK (user_id = auth.uid());

CREATE POLICY "plants_update_own" ON user_plants
  FOR UPDATE USING (user_id = auth.uid());

CREATE POLICY "plants_delete_own" ON user_plants
  FOR DELETE USING (user_id = auth.uid());


-- care_records: 仅本人可见
ALTER TABLE care_records ENABLE ROW LEVEL SECURITY;
CREATE POLICY "records_select_own" ON care_records FOR SELECT USING (user_id = auth.uid());
CREATE POLICY "records_insert_own" ON care_records FOR INSERT WITH CHECK (user_id = auth.uid());
CREATE POLICY "records_delete_own" ON care_records FOR DELETE USING (user_id = auth.uid());


-- diagnoses: 仅本人可见
ALTER TABLE diagnoses ENABLE ROW LEVEL SECURITY;
CREATE POLICY "diagnoses_select_own" ON diagnoses FOR SELECT USING (user_id = auth.uid());
CREATE POLICY "diagnoses_insert_own" ON diagnoses FOR INSERT WITH CHECK (user_id = auth.uid());
CREATE POLICY "diagnoses_update_own" ON diagnoses FOR UPDATE USING (user_id = auth.uid());


-- user_encyclopedia: 仅本人可见
ALTER TABLE user_encyclopedia ENABLE ROW LEVEL SECURITY;
CREATE POLICY "encyclopedia_select_own" ON user_encyclopedia FOR SELECT USING (user_id = auth.uid());
CREATE POLICY "encyclopedia_insert_own" ON user_encyclopedia FOR INSERT WITH CHECK (user_id = auth.uid());
```

---

## LLM 集成设计

### API 架构

```
App ──→ [Edge Function / 后端代理] ──→ 智谱 GLM-4V API
            ↑                          ↑
        缓存层                     API Key 安全存储
       (相同图片 24h)              不在客户端暴露
```

**为什么不需要后端代理（MVP 阶段不需要）**
- Supabase Edge Functions 作为 LLM 代理
- 或用 Next.js API Routes（如果使用 Next.js）
- MVP 可直接从客户端调智谱 GLM-4V API（使用 user-scoped API key 或临时 token）
- 但需要在客户端做 API key 保护

**推荐方案：Supabase Edge Functions**
- 每个 LLM 功能一个 Edge Function
- Edge Function 持有 API Key（环境变量）
- 客户端通过 Supabase 认证后的请求调用 Edge Function
- Edge Function 做缓存（相同图片 24h 内返回缓存结果）
- **国内直连优势**：GLM-4V API 无需代理，延迟更低

**GLM-4V 兼容性说明：**
- 智谱 API 兼容 OpenAI 格式，可直接使用 OpenAI SDK 调用
- 仅需修改 baseURL 为 `https://open.bigmodel.cn/api/paas/v4/`
- 模型名：`glm-4v-flash`（免费） / `glm-4v`（付费高精度）

### 植物识别 Prompt

```
System: 你是植物识别专家。你需要根据用户提供的植物照片，识别出植物的物种和品种。

识别规则：
1. 优先识别到品种级别（如 "Caladium bicolor 'Pink Splash'"）
2. 如果只能确认到物种级别，返回 species 信息并在 alternatives 中列出可能的品种
3. 置信度低于 60% 时，在 alternatives 中提供 2-3 个候选物种
4. 对于不在已知列表中的植物，根据植物学特征给出最接近的物种判断
5. 返回结构化 JSON，不要包含 markdown 代码块标记
6. 品种名使用 cultivar_name 字段，不要和 scientific_name 混淆

返回格式：
{
  "species": {
    "scientificName": "Jasminum sambac",
    "commonNames": ["茉莉花", "Arabian Jasmine"],
    "family": "Oleaceae",
    "confidence": 0.98,
    "visualCues": ["白色重瓣花", "卵形叶片", "攀援灌木"]
  },
  "cultivar": {
    "cultivarName": "Grand Duke of Tuscany",
    "commonNames": ["笔尖茉莉"],
    "parentSpeciesName": "Jasminum sambac",
    "confidence": 0.85,
    "distinctiveFeatures": ["花型饱满", "重瓣层次多", "香气浓郁"]
  },
  "alternatives": [
    { "scientificName": "Jasminum multiflorum", "commonNames": ["毛茉莉"], "reason": "花型相似但叶片不同" }
  ]
}

如果完全无法识别（不是植物、图片太模糊等）：
{
  "error": "无法识别",
  "reason": "未在图片中找到植物 / 图片过于模糊 / 图片中不是植物"
}
```

### 问题诊断 Prompt

```
System: 你是植物病理学专家。根据用户提供的照片和养护历史，诊断植物问题。

用户会提供：
1. 问题部位照片（叶片/茎干/根部/花朵等）
2. 植物品种信息
3. 最近的养护历史
4. 用户描述的症状

返回格式：
{
  "conditionName": "叶斑病",
  "severity": "moderate",
  "description": "叶片出现褐色圆形病斑，边缘有黄色晕圈...",
  "possibleCauses": [
    {"cause": "真菌感染（Cercospora spp.）", "probability": "high"},
    {"cause": "浇水过多导致根部腐烂", "probability": "medium"}
  ],
  "treatmentSteps": [
    {"step": 1, "action": "剪除所有病叶", "detail": "使用消毒剪刀...", "difficulty": "easy"},
    {"step": 2, "action": "喷洒杀菌剂", "detail": "推荐使用...", "difficulty": "medium"}
  ],
  "preventionTips": [
    "保持叶片干燥",
    "增加植株间通风"
  ],
  "disclaimer": "本诊断由 AI 生成，仅供参考。严重情况建议咨询专业园艺师。"
}
```

### 养护建议 Prompt

```
System: 你是植物养护专家。根据用户植物信息和养护历史，给出个性化养护建议。

参考数据：
- 植物: {species_name} ({scientific_name})
- 品种: {cultivar_name}
- 当前季节: {current_season}
- **当前天气: {weather_condition}, {temperature}°C, 湿度 {humidity}%**
- **用户地区: {city_name}**
- 上次浇水: {last_watered}
- 上次施肥: {last_fertilized}
- 最近记录: {recent_care_records}

返回格式：
{
  "watering": {
    "advice": "土壤表面干燥后再浇水，夏季约每3-4天一次",
    "priority": "high"
  },
  "lighting": {
    "advice": "当前放在明亮散射光处，避免阳光直射",
    "priority": "medium"
  },
  "seasonal": {
    "advice": "夏季生长旺盛期，可每月施一次薄肥",
    "priority": "medium"
  },
  "topAction": {
    "action": "该施肥了",
    "reason": "距上次施肥已超过30天，正值生长季",
    "priority": "high"
  }
}
```

### LLM 成本控制

| 功能 | 模型 | 平均请求大小 | 每次成本 | 月预估 (1000 用户) |
|------|------|------------|---------|------------------|
| 植物识别 | GLM-4V | ~500KB 图片 | ~¥0.008 | ~¥12 (日均 5 次识别) |
| 问题诊断 | GLM-4V | ~500KB 图片 | ~¥0.008 | ~¥7.2 (日均 3 次诊断) |
| 养护建议 | GLM-4V-Flash | 纯文本 | **免费** | **¥0** |
| 插图生成 | Seedream 4.5 | — | ~$0.04 | 按创建次数计 |

**优化策略：**
1. **图片压缩**：上传前压缩至 1024px 以内，JPEG 质量 80%
2. **缓存**：相同图片 24h 内不重复识别（用图片 hash）
3. **模型分级**：识别/诊断用 GLM-4V（高精度），养护建议用 GLM-4V-Flash（免费）
4. **频率限制**：免费用户每日识别上限 10 次，诊断 5 次
5. **批处理**：养护建议可以批量生成（如每天凌晨计算所有植物的建议）
6. **天气缓存**：天气数据缓存 30 分钟，减少 API 调用次数

### 降级策略

| 故障场景 | 降级方案 |
|---------|---------|
| 智谱 API 不可用 | 本地植物数据库兜底（仅匹配常见植物）→ 显示"AI 暂时不可用" → 手动搜索 |
| Seedream 4.5 不可用 | CSS 滤镜将原图转为彩绘风格 → 用户可手动上传插图 |
| 网络超时 | 前端重试 2 次（指数退避：2s → 5s）→ 提示用户稍后重试 |
| API Key 过期 | Edge Function 返回 401 → 前端提示"服务维护中" |

---

## 离线策略

### 离线能力分级

| 功能 | 在线 | 离线 |
|------|------|------|
| 浏览图鉴 | ✅ 最新数据 | ✅ 缓存数据 |
| 查看我的植物 | ✅ 最新数据 | ✅ 本地数据 |
| 新建养护记录 | ✅ 即时保存 | ✅ 本地保存，联网后同步 |
| 添加植物 | ✅ 即时保存 | ✅ 本地保存，联网后同步 |
| 拍照识别 | ✅ 即时 | ❌ 提示需要网络 |
| AI 诊断 | ✅ 即时 | ❌ 提示需要网络 |
| 登录 | ✅ | ❌ |
| 同步 | ✅ | ❌（自动排队） |

### 本地存储架构

```
AsyncStorage:
├── auth_session          # 登录 session
├── cached_species        # 图鉴缓存 (JSON)
├── cached_categories     # 分类数据
└── user_preferences      # 用户偏好

SQLite (expo-sqlite):
├── user_plants           # 我的植物（离线副本）
├── care_records          # 养护记录（离线副本）
├── diagnoses             # 诊断结果（离线副本）
└── sync_queue            # 离线操作队列
```

### 同步冲突策略

- **Last-Write-Wins**: 以最后修改时间为准
- **客户端优先**: 离线期间的操作在联网后先提交
- **冲突标记**: 如果服务端数据更新比本地晚，保留服务端版本并在 App 内提示

---

## 搜索实现

### 搜索范围

| 搜索范围 | 字段 | 权重 |
|---------|------|------|
| 科学名 | scientific_name | 高 |
| 常用名 | common_names (中文/英文) | 高 |
| 品种名 | cultivar_name | 中 |
| 科属 | family | 低 |

### 搜索实现方案

**Phase 1 (本地 JSON):**
- 全量加载到内存，前端过滤
- 使用 Fuse.js 做模糊搜索
- 搜索阈值：0.4

**Phase 2 (Supabase):**
- 使用 PostgreSQL 全文检索 (TSVECTOR)
- `to_tsvector('simple', scientific_name)`
- `websearch_to_tsquery()` 支持自然语言搜索
- 拼音搜索：使用 `pg_search` 或拼音转换插件

### 搜索体验

- 实时搜索（输入即搜索，300ms debounce）
- 搜索结果按权重排序
- 无结果时显示：未找到"xxx"，试试其他关键词？ / 点击创建新品种
- 搜索历史（本地存储，最近 10 条）

---

## 导航与路由

### 路由设计

```
/app
├── _layout.tsx               # 根 Stack
│
├── (auth)/_layout.tsx        # 未登录组
│   ├── login.tsx             # /login
│   └── register.tsx          # /register
│
├── (tabs)/_layout.tsx        # Tab 导航
│   ├── index.tsx             # / (首页)
│   ├── encyclopedia.tsx      # /encyclopedia (图鉴)
│   ├── collection.tsx        # /collection (我的植物)
│   ├── diary.tsx             # /diary (日记)
│   └── profile.tsx           # /profile (个人)
│
├── identify/
│   ├── index.tsx             # /identify (拍照/选图)
│   ├── scanning.tsx          # /identify/scanning (识别动画)
│   ├── species-result.tsx    # /identify/species-result
│   ├── cultivar-result.tsx   # /identify/cultivar-result
│   ├── celebrate.tsx         # /identify/celebrate (点亮)
│   └── add-to-collection.tsx # /identify/add-to-collection
│
├── diagnose/
│   ├── index.tsx             # /diagnose (拍照+描述)
│   └── result.tsx            # /diagnose/result
│
└── plant/
    ├── [id].tsx              # /plant/:id (我的植物详情)
    └── species/
        └── [speciesId].tsx   # /plant/species/:speciesId (图鉴详情)
```

### 导航类型

```typescript
// 路由参数类型
type RootStackParamList = {
  '(tabs)': undefined;
  '(auth)/login': { redirect?: string };
  '(auth)/register': undefined;
  'identify/index': { imageUri?: string };
  'identify/scanning': { imageUri: string };
  'identify/species-result': { species: IdentifyResult['species']; imageUri: string };
  'identify/cultivar-result': { species: IdentifyResult; imageUri: string };
  'identify/celebrate': { type: 'species' | 'cultivar'; name: string; progress: string };
  'identify/add-to-collection': { speciesId: string; cultivarId?: string };
  'diagnose/index': { plantId: string };
  'diagnose/result': { diagnosis: DiagnosisResult; plantId: string };
  'plant/[id]': { id: string };
  'plant/species/[speciesId]': { speciesId: string };
};
```

---

## 图片存储

### 图片类型总览

| 图片类型 | 谁上传 | 访问权限 | 存储桶 | 数量预估 |
|---------|--------|---------|--------|---------|
| 用户植物照片 | 用户 | 仅本人可见 | `plant-photos` | 每盆 1-5 张 |
| 养护记录照片 | 用户 | 仅本人可见 | `plant-photos` | 每次记录 0-3 张 |
| 品种贡献原图 | 用户 | 公开 | `contributions` | 每个新品种 1 张 |
| 图鉴彩绘插图 | 系统生成 | 公开 | `illustrations` | 250+ 张固定资源 |
| 用户头像 | 用户 | 公开 | `avatars` | 每人 1 张 |

### 存储桶设计

```
supabase/storage
├── 📁 plant-photos/         ← 用户私有桶
│   └── {userId}/
│       └── {plantId}/
│           ├── {uuid}_full.jpg     ← 原图 (压缩后 ~200KB)
│           └── {uuid}_thumb.jpg    ← 缩略图 (256px, ~30KB)
│
├── 📁 care-record-photos/  ← 用户私有桶
│   └── {userId}/
│       └── {plantId}/
│           └── {careRecordId}/
│               ├── {uuid}_full.jpg
│               └── {uuid}_thumb.jpg
│
├── 📁 contributions/        ← 公开桶
│   └── {speciesId}/
│       └── {userId}/
│           ├── source.jpg           ← 用户上传原图
│           └── illustration.webp    ← Seedream 4.5 生成的彩绘
│
├── 📁 avatars/               ← 公开桶
│   └── {userId}.jpg
│
└── 📁 illustrations/         ← 公开桶 (只读预置)
    └── {speciesId}.webp
```

### 图片处理管道

```
用户拍照/选图
    │
    ▼
前端压缩 (expo-image-manipulator)
├── 最大边长: 2048px (匹配 GLM-4V API 限制)
├── 格式: JPEG
├── 质量: 80%
└── 输出大小: < 500KB
    │
    ├── 同时生成缩略图 (256px, 质量 60%, ~30KB)
    │
    ▼
上传到 Supabase Storage
├── 使用 upsert（同路径覆盖旧图，避免垃圾文件）
├── cache-control: max-age=31536000 (一年)
└── 返回文件路径
    │
    ▼
前端展示
├── 列表页 → thumb.jpg (256px)
├── 详情页 → full.jpg (2048px)
└── expo-image 自动缓存
```

### 访问策略选择

**两种方案对比：**

| 方案 | 实现 | 优点 | 缺点 |
|------|------|------|------|
| 私有桶 + signedURL | 每次访问需生成签名 URL（有效期 1h） | 安全，真正的私有 | 频繁生成 URL，需缓存，复杂度高 |
| **公开桶 + UUID 路径 + RLS** | 路径包含随机 UUID，RLS 控制 SELECT | 简单，URL 永久有效，无需处理过期 | URL 泄露风险（但 UUID 不可枚举） |

**推荐：公开桶 + UUID 路径 + RLS**
- 路径使用 UUID 命名，无法遍历
- RLS 策略限制 SELECT 权限（私有桶的 RLS 同样能限制 SELECT）
- 避免 signedURL 过期问题，简化前端逻辑
- 后续规模大了可以加一层 CDN 鉴权

### RLS 策略

```sql
-- 私有桶：plant-photos / care-record-photos
-- 仅文件所属用户可读写
CREATE POLICY "users_read_own_photos" ON storage.objects FOR SELECT
  USING (
    bucket_id IN ('plant-photos', 'care-record-photos')
    AND auth.uid()::text = (storage.foldername(name))[1]
  );

CREATE POLICY "users_insert_own_photos" ON storage.objects FOR INSERT
  WITH CHECK (
    bucket_id IN ('plant-photos', 'care-record-photos')
    AND auth.uid()::text = (storage.foldername(name))[1]
  );

CREATE POLICY "users_delete_own_photos" ON storage.objects FOR DELETE
  USING (
    bucket_id IN ('plant-photos', 'care-record-photos')
    AND auth.uid()::text = (storage.foldername(name))[1]
  );

-- 公开桶：contributions / illustrations / avatars
-- 所有人可读，认证用户可写自己的贡献
CREATE POLICY "public_read_all" ON storage.objects FOR SELECT
  USING (bucket_id IN ('contributions', 'illustrations', 'avatars'));

CREATE POLICY "users_upload_contributions" ON storage.objects FOR INSERT
  WITH CHECK (
    bucket_id = 'contributions'
    AND auth.uid()::text = (storage.foldername(name))[2]  -- 路径 segments[1]=speciesId, [2]=userId
  );
```

### 前端上传代码示例

```typescript
import { manipulateAsync, SaveFormat } from 'expo-image-manipulator';

async function uploadPlantPhoto(uri: string, plantId: string) {
  const userId = supabase.auth.getUser().id;
  const uuid = crypto.randomUUID();

  // 1. 压缩原图
  const full = await manipulateAsync(
    uri,
    [{ resize: { width: 2048 } }],
    { format: SaveFormat.JPEG, quality: 0.8 }
  );

  // 2. 生成缩略图
  const thumb = await manipulateAsync(
    full.uri,
    [{ resize: { width: 256 } }],
    { format: SaveFormat.JPEG, quality: 0.6 }
  );

  // 3. 并行上传
  const fullPath = `${userId}/${plantId}/${uuid}_full.jpg`;
  const thumbPath = `${userId}/${plantId}/${uuid}_thumb.jpg`;

  const [fullRes, thumbRes] = await Promise.all([
    supabase.storage.from('plant-photos').upload(fullPath, full.uri, {
      upsert: true, cacheControl: '31536000',
    }),
    supabase.storage.from('plant-photos').upload(thumbPath, thumb.uri, {
      upsert: true, cacheControl: '31536000',
    }),
  ]);

  return {
    fullUrl: supabase.storage.from('plant-photos').getPublicUrl(fullPath).data.publicUrl,
    thumbUrl: supabase.storage.from('plant-photos').getPublicUrl(thumbPath).data.publicUrl,
  };
}
```

### 存储成本估算

| 类型 | 单张大小 | 月增量 (100 DAU) | 月存储费 |
|------|---------|-----------------|---------|
| 植物照片 | ~200KB | 200KB × 3盆 × 1张 × 100 ≈ 60MB | ~$0.01 |
| 养护照片 | ~200KB | 200KB × 15条 × 0.5张 × 100 ≈ 150MB | ~$0.03 |
| 插图 | ~100KB | 250 张一次性 ≈ 25MB | ~$0.003 |
| **合计** | | | **~$0.05/月** |

> 存储几乎免费，带宽才是大头（Supabase 含 2GB 出站流量/月），MVP 阶段足够。

### 注意事项

1. **隐私**：用户图片可能发送到智谱 GLM-4V API 做识别，首次使用时需弹窗说明并获得同意
2. **垃圾文件清理**：用户删除植物时，一并删除关联的图片文件（Edge Function 或客户端删除）
3. **缩略图懒加载**：列表页使用 `{thumb}`，详情页延迟加载 `{full}`
4. **图片质量检测**：用户上传的贡献图片需做基本质量检查（清晰度、是否包含植物），低质量时提示重新拍照

---

## 性能目标

### 性能预算

| 指标 | 目标 | 测量方式 |
|------|------|---------|
| App 冷启动 | < 3s (中端设备) | 从点击图标到首屏可交互 |
| 页面切换 | < 300ms | Navigation 事件 |
| 图鉴列表渲染 | 60fps, 200+ 卡片 | FPS Monitor |
| LLM 识别 | < 10s (含网络) | 从拍照到展示结果 |
| 图片上传 | < 5s (压缩后) | 从选图到上传完成 |
| 离线启动 | 即开即用 | 无网络下启动时间 |
| 包体积 | < 30MB (iOS) | Expo build 输出 |
| 内存使用 | < 200MB | 运行态内存峰值 |

### 优化策略

- **列表虚拟化**：`FlashList` 替代 FlatList（200+ 列表项）
- **图片缓存**：expo-image 自带缓存，CDN 分发
- **懒加载**：离屏 2 屏外的图片不加载
- **预加载**：Tab 切换时预加载相邻页面的数据
- **JS Bundle 分割**：expo-router 自动按路由分包

---

## 成本估算

### 月运营成本

| 项目 | 用量预估 | 月成本 |
|------|---------|--------|
| Supabase Pro | 1 项目 | $25 |
| Supabase Storage | 10GB | ~$2 |
| GLM-4V (识别) | 150 次/日 × ¥0.008 | ~¥36 |
| GLM-4V (诊断) | 90 次/日 × ¥0.008 | ~¥22 |
| GLM-4V-Flash (建议) | 300 次/日 × 免费 | **¥0** |
| Seedream 4.5 (插图) | 月 50 次 × $0.04 | ~$2 |
| **合计** | | **~$147/月** |

### 年化成本 vs 用户量

| 用户量 | 月成本 | 单人成本 | 说明 |
|--------|-------|---------|------|
| 100 DAU | ~$150 | $1.50 | MVP 阶段 |
| 1,000 DAU | ~$500 | $0.50 | LLM 缓存命中率提升 |
| 10,000 DAU | ~$3,000 | $0.30 | 需优化 + 批量处理 |

---

## 风险评估

### 风险矩阵

| 风险 | 概率 | 影响 | 等级 | 缓解措施 |
|------|------|------|------|---------|
| LLM 识别准确率低于预期 | 中 | 高 | 🟡 | 候选列表 + "以上都不是"兜底 + 植物库搜索 + 持续优化 Prompt |
| LLM API 成本超预算 | 高 | 中 | 🟡 | 缓存 + 频率限制 + 降级到 Haiku |
| Supabase 免费层超限 | 中 | 中 | 🟡 | 预估用量，提前升级 |
| 离线同步数据冲突 | 低 | 中 | 🟡 | Last-Write-Wins + 冲突提示 |
| 用户创建重复品种 | 高 | 低 | 🟢 | 多层查重 + 审核流程 |
| 植物图片版权问题 | 低 | 高 | 🟡 | 用户上传内容 UGC，使用条款覆盖 |
| 用户流失快（新鲜感过后） | 高 | 高 | 🔴 | 提醒系统留住用户 + 品种收集驱动回访 |

### 技术债务追踪

| 项 | 说明 | 计划偿还时间 |
|----|------|------------|
| species.json 本地存储 | Phase 1 用本地 JSON，数据更新麻烦 | Phase 3 迁移到 Supabase |
| 无自动化测试 | MVP 阶段手工测试为主 | Phase 2 末开始加 |
| 图片未做 CDN | 直接存储 Supabase | Phase 3 |
| 无国际化 | 仅中文 | 用户量 > 10K 后评估 |

---

## 实施计划

### Phase 1: MVP (4-6 周)

**目标：可用的图鉴 + 植物收藏 + 养护日记**

**Sprint 1: 脚手架 + 图鉴 (1-2 周)**
- [ ] Expo 项目初始化 + expo-router 配置
- [ ] 主题系统、类型定义
- [ ] 脚本生成图鉴种子数据（scripts/generate-species-data.ts）
- [ ] 彩绘插图批量生成（Seedream 4.5）
- [ ] 图鉴列表页（分类 Tab + 搜索 + 卡片网格）
- [ ] 物种详情页 + 品种详情页
- [ ] 5 种页面状态处理（Loading/Empty/Error/Offline/Normal）

**Sprint 2: 植物收藏 + 养护日记 (1-2 周)**
- [ ] Supabase 项目搭建 + Auth 集成
- [ ] 注册/登录页面
- [ ] 我的植物列表 + 空状态 + 手动添加
- [ ] 植物详情页（含健康指示器）
- [x] 养护日记时间线
- [x] 新建/编辑/删除养护记录
- [ ] 品种收集进度展示
- [ ] 离线本地存储 + 同步队列基础

**Sprint 3: 整合打磨 (1 周)**
- [ ] 首页仪表盘
- [ ] 🌟 每日认识一种植物
- [ ] 个人中心 + 统计
- [ ] 品种详情页（继承养护展示）
- [ ] 图鉴收集统计
- [ ] Loading/Empty/Error 状态完整覆盖
- [ ] 基础动效（FadeInUp, ScaleButton, Skeleton）
- [ ] 端到端流程跑通

**Sprint 4: 质量保障 (1 周)**
- [ ] 核心流程测试：注册 → 浏览图鉴 → 添加植物 → 记录养护
- [ ] iOS 真机调试
- [ ] 性能优化（列表渲染、图片加载）
- [ ] Bug 修复
- [ ] 发布到 TestFlight

### Phase 2: AI 功能 (2-3 周)

**Sprint 5: 拍照识别**
- [x] 拍照/选图 UI + 图片压缩
- [x] 智谱 GLM-4V 集成 + Edge Function
- [x] 识别结果展示 + 候选列表选择流程（Top5 + 以上都不是）
- [x] 图鉴点亮庆祝动画
- [x] 加入收藏流程
- [x] 手动搜索兜底

**Sprint 6: AI 诊断 + 养护建议**
- [ ] 问题诊断 UI（拍照 + 描述症状）
- [ ] AI 诊断结果展示
- [ ] 诊断 → 记录为养护记录
- [ ] AI 养护建议（嵌入植物详情页）
- [ ] 新品种自动入库（unverified）

### Phase 3: 云同步 & 增强 (1-2 周)

**Sprint 7: 离线 & 同步**
- [ ] 本地 SQLite 数据层
- [ ] 离线操作队列 + 自动同步
- [ ] 冲突处理 + 同步状态指示
- [ ] 用户创建品种完整流程
- [ ] 品种查重（精确 + 模糊）
- [ ] 用户贡献者标识
- [ ] 审核后台基础

**Sprint 8: 推送 & 打磨**
- [ ] 推送通知（浇水/施肥提醒）
- [ ] Web 平台适配
- [ ] 动效打磨
- [ ] 性能优化（FlashList、图片缓存）
- [ ] 上架 App Store + Google Play

---

## 测试策略

### 测试金字塔

```
Phase 1:    手动测试 + 视觉验收
Phase 2:    核心流程 E2E 测试
Phase 3:    单元测试 (Utils/Hooks) + 集成测试 (Services)
```

### 核心测试用例

**P0 必测用例：**
1. 注册新用户 → 登录 → 浏览图鉴 → 退出
2. 添加植物（手动搜索 → 选择品种 → 填写昵称 → 保存）
3. 添加植物（拍照 → 识别 → 确认 → 加入收藏）
4. 记录养护 → 查看时间线 → 编辑 → 删除
5. 品种收集进度查看
6. 离线添加植物 → 联网后同步成功

**P1 测试用例：**
7. AI 识别 → 确认物种 → 确认品种 → 点亮图鉴 → 加入收藏
8. AI 识别 → 展示 Top5 候选 → 用户选择或"以上都不是" → 植物库搜索
9. AI 诊断 → 展示结果 → 记录为养护记录
10. 植物详情页查看 → AI 养护建议

**边界情况：**
11. 完全无网络状态下使用
12. LLM 超时/报错 → 显示兜底提示
13. 图鉴中不存在的植物 → 自动创建 unverified 条目
14. 创建品种 → 查重命中 → 提示重复
15. 注销账户 → 重新注册 → 数据是否隔离

### 发布检查清单

- [ ] P0 用例全部通过
- [ ] iOS + Android 无崩溃
- [ ] 离线 → 在线同步正常
- [ ] LLM 识别/诊断可返回结果
- [ ] 推送通知可正常接收
- [ ] App 启动时间 < 3s
- [ ] 数据隐私提示已添加

---

## 运营与增长

### 冷启动策略

- **种子用户**：在植物爱好者社群/小红书发帖获取前 100 个用户
- **内容 SEO**：植物养护指南文章 → 引流到 App
- **分享裂变**：用户可分享"我的植物园"、"图鉴收集进度"截图

### 留存策略

- **首日留存**：引导新用户完成第一次拍照识别（魔法时刻）
- **7 日留存**：推送提醒浇水 → 打开 App 记录 → 形成习惯
- **30 日留存**：品种收集进度驱动 → "你还差 2 个品种就能集满彩叶芋啦！"
- **回流策略**：植物"生病"了推送诊断提醒

### 指标看板

**MVP 验收标准（Phase 1）：**

| 指标 | 计算方式 | 目标 |
|------|---------|------|
| 识别准确率 | 用户确认后的正确率 | > 80% |
| 图鉴覆盖率 | 预置物种数 / 品种数 | ≥ 50 物种，≥ 100 品种 |
| 核心路径完成率 | 拍照 → 识别 → 点亮图鉴 | > 70% |
| Day-7 留存 | 第 7 天再次识别新植物 | > 30% |

**完整产品指标（Phase 2+）：**

| 指标 | 计算方式 | 目标 |
|------|---------|------|
| DAU/MAU | 日活/月活 | > 30% |
| Day-1 留存 | 次日打开比例 | > 40% |
| 人均植物数 | 总植物数 / 总用户 | > 3 |
| 人均养护记录 | 总记录 / 总用户 | > 15 |
| 识别使用率 | 使用过识别的用户 / 总用户 | > 50% |
| NPS | 用户评分 (1-10) | > 40 |

---

## 部署与运维

### 部署架构

```
                    ┌──────────────────────┐
                    │    Cloudflare DNS      │
                    └────────┬─────────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
        ┌─────▼──────┐  ┌───▼────┐  ┌─────▼──────┐
        │ Expo App   │  │ Spring │  │ Supabase   │
        │ (CDN)      │  │ Boot   │  │ (托管服务)  │
        │            │  │ Admin  │  │            │
        │ .vercel.app│  │:8080   │  │ .supabase  │
        │ or 自托管  │  │        │  │ .co        │
        └────────────┘  └───┬────┘  └────────────┘
                            │
                     ┌──────▼──────┐
                     │ PostgreSQL  │
                     │ (Supabase)  │
                     └─────────────┘
```

| 服务 | 部署方式 | 域名/地址 | 备注 |
|------|---------|----------|------|
| Expo App | Vercel / EAS Build | `plantica.app` | Web 走 Vercel，原生走 App Store |
| Spring Boot Admin | 自托管 / 云服务器 | `admin.plantica.app` | Docker 容器部署 |
| Supabase | 托管服务 | `project.supabase.co` | 无需自运维 |
| PostgreSQL | Supabase 内置 | 直连 | 自动备份 |

### 环境管理

| 环境 | 用途 | 数据库 | Spring Boot 配置 |
|------|------|--------|-----------------|
| `dev` | 本地开发 | 本地 Docker PostgreSQL / Supabase dev | `application-dev.yml` |
| `staging` | 联调测试 | Supabase staging project | `application-staging.yml` |
| `prod` | 正式发布 | Supabase prod project | `application-prod.yml` |

**Supabase 环境隔离方案：**
- 每个环境一个独立的 Supabase 项目（免费版即可）
- 数据互不干扰，staging 可用 prod 的脱敏备份
- 成本：每个环境 $0（免费额度内）

### CI/CD

**Admin 后台 (GitHub Actions)：** [Phase 2+]

```yaml
name: Deploy Admin Backend

on:
  push:
    branches: [main]
    paths: ['plant-admin/**']

jobs:
  build-and-deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up JDK 17
        uses: actions/setup-java@v4
        with: { java-version: '17', distribution: 'temurin' }
      - name: Build with Maven
        run: mvn clean package -DskipTests
        working-directory: ./plant-admin
      - name: Build Docker image
        run: |
          docker build -t plant-admin:latest ./plant-admin
          docker tag plant-admin:latest registry.example.com/plant-admin:${{ github.sha }}
      - name: Deploy to server
        run: |
          scp plant-admin/target/plant-admin.jar deploy@server:/app/
          ssh deploy@server 'sudo systemctl restart plant-admin'
```

**App (EAS Build)：** [MVP]

```yaml
name: Deploy App

on:
  push:
    branches: [main]
    paths: ['plant-care-app/**']

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Setup Node
        uses: actions/setup-node@v4
        with: { node-version: '20' }
      - name: Install EAS
        run: npm install -g eas-cli
      - name: Build
        run: eas build --platform all --profile production
        working-directory: ./plant-care-app
      - name: Submit
        run: eas submit --platform all
        working-directory: ./plant-care-app
```

### Docker 部署 (Spring Boot)

```dockerfile
# plant-admin/Dockerfile
FROM eclipse-temurin:17-jre-alpine
WORKDIR /app
COPY target/plant-admin.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "app.jar", "--spring.profiles.active=prod"]
```

```yaml
# docker-compose.yml (可选，本地开发用 PostgreSQL)
version: '3.8'
services:
  plant-admin:
    build: ./plant-admin
    ports:
      - "8080:8080"
    environment:
      - SPRING_PROFILES_ACTIVE=dev
      - DB_URL=jdbc:postgresql://db:5432/plantica
      - DB_USERNAME=postgres
      - DB_PASSWORD=${DB_PASSWORD}
    depends_on:
      - db
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: plantica
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data
volumes:
  pgdata:
```

### 监控与告警

| 监控项 | 工具 | 告警阈值 | 通知方式 |
|--------|------|---------|---------|
| App 崩溃率 | Sentry | > 0.1% | 邮件 + Slack |
| LLM API 错误率 | Sentry / Edge Function 日志 | > 5% | 邮件 |
| LLM API 响应时间 | Sentry | > 15s 平均值 | 邮件 |
| Spring Boot 健康检查 | Actuator + UptimeRobot | 端点不可达 | 邮件 + 短信 |
| Supabase 配额 | Supabase Dashboard | 80% 配额 | 邮件 |
| 磁盘/内存/CPU | 云服务器监控 | CPU > 80% | 邮件 |

**健康检查端点：**
```yaml
# Spring Boot Actuator
management:
  endpoints:
    web:
      exposure:
        include: health,info,metrics
  endpoint:
    health:
      show-details: when-authorized
```

### 数据备份

| 数据 | 备份方式 | 频率 | 保留期 |
|------|---------|------|--------|
| PostgreSQL | Supabase 自动备份 | 每日 | 7 天 |
| PostgreSQL | pg_dump 手动导出 | 每周 | 30 天 |
| 用户图片 | Supabase Storage 内置 | 自动冗余 | — |
| Spring Boot 日志 | logrotate | 每日轮转 | 30 天 |

---

## 错误处理规范

### 全局错误码体系

App 和 Admin 后台使用统一的错误码规范，方便排查问题。

**错误码格式：`{层级}{模块}{序号}`**

| 范围 | 归属 | 示例 |
|------|------|------|
| A001 ~ A099 | 通用系统错误 | A001 = 未知错误 |
| A100 ~ A199 | 认证授权 | A101 = Token 过期 |
| A200 ~ A299 | 请求参数 | A201 = 参数校验失败 |
| A300 ~ A399 | 数据层 | A301 = 数据不存在 |
| A400 ~ A499 | LLM 服务 | A401 = LLM 超时 |
| A500 ~ A599 | 文件存储 | A501 = 图片上传失败 |
| B100 ~ B199 | 图鉴模块 | B101 = 品种名重复 |
| B200 ~ B299 | 用户植物 | B201 = 同一物种已添加 |
| B300 ~ B399 | 养护记录 | — |
| C100 ~ C199 | 管理后台 | C101 = 无管理员权限 |

### 统一响应格式

**App (前端调用 Supabase / Edge Function)：**
```typescript
// 成功响应
interface ApiSuccess<T> {
  success: true;
  data: T;
  meta?: {
    page: number;
    pageSize: number;
    total: number;
  };
}

// 错误响应
interface ApiError {
  success: false;
  error: {
    code: string;        // 如 "A301"
    message: string;      // 用户可读
    detail?: string;      // 详细原因（调试用）
    timestamp: string;
    requestId?: string;
  };
}
```

**Admin 后台 (Spring Boot REST API)：**
```java
// 统一响应体
public class ApiResult<T> {
    private boolean success;
    private T data;
    private ErrorInfo error;

    public static <T> ApiResult<T> ok(T data) { ... }
    public static <T> ApiResult<T> fail(String code, String message) { ... }
}

// 全局异常处理
@RestControllerAdvice
public class GlobalExceptionHandler {
    @ExceptionHandler(ValidationException.class)
    public ApiResult<?> handleValidation(ValidationException e) {
        return ApiResult.fail("A201", e.getMessage());
    }

    @ExceptionHandler(ResourceNotFoundException.class)
    public ApiResult<?> handleNotFound(ResourceNotFoundException e) {
        return ApiResult.fail("A301", "数据不存在");
    }

    @ExceptionHandler(Exception.class)
    public ApiResult<?> handleUnknown(Exception e) {
        log.error("Unhandled exception", e);
        return ApiResult.fail("A001", "服务异常，请稍后重试");
    }
}
```

### 前端错误边界

| 层级 | 方案 | 粒度 |
|------|------|------|
| App 根 | `error.tsx` (expo-router 错误页) | 全局兜底 |
| 页面级 | React Error Boundary 包裹每个页面 | 单页崩溃不影响其他 |
| 组件级 | Suspense + fallback | 单个组件加载失败 |
| API 级 | try/catch + toast | 每次请求 |

### 错误上报

```typescript
// 统一错误上报
function reportError(error: Error, context?: Record<string, unknown>) {
  // Phase 1: console.error + 简单日志
  console.error('[PlantApp]', error.message, context);

  // Phase 2: 接入 Sentry
  // Sentry.captureException(error, { extra: context });

  // Phase 3: 后台错误分析
  // await supabase.from('error_logs').insert({ ... });
}
```

---

## 隐私与合规

### 数据收集清单

| 数据类型 | 收集目的 | 是否必要 | 存储位置 |
|---------|---------|---------|---------|
| 邮箱 + 密码 | 用户认证 | 必要 | Supabase Auth |
| 用户名 | 显示标识 | 必要 | Supabase `user_profiles` |
| 头像 | 个人展示 | 可选 | Supabase Storage |
| 植物照片 | 识别/记录/诊断 | 核心功能必要 | Supabase Storage |
| 养护记录 | 核心功能 | 核心功能必要 | Supabase PostgreSQL |
| 植物位置(阳台/客厅) | 养护建议 | 可选 | Supabase PostgreSQL |
| GPS 定位（经纬度） | 获取当地天气用于养护建议 | 可选 | 仅客户端使用，不上传服务器 |
| 识别/诊断图片 | AI 分析 | 功能必要 | 发送到智谱 GLM-4V，不持久化 |

### 用户同意流程

**首次打开 App 时：**

```
┌──────────────────────────────────┐
│  欢迎使用植集                      │
│                                  │
│  使用 AI 识别和诊断功能时，         │
│  植物照片会发送到 AI 服务进行处理。 │
│  我们不会将您的图片用于其他目的。    │
│                                  │
│  [ 查看隐私政策 ]                 │
│                                  │
│  ┌────────────────────────┐      │
│  │   ✓ 同意并继续         │      │
│  └────────────────────────┘      │
│  [ 暂不同意 ] → 仅可浏览图鉴      │
└──────────────────────────────────┘
```

**首次进入需要天气养护建议时：**

```
┌──────────────────────────────────┐
│  允许"植集"获取您的位置？          │
│                                  │
│  用于获取当地天气，提供更精准的     │
│  养护建议（如高温预警、暴雨提醒）。  │
│  位置信息仅保存在本地，不上传服务器。 │
│                                  │
│  [ 允许 ]  [ 暂不允许 ]            │
│                                  │
│  拒绝后只能查看季节通用建议         │
└──────────────────────────────────┘
```

### 数据处理说明

| 场景 | 数据传输 | 说明 |
|------|---------|------|
| 拍照识别 | App → 智谱 GLM-4V | 图片发送给智谱进行识别 |
| 问题诊断 | App → 智谱 GLM-4V | 图片 + 品种信息 + 养护历史 |
| 天气养护建议 | App → 天气 API | GPS 定位（仅客户端，不上传服务器） |
| 种子数据生成 | 开发脚本 → 智谱 GLM-4V | 批量生成，不涉及用户数据 |
| 插图生成 | 开发脚本 → Seedream | 仅用户贡献的品种原图 |

**隐私政策要点**（需要在 App 内展示）：
1. 用户图片所有权归用户，我们仅用于提供服务
2. AI 识别过程中图片会传输给第三方 API（智谱）
3. 我们不会用用户数据训练模型
4. 用户可随时注销账户并删除所有数据
5. 图片默认仅本人可见

### 数据删除策略

| 触发条件 | 删除内容 | 执行方式 |
|---------|---------|---------|
| 用户注销账户 | 所有用户数据 + 存储图片 | 软删除（标记 deleted）→ 30 天后硬删除 |
| 用户删除植物 | 该植物的照片 + 养护记录 | 立即硬删除 |
| 用户删除养护记录 | 该记录的照片 | 立即硬删除 |
| 识别/诊断图片 | 分析完成后 | 不在服务端保留（仅在客户端缓存） |

### 安全合规清单

- [ ] 隐私政策页面（App 内可访问）
- [ ] 首次启动隐私同意弹窗
- [ ] 图片发送到 AI 前明确提示
- [ ] 用户数据导出功能（P2）
- [ ] 账户注销流程（含确认 + 冷静期）
- [ ] 儿童隐私保护（App 不面向 13 岁以下用户）
- [ ] GDPR 合规（如面向欧盟用户）

---

## 种子数据生成方案

### 数据源概述

植集 App 的图鉴数据来自多个来源：

| 来源 | 类型 | 说明 |
|------|------|------|
| **Trefle API** | 植物分类学数据 | 49万+ 物种的基础信息（学名、科属、原产地等） |
| **ASPCA Pet Toxicity** | 宠物毒性数据 | 常见植物对猫狗马的毒性信息 |
| **智谱 GLM-4V** | 数据增强 | 补充中文名称、养护参数、品种信息 |
| **用户贡献** | UGC | 审核后入库的新物种/品种 |

### 外部数据源

#### 1. Trefle API (https://trefle.io)

全球植物分类学 API，提供 49 万+ 植物物种的基础数据。

**认证方式**：免费注册获取 API Token

**主要端点**：
```
GET /api/v1/species?token=XXX&page=N     # 物种列表
GET /api/v1/plants/{slug}?token=XXX     # 物种详情（含养护信息）
```

**可用字段**：
```json
{
  "id": 77116,
  "common_name": "Monstera deliciosa",
  "scientific_name": "Monstera deliciosa",
  "family": "Araceae",
  "genus": "Monstera",
  "image_url": "https://...",
  "distribution": {
    "native": ["Guatemala", "Mexico Gulf"],
    "introduced": ["Assam", "Bangladesh"]
  },
  "main_species": {
    "growth": {
      "light": "Partial shade",
      "minimum_temperature": {"deg_c": 10},
      "maximum_temperature": {"deg_c": 30}
    },
    "specifications": {
      "growth_form": "Vine",
      "growth_rate": "Fast",
      "maximum_height": {"cm": 2000}
    }
  }
}
```

**限制**：
- 免费 tier 有请求频率限制（约 500次/小时）
- 详细养护数据覆盖率不完整（多为 null）
- 不提供中文名称
- **毒性数据 (toxicity) 大多为 null**

**数据文件**：`data/trefle_plants_sample.json`

#### 2. ASPCA Pet Toxicity Database (https://www.aspca.org/pet-care/animal-poison-control/toxic-and-non-toxic-plants)

美国防止虐待动物协会维护的宠物毒性植物数据库。

**包含字段**：
```json
{
  "toxicity": "toxic | mild | safe",
  "toxic_to_dogs": true,
  "toxic_to_cats": true,
  "toxic_to_horses": false,
  "symptoms": "口腔刺激、呕吐、腹泻...",
  "severity": "high | medium | low"
}
```

**数据文件**：`data/houseplants_toxicity.json`

#### 3. 本地数据文件

已抓取并整理的数据文件存放在 `data/` 目录：

```
data/
├── houseplants_merged.json     # 17种室内植物（含原产地+毒性）
├── houseplants_toxicity.json    # 32种植物毒性数据（中英文）
├── trefle_plants_sample.json    # 60种Trefle物种列表
└── fetch_houseplants.py         # 抓取脚本
```

### 生成策略

图鉴种子数据通过以下流程生成：

1. **Trefle API** → 获取物种基础数据（学名、科属、原产地）
2. **ASPCA** → 匹配宠物毒性数据
3. **智谱 GLM-4V** → 补充中文名称、养护参数、品种信息
4. **合并入库** → 去重、验证、入库

### 生成流程

```
scripts/generate-species-data.ts
    │
    ├── Step 1: 定义品类清单和生成参数
    │   └── 品类: 观叶植物 / 多肉 / 开花植物 / 蕨类 / ...
    │
    ├── Step 2: 对每个品类，调用智谱 GLM-4V 生成物种列表
    │   ├── 请求: Prompt + 品类名 + 期望数量
    │   ├── 响应: 结构化 JSON (物种数组，每项含品种)
    │   └── 验证: 检查必填字段、去重、格式校验
    │
    ├── Step 3: 合并所有品类数据
    │   ├── 跨品类去重（同一植物出现在多个品类时合并）
    │   ├── 品种去重（同一物种下品种名去重）
    │   └── 统一编码（生成 UUID、关联 parentId）
    │
    ├── Step 4: 输出为 species.json
    │   └── 格式: PlantSpecies[] (完整的数据模型结构)
    │
    └── Step 5: 批量生成彩绘插图 (Seedream 4.5)
        ├── 对每个物种/品种，调 Seedream 生成水彩风格插图
        ├── 下载 → 压缩 WebP → 存 assets/images/illustrations/
        └── 更新 species.json 中的 illustrationUrl
```

### Prompt 模板

```
你是植物学专家。请列出 {品类} 品类下常见的室内植物。

要求：
1. 每种植物返回结构化 JSON
2. 对热门物种（如绿萝、龟背竹、彩叶芋），列出 2-5 个常见品种
3. 养护数据要准确（温度范围用整数，光照用标准枚举值）
4. 中文名使用中国大陆通用的名称
5. 只返回 JSON，不要 markdown 代码块标记
6. 毒性数据参考 ASPCA 标准：toxic=有毒植物, mild=轻度毒性, safe=安全植物

品类: {品类}
期望数量: {数量}

枚举说明:
- lightRequirement: low_indirect | medium_indirect | bright_indirect | direct_sun
- waterRequirement: low | moderate | high
- difficulty: 1 (简单) | 2 (中等) | 3 (困难)
- toxicity: toxic | mild | safe
- toxicToDogs: true | false | null (未知)
- toxicToCats: true | false | null (未知)
- toxicToHorses: true | false | null (未知)

返回格式:
[
  {
    "scientificName": "Caladium bicolor",
    "commonNames": ["彩叶芋", "Caladium", "Angel Wings"],
    "family": "Araceae",
    "category": "foliage",
    "summary": "彩叶芋是一种热带观叶植物...",
    "description": "原产南美洲亚马逊流域...",
    "origin": "南美洲",
    "nativeRegion": ["Colombia", "Venezuela"],
    "lightRequirement": "bright_indirect",
    "waterRequirement": "moderate",
    "temperatureMin": 18,
    "temperatureMax": 30,
    "humidity": "high",
    "soilType": "疏松透气、富含有机质",
    "difficulty": 2,
    "toxicity": "mild",
    "toxicToDogs": true,
    "toxicToCats": true,
    "toxicToHorses": true,
    "symptoms": "口腔刺激、流涎、呕吐",
    "matureSize": "30-60cm",
    "growthRate": "moderate",
    "bloomingSeason": null,
    "commonCultivars": [
      {
        "cultivarName": "Pink Splash",
        "commonNames": ["粉色飞溅"],
        "distinctiveFeatures": ["粉色斑驳叶片", "白色叶脉", "绿色叶缘"]
      }
    ]
  }
]
```

### 分批生成计划

> **策略调整**：基础数据来自 Trefle + ASPCA，LLM 主要用于中文翻译和数据丰富化

| 批次 | 数据来源 | 品类 | 期望物种数 | LLM 调用次数 |
|------|---------|------|-----------|-------------|
| 1 | Trefle API | 观叶植物 | 35-40 | 1 (中文翻译) |
| 2 | Trefle API | 多肉植物 | 30-35 | 1 |
| 3 | Trefle API | 开花植物 | 25-30 | 1 |
| 4 | Trefle API | 仙人掌 + 蕨类 + 棕榈 | 25-30 | 1 |
| 5 | Trefle API | 香草 + 空气凤梨 | 15-20 | 1 |
| 6 | 品种扩展 | 热门品种 | 80-100 品种 | 3-4 |
| 7 | ASPCA | 宠物毒性匹配 | 全部物种 | 自动匹配 |
| **合计** | | | **~160 物种 + 品种** | **~8 次** |

### 数据验证规则

生成后脚本自动执行验证：

```typescript
function validateSpeciesData(data: PlantSpecies[]): ValidationResult {
  const errors: string[] = [];

  for (const s of data) {
    // 必填字段检查
    if (!s.scientificName) errors.push(`Missing scientificName`);
    if (!s.commonNames?.length) errors.push(`Missing commonNames for ${s.scientificName}`);

    // 温度范围合理性
    if (s.temperatureMin && s.temperatureMax && s.temperatureMin > s.temperatureMax) {
      errors.push(`Invalid temp range for ${s.scientificName}`);
    }

    // 难度范围
    if (s.difficulty && ![1, 2, 3].includes(s.difficulty)) {
      errors.push(`Invalid difficulty for ${s.scientificName}`);
    }

    // 毒性数据一致性
    if (s.toxicity === 'safe' && (s.toxicToDogs || s.toxicToCats || s.toxicToHorses)) {
      errors.push(`Inconsistent toxicity: safe plant marked as toxic for ${s.scientificName}`);
    }
    if (s.toxicity && !['toxic', 'mild', 'safe'].includes(s.toxicity)) {
      errors.push(`Invalid toxicity value for ${s.scientificName}`);
    }
  }

  // 跨物种去重检查
  const names = data.map(s => s.scientificName.toLowerCase());
  const duplicates = names.filter((n, i) => names.indexOf(n) !== i);
  if (duplicates.length) {
    errors.push(`Duplicate species: ${[...new Set(duplicates)].join(', ')}`);
  }

  return { valid: errors.length === 0, errors };
}
```

### 成本

| 项目 | 单价 | 数量 | 小计 |
|------|------|------|------|
| Trefle API | 免费 | ~200 次 | ¥0 |
| ASPCA 数据 | 免费（已整理） | — | ¥0 |
| 智谱 GLM-4V 生成数据 | ~¥0.008/次 | 8 次 | ~¥0.06 |
| Seedream 插图生成 | ~$0.04/张 | 250 张 | ~$10.00 |
| **合计** | | | **~$10.06 (一次性)** |

### 种子数据入库

生成的 JSON/JSONL 数据需要写入 Supabase 数据库。注意 RLS 策略会阻止 anon key 的 INSERT 操作：

**方法一：psql 直连（推荐，绕过 RLS）**
```bash
# 从 Supabase Dashboard 获取 Connection URI
# Project Settings → Database → Connection string → URI
psql "<connection-uri>" -f supabase/seed.sql
```

**方法二：service_role key + REST API**
```typescript
const serviceClient = createClient(supabaseUrl, process.env.SUPABASE_SERVICE_ROLE_KEY);
await serviceClient.from('plant_species').insert(data);
```
> ⚠️ `service_role` key 拥有全部权限，严禁在客户端代码中使用。

**方法三：Supabase Dashboard SQL Editor**
- 适合少量数据或手动修正
- 直接在 Dashboard 的 SQL Editor 中执行 INSERT 语句

**注意事项：**
- RLS 策略 `species_insert_auth` 要求 `auth.role() = 'authenticated'`，anon key 无法写入
- 新版 Supabase 项目可能不解析 `db.<ref>.supabase.co` 主机名，优先使用 Dashboard 提供的 Connection URI
- Pooler（`aws-0-{region}.pooler.supabase.com`）连接可能因为 tenant 未注册而失败，此时也无法通过 pooler 写入
- 推荐流程：生成数据 → 输出为 `supabase/seed.sql` → Dashboard 获取 Connection URI → `psql` 执行

### 后续更新维护

| 场景 | 方式 | 频率 |
|------|------|------|
| 新增物种 | 脚本补充生成 → 人工 review | 按需 |
| 修正数据错误 | 直接在 Supabase / JSON 中编辑 | 按需 |
| 品种扩充 | 对热门物种单独 Prompt 生成品种 | 每季度 |
| 用户贡献入库 | 审核通过后自动写入 | 持续 |

| 品类 | 预计物种数 | 代表植物 | 毒性说明 | 品种扩展 |
|------|-----------|---------|---------|---------|
| 观叶植物 | 40 | 彩叶芋、绿萝、龟背竹、琴叶榕、橡皮树、竹芋、海芋、蔓绿绒 | 多为有毒/微毒 | 彩叶芋 8 品种、龟背竹 3 品种 |
| 多肉植物 | 35 | 熊童子、玉露、生石花、法师、桃蛋、吉娃娃、蓝石莲 | 多为安全 | 拟石莲属含品种 |
| 仙人掌 | 15 | 金琥、仙人指、量天尺、绯牡丹 | 多为安全 | — |
| 开花植物 | 30 | 蝴蝶兰、红掌、君子兰、杜鹃、茉莉、栀子花 | 部分有毒（如杜鹃） | 蝴蝶兰含品种、茉莉含品种 |
| 蕨类植物 | 10 | 波士顿蕨、铁线蕨、鹿角蕨、鸟巢蕨 | **全部安全** | — |
| 棕榈/乔木 | 10 | 散尾葵、幸福树、发财树 | 多为安全 | — |
| 香草/食用 | 15 | 薄荷、罗勒、迷迭香、百里香、薰衣草 | 多为安全 | 薄荷含品种 |
| 空气凤梨 | 5 | 老人须、霸王凤梨 | **全部安全** | — |
| **合计** | **~160** | | | **→ 250+ 总条目** |

> **毒性数据来源**：ASPCA Pet Toxicity Database + Trefle API (distribution 字段)

### 术语表

| 术语 | 英文 | 说明 |
|------|------|------|
| 物种 | Species | 植物学分类的基本单位，如彩叶芋 (Caladium bicolor) |
| 品种 | Cultivar | 人工选育的栽培变种，如粉色飞溅 (Pink Splash) |
| 图鉴 | Encyclopedia | 内置植物百科 |
| 收集 | Collection | 用户点亮图鉴/拥有某植物的行为 |
| 养护记录 | Care Record | 用户记录的每次养护操作 |
| 诊断 | Diagnosis | AI 对植物问题的分析结果 |
| RLS | Row Level Security | Supabase 的行级安全策略 |

### 参考项目

- [dave-the-diver-guide](https://github.com/example/dave-the-diver-guide) — 项目模式参考（expo-router、Context + AsyncStorage、theme 令牌系统）
- PictureThis — 竞品功能参考
- 花伴侣 — 竞品中文植物库参考
