<template>
  <div class="model-providers-section">
    <!-- 设置默认模型 -->
    <div class="default-models-section">
      <div class="section-header" style="display: flex; justify-content: space-between; align-items: flex-start;">
        <div>
          <div class="section-title">设置默认模型</div>
          <p class="section-description">请在开始之前完成这些设置</p>
        </div>
        <div>
          <a-button type="primary" @click="openAddModelModal" class="add-model-btn">
            <template #icon><Plus :size="16" /></template>
            模型接入
          </a-button>
        </div>
      </div>

      <div class="default-models-card">
        <a-form :label-col="{ span: 4 }" :wrapper-col="{ span: 20 }" label-align="left" class="default-model-form">
          <a-form-item required>
            <template #label>
              <span class="custom-label">
                <span class="required-asterisk">*</span>LLM
                <a-tooltip title="大语言模型"><CircleHelp :size="14" class="help-icon" /></a-tooltip>
              </span>
            </template>
            <ModelSelectorComponent
              :model_spec="configStore.config?.default_model"
              modelType="LLM"
              @select-model="handleDefaultModelChange('default_model', $event)"
              placeholder="请选择模型"
              size="middle"
              style="width: 100%"
            />
          </a-form-item>
          
          <a-form-item>
             <template #label>
               <span class="custom-label">
                  Embedding
                  <a-tooltip title="文本嵌入模型"><CircleHelp :size="14" class="help-icon" /></a-tooltip>
               </span>
            </template>
            <EmbeddingModelSelector
              :value="configStore.config?.embed_model"
              @change="handleDefaultModelChange('embed_model', $event)"
              placeholder="请选择模型"
              size="middle"
              style="width: 100%"
            />
          </a-form-item>

          <a-form-item>
             <template #label>
               <span class="custom-label">
                  VLM
                  <a-tooltip title="视觉大语言模型"><CircleHelp :size="14" class="help-icon" /></a-tooltip>
               </span>
            </template>
            <ModelSelectorComponent
              :model_spec="configStore.config?.vlm_model"
              modelType="VLM"
              @select-model="handleDefaultModelChange('vlm_model', $event)"
              placeholder="请选择模型"
              size="middle"
              style="width: 100%"
            />
          </a-form-item>

          <a-form-item>
             <template #label>
               <span class="custom-label">
                  ASR
                  <a-tooltip title="自动语音识别模型"><CircleHelp :size="14" class="help-icon" /></a-tooltip>
               </span>
            </template>
            <ModelSelectorComponent
              :model_spec="configStore.config?.asr_model"
              modelType="ASR"
              @select-model="handleDefaultModelChange('asr_model', $event)"
              placeholder="请选择模型"
              size="middle"
              style="width: 100%"
            />
          </a-form-item>

          <a-form-item>
             <template #label>
               <span class="custom-label">
                  Rerank
                  <a-tooltip title="重排序模型"><CircleHelp :size="14" class="help-icon" /></a-tooltip>
               </span>
            </template>
            <a-select
              :value="configStore.config?.reranker"
              @change="handleDefaultModelChange('reranker', $event)"
              placeholder="请选择模型"
              size="middle"
              style="width: 100%"
            >
              <a-select-option v-for="(name, idx) in rerankerChoices" :key="idx" :value="name">
                 {{ name }}
              </a-select-option>
            </a-select>
          </a-form-item>

          <a-form-item>
             <template #label>
               <span class="custom-label">
                  TTS
                  <a-tooltip title="文字转语音模型"><CircleHelp :size="14" class="help-icon" /></a-tooltip>
               </span>
            </template>
            <ModelSelectorComponent
              :model_spec="configStore.config?.tts_model"
              modelType="TTS"
              @select-model="handleDefaultModelChange('tts_model', $event)"
              placeholder="请选择模型"
              size="middle"
              style="width: 100%"
            />
          </a-form-item>
        </a-form>
      </div>
    </div>

    <!-- 添加了的模型 -->
    <div class="providers-management-section">
      <div class="section-header">
        <div class="section-title">添加了的模型</div>
      </div>

      <div class="added-models-list">
        <!-- 供应商卡片 -->
        <div class="model-provider-card" v-for="provider in displayProviders" :key="provider.id">
          <div class="card-header">
            <div class="provider-info">
              <img :src="provider.icon" alt="icon" class="provider-icon" />
              <h3 class="provider-name">{{ provider.name }}</h3>
            </div>
            <div class="provider-actions">
               <a-button type="text" class="action-btn" @click="testProviderConnection(provider)" title="测试连接">
                 <PlugZap :size="14" />
               </a-button>
               <a-button type="text" class="action-btn" @click="openEditApiKey(provider)" title="配置 API Key">
                 <Settings :size="14" /> <span class="action-text">API-Key</span>
               </a-button>
               <a-button type="text" class="action-btn" @click="toggleProviderExpand(provider.id, provider.isCustom)">
                 {{ expandedProviders[provider.id] ? '隐藏模型' : '展示更多模型' }}
                 <ChevronUp v-if="expandedProviders[provider.id]" :size="14" style="margin-left: 4px;" />
                 <ChevronDown v-else :size="14" style="margin-left: 4px;" />
               </a-button>
               <a-popconfirm title="确定要删除这个提供商吗？" @confirm="deleteProvider(provider)">
                 <a-button type="text" class="action-btn delete-btn" title="删除">
                   <Trash2 :size="14" />
                 </a-button>
               </a-popconfirm>
            </div>
          </div>
          <div class="card-body" v-show="expandedProviders[provider.id]">
            <div class="model-tags" v-if="provider.tags && provider.tags.length">
              <a-tag 
                v-for="tag in provider.tags" 
                :key="tag" 
                class="provider-tag"
                :class="{ active: activeTagFilters[provider.id] === tag }"
                @click="setActiveTagFilter(provider.id, tag)"
                style="cursor: pointer;"
              >
                {{ tag }}
              </a-tag>
            </div>
            
            <div v-if="providerModelsLoading[provider.id]" class="loading-models">
               <a-spin size="small" /> <span style="margin-left: 8px; color: var(--gray-500); font-size: 12px;">加载模型中...</span>
            </div>
            <div class="models-list" v-else>
              <div class="model-item" v-for="model in filteredProviderModels(provider.id)" :key="model.id">
                <div class="model-info">
                  <span class="model-id">{{ model.id }}</span>
                  <span v-if="model.name && model.name !== model.id" class="model-desc">{{ model.name }}</span>
                  <a-tag class="model-type" v-if="model.type" :bordered="false" color="processing">{{ model.type }}</a-tag>
                </div>
                <a-switch 
                  :checked="provider.enabledModels.includes(model.id)" 
                  @change="(checked) => toggleModelEnable(provider.id, model.id, checked, provider.isCustom)" 
                  size="small" 
                />
              </div>
            </div>
          </div>
        </div>
        
        <!-- 空状态 -->
        <div v-if="displayProviders.length === 0" class="empty-state">
          <a-empty description="暂未添加任何模型">
            <a-button type="primary" @click="openAddModelModal">去添加模型</a-button>
          </a-empty>
        </div>
      </div>
    </div>

    <!-- 添加模型弹窗 -->
    <a-modal
      v-model:open="addModelModal.visible"
      title="添加模型"
      @ok="saveNewModel"
      @cancel="addModelModal.visible = false"
      :confirmLoading="addModelModal.loading"
      :okText="'保存'"
      :cancelText="'取消'"
      :width="600"
    >
      <div class="modal-form-container">
        <a-form layout="vertical">
          <a-form-item label="服务商">
            <a-select v-model:value="addModelModal.form.providerType" @change="onProviderTypeChange" class="full-width" show-search option-filter-prop="label">
              <a-select-option value="custom" label="自定义 (OpenAI兼容接口)">自定义 (OpenAI兼容接口)</a-select-option>
              <a-select-option v-for="item in availableBuiltinProviders" :key="item.id" :value="item.id" :label="item.name">
                <div style="display: flex; align-items: center; gap: 8px;">
                  <img :src="item.icon" alt="icon" style="width: 16px; height: 16px; object-fit: contain;" />
                  {{ item.name }}
                </div>
              </a-select-option>
            </a-select>
          </a-form-item>

          <template v-if="addModelModal.form.providerType === 'custom'">
            <a-form-item required>
              <template #label>
                模型名称
              </template>
              <a-input v-model:value="addModelModal.form.modelName" placeholder="例如：gpt-4, claude-3-opus" />
            </a-form-item>
            <a-form-item required>
              <template #label>
                Base URL
              </template>
              <a-input v-model:value="addModelModal.form.baseUrl" placeholder="例如：https://api.openai.com/v1" />
            </a-form-item>
          </template>

          <a-form-item>
            <template #label>
              API Key <span class="optional-text">(可选)</span>
            </template>
            <a-input-password v-model:value="addModelModal.form.apiKey" placeholder="输入 API Key" allow-clear />
          </a-form-item>

          <a-form-item label="连接测试">
            <a-button @click="testConnectionInModal" :loading="addModelModal.testing" :disabled="!canTestInModal">测试连接</a-button>
          </a-form-item>
        </a-form>
      </div>
    </a-modal>

    <!-- 配置 API Key 弹窗 -->
    <a-modal
      v-model:open="editApiKeyModal.visible"
      title="配置 API Key"
      @ok="saveApiKey"
      @cancel="editApiKeyModal.visible = false"
      :confirmLoading="editApiKeyModal.loading"
      :okText="'保存'"
      :cancelText="'取消'"
    >
      <a-form layout="vertical">
        <a-form-item label="API Key">
          <a-input-password v-model:value="editApiKeyModal.apiKey" placeholder="输入 API Key" allow-clear />
          <div class="form-help-text" style="margin-top: 8px; font-size: 12px; color: var(--gray-500);">
            为空则默认使用服务端环境变量中的配置
          </div>
        </a-form-item>
      </a-form>
    </a-modal>
  </div>
</template>

<script setup>
import { computed, reactive, ref, onMounted } from 'vue'
import { message } from 'ant-design-vue'
import {
  CircleHelp,
  Settings,
  PlugZap,
  ChevronUp,
  ChevronDown,
  Trash2,
  Plus
} from 'lucide-vue-next'
import { useConfigStore } from '@/stores/config'
import { modelIcons } from '@/utils/modelIcon'
import { agentApi } from '@/apis/agent_api'
import { customProviderApi, chatModelApi } from '@/apis/system_api'
import ModelSelectorComponent from '@/components/ModelSelectorComponent.vue'
import EmbeddingModelSelector from '@/components/EmbeddingModelSelector.vue'

const configStore = useConfigStore()

// 暴露方法给父组件
defineExpose({
  openAddModelModal: () => {
    openAddModelModal()
  }
})

// 默认模型变化处理
const handleDefaultModelChange = async (key, value) => {
  try {
    await configStore.setConfigValue(key, value)
    message.success('默认模型设置成功')
  } catch (err) {
    message.error('默认模型设置失败')
  }
}

// Reranker 选项
const rerankerChoices = computed(() => {
  const models = Object.keys(configStore?.config?.reranker_names || {}) || []
  const providerStatus = configStore?.config?.model_provider_status || {}
  const modelNames = configStore?.config?.model_names || {}
  
  return models.filter(modelName => {
    const provider = modelName.split('/')[0]
    const mId = modelName.substring(provider.length + 1)
    return providerStatus[provider] === true && modelNames[provider]?.models?.includes(mId)
  })
})

const activeTagFilters = reactive({})

const setActiveTagFilter = (providerId, tag) => {
  if (activeTagFilters[providerId] === tag) {
    activeTagFilters[providerId] = null // click again to clear
  } else {
    activeTagFilters[providerId] = tag
  }
}

// 核心数据源
const modelNames = computed(() => configStore.config?.model_names || {})
const modelStatus = computed(() => configStore.config?.model_provider_status || {})
const embedModelNames = computed(() => configStore.config?.embed_model_names || {})
const rerankModelNames = computed(() => configStore.config?.reranker_names || {})

// 自定义供应商
const customProviders = computed(() => {
  return Object.fromEntries(Object.entries(modelNames.value).filter(([, value]) => value.custom === true))
})

// 已配置的内置供应商 keys
const modelKeys = computed(() => {
  return Object.keys(modelStatus.value).filter(
    (key) => modelStatus.value[key] && !customProviders.value[key]
  )
})

// 未配置的内置供应商 keys
const notModelKeys = computed(() => {
  return Object.keys(modelStatus.value).filter((key) => !modelStatus.value[key])
})

// 显示在"添加了的模型"中的列表
const displayProviders = computed(() => {
  const providerMap = new Map()
  
  // Custom providers (Chat)
  Object.entries(customProviders.value).forEach(([id, provider]) => {
    providerMap.set(id, {
      id,
      name: provider.name || id,
      isCustom: true,
      icon: modelIcons.default,
      apiKey: provider.env,
      baseUrl: provider.base_url,
      tags: new Set(['LLM']),
      enabledModels: provider.models || [],
      raw: provider,
      staticModels: []
    })
  })
  
  // Built-in configured providers (Chat)
  modelKeys.value.forEach(id => {
    const info = modelNames.value[id]
    if (!info) return
    providerMap.set(id, {
      id,
      name: info.name,
      isCustom: false,
      icon: modelIcons[id] || modelIcons.default,
      apiKey: info.api_key || '',
      tags: new Set(['LLM']),
      enabledModels: info.models || [],
      raw: info,
      staticModels: []
    })
  })

  // Add Embedding models
  Object.entries(embedModelNames.value).forEach(([key, info]) => {
    const parts = key.split('/')
    let providerId = parts[0]
    
    // Only add if the provider is actually configured/enabled
    if (modelStatus.value[providerId] === true || customProviders.value[providerId]) {
      if (!providerMap.has(providerId)) {
        providerMap.set(providerId, {
          id: providerId,
          name: providerId, // fallback name
          isCustom: false,
          icon: modelIcons[providerId] || modelIcons.default,
          apiKey: info.api_key || '',
          tags: new Set(),
          enabledModels: [],
          raw: { name: providerId },
          staticModels: []
        })
      }
      const provider = providerMap.get(providerId)
      provider.tags.add('Embedding')
      provider.staticModels.push({ id: key.substring(providerId.length + 1), type: 'Embedding', name: info.name, originalId: key })
    }
  })

  // Add Rerank models
  Object.entries(rerankModelNames.value).forEach(([key, info]) => {
    const parts = key.split('/')
    let providerId = parts[0]
    
    // Only add if the provider is actually configured/enabled
    if (modelStatus.value[providerId] === true || customProviders.value[providerId]) {
      if (!providerMap.has(providerId)) {
        providerMap.set(providerId, {
          id: providerId,
          name: providerId,
          isCustom: false,
          icon: modelIcons[providerId] || modelIcons.default,
          apiKey: info.api_key || '',
          tags: new Set(),
          enabledModels: [],
          raw: { name: providerId },
          staticModels: []
        })
      }
      const provider = providerMap.get(providerId)
      provider.tags.add('Rerank')
      provider.staticModels.push({ id: key.substring(providerId.length + 1), type: 'Rerank', name: info.name, originalId: key })
    }
  })
  
  return Array.from(providerMap.values()).map(p => {
    // dynamically add tags from fetched models if available
    const models = providerAllModels[p.id] || []
    models.forEach(m => {
      if (m.type) p.tags.add(m.type)
    })
    
    p.tags = Array.from(p.tags)
    return p
  })
})

// UI 状态
const expandedProviders = reactive({})
const providerAllModels = reactive({})
const providerModelsLoading = reactive({})

// 切换展开收起
const toggleProviderExpand = async (providerId, isCustom) => {
  if (expandedProviders[providerId]) {
    expandedProviders[providerId] = false
    return
  }
  
  expandedProviders[providerId] = true
  
  const p = displayProviders.value.find(p => p.id === providerId)
  let staticModels = p ? p.staticModels : []

  if (isCustom) {
    // 对于自定义，所有的LLM模型都在 models 里
    const llms = (customProviders.value[providerId]?.models || []).map(id => ({ id, type: 'LLM' }))
    const uniqueModelsMap = new Map();
    llms.forEach(m => uniqueModelsMap.set(m.id, m));
    staticModels.forEach(m => uniqueModelsMap.set(m.id, m));
    providerAllModels[providerId] = Array.from(uniqueModelsMap.values());
    return
  }
  
  // 获取内置供应商的全部模型
  if (!providerAllModels[providerId] || providerAllModels[providerId].length === staticModels.length) {
    providerModelsLoading[providerId] = true
    try {
      const res = await agentApi.getProviderModels(providerId)
      let modelsList = []
      if (res.data && Array.isArray(res.data)) modelsList = res.data
      else if (res.models && Array.isArray(res.models)) modelsList = res.models.map(m => typeof m === 'string' ? { id: m } : m)
      else if (res.models && res.models.data && Array.isArray(res.models.data)) modelsList = res.models.data
      
      const parsedModels = modelsList.map(m => {
        let mId = m.id || m;
        let mName = m.name || mId;
        let mType = 'LLM';

        if (m.type) {
          if (m.type === 'text-to-speech') mType = 'TTS';
          else if (m.type === 'speech-to-text') mType = 'ASR';
          else if (m.type === 'vlm' || m.type === 'image' || m.type === 'multimodal') mType = 'VLM';
          else if (m.type === 'embedding' || m.type === 'embeddings') mType = 'Embedding';
          else if (m.type === 'rerank') mType = 'Rerank';
        } 
        
        if (mType === 'LLM') {
          // Infer from name or ID
          const idLower = mId.toLowerCase();
          
          if (idLower.includes('tts') || idLower.includes('text-to-speech') || idLower.includes('speech') || idLower.includes('sambert') || idLower.includes('cosyvoice')) mType = 'TTS';
          else if (idLower.includes('asr') || idLower.includes('speech-to-text') || idLower.includes('recogni') || idLower.includes('sensevoice') || idLower.includes('paraformer') || idLower.includes('whisper')) mType = 'ASR';
          else if (idLower.includes('vlm') || idLower.includes('vision') || idLower.includes('vl-') || idLower.includes('-vl') || idLower.includes('qwen-vl') || idLower.includes('qwen-omni') || idLower.includes('qwen-audio') || idLower.includes('gpt-4o') || idLower.includes('gpt-4-turbo') || idLower.includes('claude-3-5') || idLower.includes('claude-3-opus') || idLower.includes('claude-3-sonnet') || idLower.includes('claude-3-haiku') || idLower.includes('gemini-1.5') || idLower.includes('gemini-2.0') || idLower.includes('step-1v') || idLower.includes('moonshot-v1-8k-vision')) mType = 'VLM';
          else if (idLower.includes('embed') || idLower.includes('bge-') || idLower.includes('text-embedding')) mType = 'Embedding';
          else if (idLower.includes('rerank')) mType = 'Rerank';
          else if (idLower.includes('image') || idLower.includes('dall-e') || idLower.includes('stable-diffusion') || idLower.includes('wanx') || idLower.includes('midjourney')) mType = 'Image';
        }

        return { id: mId, name: mName, type: mType, original: m };
      });

      const uniqueModelsMap = new Map();
      parsedModels.forEach(m => uniqueModelsMap.set(m.id, m));
      staticModels.forEach(m => uniqueModelsMap.set(m.id, m));
      providerAllModels[providerId] = Array.from(uniqueModelsMap.values());
    } catch (err) {
      console.error('Fetch models error', err)
      // 回退使用已启用的模型
      const llms = (modelNames.value[providerId]?.models || []).map(id => ({ id, type: 'LLM' }))
      const uniqueModelsMap = new Map();
      llms.forEach(m => uniqueModelsMap.set(m.id, m));
      staticModels.forEach(m => uniqueModelsMap.set(m.id, m));
      providerAllModels[providerId] = Array.from(uniqueModelsMap.values());
    } finally {
      providerModelsLoading[providerId] = false
    }
  }
}

// Filter models by tag
const filteredProviderModels = (providerId) => {
  const models = providerAllModels[providerId] || []
  const activeTag = activeTagFilters[providerId]
  if (!activeTag) return models
  return models.filter(m => m.type === activeTag)
}

// 可用的内置供应商（下拉框用）
const availableBuiltinProviders = computed(() => {
  return notModelKeys.value.map(id => {
    const info = modelNames.value[id] || {}
    return {
      id,
      name: info.name || id,
      icon: modelIcons[id] || modelIcons.default
    }
  })
})

// 添加模型弹窗
const addModelModal = reactive({
  visible: false,
  loading: false,
  testing: false,
  form: {
    providerType: 'custom',
    modelName: '',
    baseUrl: '',
    apiKey: ''
  }
})

const openAddModelModal = () => {
  addModelModal.form = {
    providerType: 'custom',
    modelName: '',
    baseUrl: '',
    apiKey: ''
  }
  addModelModal.visible = true
}

const onProviderTypeChange = () => {
  // 如果切换类型，清理表单
  addModelModal.form.apiKey = ''
  if (addModelModal.form.providerType !== 'custom') {
    addModelModal.form.modelName = ''
    addModelModal.form.baseUrl = ''
  }
}

const canTestInModal = computed(() => {
  if (addModelModal.form.providerType === 'custom') {
    return addModelModal.form.modelName && addModelModal.form.baseUrl
  }
  return true // builtin allows testing just with api key
})

const testConnectionInModal = async () => {
  addModelModal.testing = true
  try {
    if (addModelModal.form.providerType === 'custom') {
      const models = addModelModal.form.modelName.split(',').map(m => m.trim()).filter(Boolean)
      const res = await customProviderApi.testCustomProvider(
        'custom-test', 
        models[0], 
        addModelModal.form.apiKey, 
        addModelModal.form.baseUrl
      )
      if (res.status?.status === 'available') {
        message.success('连接测试成功')
        return true
      } else {
        message.error(`连接测试失败: ${res.status?.message || res.message || '未知错误'}`)
        return false
      }
    } else {
      const res = await customProviderApi.testBuiltinProvider(
        addModelModal.form.providerType,
        addModelModal.form.apiKey
      )
      if (res.status?.status === 'available' || res.message === '测试完成') {
        message.success('连接测试成功')
        return true
      } else {
        message.error(`连接测试失败: ${res.message || '未知错误'}`)
        return false
      }
    }
  } catch (err) {
    message.error(`测试失败: ${err.response?.data?.detail || err.response?.data?.message || err.message}`)
    return false
  } finally {
    addModelModal.testing = false
  }
}

// 保存新模型
const saveNewModel = async () => {
  if (addModelModal.form.providerType === 'custom') {
    if (!addModelModal.form.modelName || !addModelModal.form.baseUrl) {
      message.error('请填写必填项')
      return
    }
    const models = addModelModal.form.modelName.split(',').map(m => m.trim()).filter(Boolean)
    if (!models.length) {
      message.error('请输入有效的模型名称')
      return
    }
    
    // 强制测试校验
    const isSuccess = await testConnectionInModal()
    if (!isSuccess) return
    
    addModelModal.loading = true
    try {
      const providerId = `custom-${Date.now()}`
      const providerData = {
        name: models[0], // 用第一个模型名做供应商名称
        base_url: addModelModal.form.baseUrl,
        default: models[0],
        env: addModelModal.form.apiKey || 'none',
        models: models,
        url: '',
        custom: true
      }
      await customProviderApi.addCustomProvider(providerId, providerData)
      message.success('添加成功')
      addModelModal.visible = false
      await configStore.refreshConfig()
    } catch (err) {
      message.error('添加失败: ' + (err.response?.data?.detail || err.message))
    } finally {
      addModelModal.loading = false
    }
  } else {
    // 强制测试校验
    const isSuccess = await testConnectionInModal()
    if (!isSuccess) return

    // 添加内置系统供应商
    addModelModal.loading = true
    try {
      const providerId = addModelModal.form.providerType
      const res = await agentApi.getProviderModels(providerId).catch(() => ({ data: [] }))
      
      let modelsList = []
      if (res.data && Array.isArray(res.data)) modelsList = res.data
      else if (res.models && Array.isArray(res.models)) modelsList = res.models.map(m => typeof m === 'string' ? { id: m } : m)
      else if (res.models && res.models.data && Array.isArray(res.models.data)) modelsList = res.models.data
      
      let modelIds = modelsList.map(m => m.id || m)
      
      if (!modelIds.length) {
        modelIds = [...(modelNames.value[providerId]?.models || [])]
      }
      
      if (!modelIds.length) {
        message.error('无法获取该服务商的模型列表，请检查网络或确认配置')
        addModelModal.loading = false
        return
      }
      
      await chatModelApi.updateProviderSettings(providerId, {
        models: modelIds, // 启用所有支持的模型
        default_model: modelIds[0] || '',
        api_key: addModelModal.form.apiKey || ''
      })
      message.success('添加成功')
      addModelModal.visible = false
      await configStore.refreshConfig()
    } catch (err) {
      message.error('添加失败: ' + (err.response?.data?.detail || err.message))
    } finally {
      addModelModal.loading = false
    }
  }
}

// API Key 配置弹窗
const editApiKeyModal = reactive({
  visible: false,
  loading: false,
  providerId: '',
  isCustom: false,
  apiKey: '',
  raw: null
})

const openEditApiKey = (provider) => {
  editApiKeyModal.providerId = provider.id
  editApiKeyModal.isCustom = provider.isCustom
  editApiKeyModal.apiKey = provider.apiKey || ''
  editApiKeyModal.raw = provider.raw
  editApiKeyModal.visible = true
}

const saveApiKey = async () => {
  editApiKeyModal.loading = true
  try {
    let isSuccess = false
    if (editApiKeyModal.isCustom) {
      const models = editApiKeyModal.raw.models || [editApiKeyModal.raw.default]
      const res = await customProviderApi.testCustomProvider(
        editApiKeyModal.providerId,
        models[0],
        editApiKeyModal.apiKey,
        editApiKeyModal.raw.base_url
      )
      isSuccess = res.status?.status === 'available'
      if (!isSuccess) message.error(`连接测试失败: ${res.status?.message || res.message || '未知错误'}`)
    } else {
      const models = editApiKeyModal.raw.models || [editApiKeyModal.raw.default]
      const res = await customProviderApi.testBuiltinProvider(
        editApiKeyModal.providerId,
        editApiKeyModal.apiKey,
        models[0]
      )
      isSuccess = res.status?.status === 'available' || res.message === '测试完成'
      if (!isSuccess) message.error(`连接测试失败: ${res.message || '未知错误'}`)
    }

    if (!isSuccess) {
      editApiKeyModal.loading = false
      return
    }

    if (editApiKeyModal.isCustom) {
      await customProviderApi.updateCustomProvider(editApiKeyModal.providerId, {
        ...editApiKeyModal.raw,
        env: editApiKeyModal.apiKey || 'none'
      })
    } else {
      await chatModelApi.updateProviderSettings(editApiKeyModal.providerId, {
        models: editApiKeyModal.raw.models || [],
        default_model: editApiKeyModal.raw.default || '',
        api_key: editApiKeyModal.apiKey
      })
    }
    message.success('API Key 已更新')
    editApiKeyModal.visible = false
    await configStore.refreshConfig()
  } catch (err) {
    message.error(`更新或测试失败: ${err.response?.data?.detail || err.response?.data?.message || err.message}`)
  } finally {
    editApiKeyModal.loading = false
  }
}

// 切换模型启用状态
const toggleModelEnable = async (providerId, modelId, checked, isCustom) => {
  const providerInfo = displayProviders.value.find(p => p.id === providerId)
  if (!providerInfo) return
  
  let newModels = [...providerInfo.enabledModels]
  if (checked) {
    if (!newModels.includes(modelId)) newModels.push(modelId)
  } else {
    newModels = newModels.filter(m => m !== modelId)
  }
  
  try {
    if (isCustom) {
      await customProviderApi.updateCustomProvider(providerId, {
        ...providerInfo.raw,
        models: newModels,
        default: newModels.includes(providerInfo.raw.default) ? providerInfo.raw.default : (newModels[0] || '')
      })
    } else {
      await chatModelApi.updateProviderSettings(providerId, {
        models: newModels,
        default_model: newModels.includes(providerInfo.raw.default) ? providerInfo.raw.default : (newModels[0] || ''),
        api_key: providerInfo.raw.api_key || ''
      })
    }
    await configStore.refreshConfig()
    // 强制更新 enabledModels，这样 UI 响应更快
    providerInfo.enabledModels = newModels
  } catch (err) {
    message.error('更新状态失败')
  }
}

// 测试提供商连接
const testProviderConnection = async (provider) => {
  message.loading({ content: '正在测试连接...', key: 'test-conn' })
  try {
    if (provider.isCustom) {
      const result = await customProviderApi.testCustomProvider(provider.id, provider.enabledModels[0] || provider.raw.default)
      if (result.status?.status === 'available') {
        message.success({ content: '连接测试成功', key: 'test-conn', duration: 2 })
      } else {
        message.error({ content: `连接测试失败: ${result.status?.message || '未知错误'}`, key: 'test-conn', duration: 3 })
      }
    } else {
      // 如果内置不支持单点测试，可以做个通用请求
      await agentApi.getProviderModels(provider.id)
      message.success({ content: '连接测试成功', key: 'test-conn', duration: 2 })
    }
  } catch (err) {
    message.error({ content: `测试失败: ${err.message || err.response?.data?.detail || '未知错误'}`, key: 'test-conn', duration: 3 })
  }
}

// 删除供应商
const deleteProvider = async (provider) => {
  try {
    if (provider.isCustom) {
      await customProviderApi.deleteCustomProvider(provider.id)
    } else {
      await chatModelApi.updateProviderSettings(provider.id, {
        models: [],
        default_model: '',
        api_key: ''
      })
    }
    message.success('删除成功')
    expandedProviders[provider.id] = false
    await configStore.refreshConfig()
  } catch (err) {
    message.error('删除失败')
  }
}
</script>

<style lang="less" scoped>
.default-models-section {
  margin-bottom: 32px;

  .section-header {
    margin-bottom: 24px;
  }

  .add-model-btn {
    display: flex;
    align-items: center;
    gap: 6px;
    border-radius: 6px;
    height: 36px;
    padding: 0 16px;
    font-weight: 500;
  }

  .section-title {
    font-size: 20px;
    font-weight: 600;
    color: var(--gray-900);
    margin-bottom: 8px;
  }

  .section-description {
    color: var(--gray-500);
    font-size: 14px;
    margin: 0;
  }

  .default-models-card {
    background: var(--gray-0);
    border: 1px solid var(--gray-150);
    border-radius: 8px;
    padding: 32px 48px;
  }

  .default-model-form {
    max-width: 800px;
    margin: 0 auto;

    :deep(.ant-form-item) {
      margin-bottom: 24px;
      &:last-child {
        margin-bottom: 0;
      }
    }

    :deep(.ant-form-item-label) {
      label {
        color: var(--gray-700);
        font-weight: 500;
        font-size: 14px;
      }
    }

    .custom-label {
      display: flex;
      align-items: center;
      gap: 4px;
      
      .required-asterisk {
        color: var(--color-error-500);
      }
      
      .help-icon {
        color: var(--gray-400);
        cursor: help;
        transition: color 0.2s;
        
        &:hover {
          color: var(--gray-600);
        }
      }
    }
  }
}

.providers-management-section {
  .section-header {
    margin-bottom: 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;

    .section-title {
      font-size: 20px;
      font-weight: 600;
      color: var(--gray-900);
      margin: 0;
    }
  }

  .added-models-list {
    .model-provider-card {
      background: var(--gray-0);
      border: 1px solid var(--gray-150);
      border-radius: 8px;
      margin-bottom: 16px;
      overflow: hidden;

      .card-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 16px 20px;
        background: var(--gray-0);
        cursor: pointer;
        transition: background-color 0.2s;
        
        &:hover {
          background-color: var(--gray-25);
        }

        .provider-info {
          display: flex;
          align-items: center;
          gap: 12px;

          .provider-icon {
            width: 32px;
            height: 32px;
            border-radius: 6px;
            object-fit: contain;
            background: #fff;
            padding: 2px;
            border: 1px solid var(--gray-100);
          }

          .provider-name {
            margin: 0;
            font-size: 18px;
            font-weight: 600;
            color: var(--gray-900);
          }
        }

        .provider-actions {
          display: flex;
          align-items: center;
          gap: 8px;

          .action-btn {
            display: flex;
            align-items: center;
            justify-content: center;
            color: var(--gray-700);
            background: var(--gray-50);
            border: 1px solid var(--gray-200);
            border-radius: 6px;
            height: 32px;
            padding: 0 10px;
            font-size: 13px;
            transition: all 0.2s;

            .action-text {
              margin-left: 6px;
            }

            &:hover {
              background: var(--gray-100);
              color: var(--gray-900);
              border-color: var(--gray-300);
            }

            &.delete-btn {
              padding: 0 8px;
              &:hover {
                color: var(--color-error-600);
                background: var(--color-error-50);
                border-color: var(--color-error-200);
              }
            }
          }
        }
      }

      .card-body {
        padding: 0 20px 20px;
        border-top: 1px solid var(--gray-150);

        .model-tags {
          margin: 16px 0;
          display: flex;
          gap: 8px;
          flex-wrap: wrap;
          
          .provider-tag {
            background: var(--gray-100);
            border: 1px solid transparent;
            color: var(--gray-600);
            border-radius: 4px;
            padding: 4px 12px;
            font-size: 13px;
            transition: all 0.2s;
            
            &:hover {
              background: var(--gray-200);
            }
            
            &.active {
              background: var(--color-primary-50);
              color: var(--color-primary-600);
              border-color: var(--color-primary-300);
            }
          }
        }

        .loading-models {
          margin: 16px 0;
          text-align: center;
        }

        .models-list {
          display: flex;
          flex-direction: column;
          gap: 8px;

          .model-item {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 12px 16px;
            background: var(--gray-50);
            border-radius: 6px;

            .model-info {
              display: flex;
              align-items: center;
              gap: 12px;

              .model-id {
                font-size: 14px;
                font-weight: 500;
                color: var(--gray-800);
              }

              .model-desc {
                font-size: 13px;
                color: var(--gray-500);
                margin-left: 8px;
              }

              .model-type {
                font-size: 12px;
                height: 20px;
                line-height: 20px;
                padding: 0 8px;
                border-radius: 10px;
                margin-left: 8px;
              }
            }
          }
        }
      }
    }

    .empty-state {
      padding: 40px;
      text-align: center;
      background: var(--gray-0);
      border-radius: 8px;
      border: 1px dashed var(--gray-300);
    }
  }
}

.modal-form-container {
  padding-top: 12px;

  .optional-text {
    color: var(--gray-500);
    font-weight: normal;
  }

  .full-width {
    width: 100%;
  }
}
</style>
