<template>
  <div class="model-providers-view">
    <div class="page-header">
      <div class="header-left">
        <h2>模型配置</h2>
        <p>管理系统内置和自定义的大语言模型供应商</p>
      </div>
      <div class="header-right">
        <a-button type="primary" class="add-btn" @click="handleAddModel">
          添加模型
        </a-button>
      </div>
    </div>
    <div class="page-content">
      <ModelProvidersComponent ref="providersComponent" />
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import ModelProvidersComponent from '@/components/ModelProvidersComponent.vue'

const providersComponent = ref(null)

const handleAddModel = () => {
  if (providersComponent.value && providersComponent.value.openAddModelModal) {
    providersComponent.value.openAddModelModal()
  }
}
</script>

<style scoped lang="less">
.model-providers-view {
  display: flex;
  flex-direction: column;
  height: 100%;
  width: 100%;
  padding: 24px 32px;
  box-sizing: border-box;
  overflow-y: auto;
  background-color: var(--bg-color-primary, #ffffff);

  .page-header {
    margin-bottom: 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    
    .header-left {
      h2 {
        margin: 0 0 8px 0;
        font-size: 24px;
        font-weight: 600;
        color: var(--text-color-primary, #1f2329);
      }
      
      p {
        margin: 0;
        color: var(--text-color-secondary, #8f959e);
        font-size: 14px;
      }
    }

    .header-right {
      .add-btn {
        height: 36px;
        border-radius: 6px;
        font-weight: 500;
        padding: 0 20px;
        background-color: var(--color-primary-600);
        &:hover {
          background-color: var(--color-primary-500);
        }
      }
    }
  }

  .page-content {
    flex: 1;
    background-color: var(--bg-color-secondary, #f5f6f7);
    border-radius: 12px;
    padding: 24px;
    min-height: 0;
    
    /* 覆盖 ModelProvidersComponent 内部样式以适应整页显示 */
    :deep(.model-providers-section) {
      height: 100%;
      overflow-y: auto;
      padding-right: 8px;
    }
  }
}
</style>
