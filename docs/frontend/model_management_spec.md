# 模型管理模块开发规范与变更记录

本文档旨在说明系统中模型管理模块（Model Management）的前端架构、业务逻辑以及相关的变更规范。便于后续开发人员或工具在扩展该模块时，快速了解已有逻辑和约定。

## 1. 模块概述
模型管理模块位于 `web/src/components/` 目录下（主要组件为 `ModelProvidersComponent.vue`）。它的核心功能是管理各类模型（如 LLM、VLM、Embedding、Rerank、ASR、TTS 等）的接入配置、开关控制以及系统的默认模型设置。

## 2. 核心状态与数据流 (Pinia Store)

模型的数据状态主要由 `useConfigStore` 负责存储和管理。

- `configStore.config.model_provider_status` (Object): 记录系统中所有模型提供商是否开启配置（`true` 或 `false`）。
- `configStore.config.model_names` (Object): 记录提供商的详细信息，包含 API Key 以及该提供商下 **已开启的模型列表**（`models` 字段）。
- `configStore.config.embed_model_names` 与 `configStore.config.reranker_names`: 记录系统内预置好的静态模型字典，它们的 Key 包含了服务商前缀（如 `zhipu/embedding-2`）。

## 3. 核心开发规范

### 3.1 模型的展示与按类别过滤
下拉选框必须具备根据模型分类（大类）进行自动筛选的功能，保证用户在设定特定场景模型时（如 TTS 转语音）不会选到错误类别的模型。

- **使用 `modelType` 属性过滤**: `ModelSelectorComponent.vue` 通过接收 `modelType` 来筛选符合类别的模型。
- **自动推断模型类型 (`inferModelType`)**: 当前系统使用基于模型 ID 的字符串关键词匹配来进行推断：
  - **TTS (文字转语音)**: ID 包含 `tts`, `speech`, `sambert`, `cosyvoice`
  - **ASR (语音识别)**: ID 包含 `asr`, `recogni`, `sensevoice`, `paraformer`, `whisper`
  - **VLM (视觉大语言)**: ID 包含 `vlm`, `vision`, `vl-`, `-vl`, `qwen-vl`, `gpt-4o`, `claude-3-5` 等
  - **Embedding**: ID 包含 `embed`, `bge-`
  - **Rerank**: ID 包含 `rerank`
- **向下兼容性**: `"LLM"` 类型的下拉框需自动包含 `"VLM"` 模型。因为多数视觉大模型本身就是能力极强的纯语言模型。

### 3.2 下拉选项的约束条件（启用状态校验）
系统顶部“设置默认模型”相关的下拉选框，**只允许展示处于“已启用”状态的模型**，不可向用户展示被关闭的模型。

- **校验逻辑**: 模型如果要被显示在默认模型下拉列表中，必须同时满足：
  1. 服务商为开启状态：`model_provider_status[provider] === true`
  2. 该模型处于被勾选列表：`model_names[provider]?.models?.includes(mId)`
- **静态模型前缀处理**: 对 `Embedding`、`Rerank` 这类依赖于 `configStore` 中带有提供商前缀（如 `provider/model_id`）的数据字典渲染时，在比较以及保存到列表前，必须**截取掉前缀** (`substring(provider.length + 1)`)，以保障前后端以及动态列表 ID 的统一。

### 3.3 无限制的模型开关控制
之前系统中对于非对话类模型存在硬编码禁用（如 `isChat = false`）导致开关被锁定。后续开发须遵循以下规范：
- **一致性体验**: 所有分类的模型（无论是动态获取的 API 模型，还是内置的 Embedding、Rerank 静态模型），全部对用户开放开关能力（移除 `isChat` 相关的控制逻辑）。
- **统一使用 `<a-switch>` 触发**: 通过调用 `toggleModelEnable` 统一管理勾选或取消勾选后的状态存储。

### 3.4 模型去重逻辑合并
考虑到未来接口可能同时返回某个模型，而静态配置项中也有该模型时：
- 合并动态解析的 API 模型与静态预定义模型时，**必须使用 `Map` 数据结构以模型的真实 `id` 为唯一键**来进行合并（如 `uniqueModelsMap.set(m.id, m)`）。不要使用单纯的数组 `concat` 以防在页面中出现重复模型项。

## 4. 涉及的关键组件
- `web/src/components/ModelProvidersComponent.vue`: 全局模型管理面板，支持供应商展示、模型测试、连接配置以及所有模型的勾选开关功能。
- `web/src/components/ModelSelectorComponent.vue`: 动态大类模型的下拉框选择器，负责模型状态过滤及类别推断。
- `web/src/components/EmbeddingModelSelector.vue`: 专门负责 Embedding 类型的选择器，在内部同步对服务商前缀和开启状态做了统一处理。

## 5. 变更历史参考 (Changelog)
- **最新修改**:
  1. 新增 `inferModelType`，并在顶部选项表单增加基于 `modelType` 的类别过滤能力。
  2. 修复 TTS、ASR 及静态 Embedding / Rerank 等模型不可配置（开关被置灰 disabled）的 Bug。解除了对所谓“对话模型”的判断限制。
  3. 重写了下拉列表中选项的计算属性（如 `rerankerChoices` 和 `embedModelChoices`），确保未启用的模型不会再泄露到默认模型配置选择列表中。
  4. 采用 `Map` 替代简单的 Array push 以修复动态加载与静态获取导致展示模型重复的列表 Bug。