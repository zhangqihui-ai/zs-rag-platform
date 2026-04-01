<script setup>
import { ref, reactive, onMounted, onUnmounted, computed, provide } from 'vue'
import { RouterLink, RouterView, useRoute } from 'vue-router'
import { Bot, Waypoints, LibraryBig, BarChart3, CircleCheck, Blocks, SquareCode, ChevronLeft, ChevronRight } from 'lucide-vue-next'

import { useConfigStore } from '@/stores/config'
import { useDatabaseStore } from '@/stores/database'
import { useInfoStore } from '@/stores/info'
import { useTaskerStore } from '@/stores/tasker'
import { useUserStore } from '@/stores/user'
import { storeToRefs } from 'pinia'
import UserInfoComponent from '@/components/UserInfoComponent.vue'
import DebugComponent from '@/components/DebugComponent.vue'
import TaskCenterDrawer from '@/components/TaskCenterDrawer.vue'
import SettingsModal from '@/components/SettingsModal.vue'

const configStore = useConfigStore()
const databaseStore = useDatabaseStore()
const infoStore = useInfoStore()
const taskerStore = useTaskerStore()
const userStore = useUserStore()
const { activeCount: activeCountRef, isDrawerOpen } = storeToRefs(taskerStore)

const layoutSettings = reactive({
  showDebug: false,
  useTopBar: false // 是否使用顶栏
})

// Add state for debug modal
const showDebugModal = ref(false)

// Add state for settings modal
const showSettingsModal = ref(false)

// Sidebar toggle state
const isSidebarCollapsed = ref(false)

const toggleSidebar = () => {
  isSidebarCollapsed.value = !isSidebarCollapsed.value
}

// Provide settings modal methods to child components
const openSettingsModal = () => {
  showSettingsModal.value = true
}

// Handle debug modal close
const handleDebugModalClose = () => {
  showDebugModal.value = false
}

const getRemoteConfig = async () => {
  if (!userStore.isAdmin) return
  try {
    await configStore.refreshConfig()
  } catch (error) {
    console.warn('加载系统配置失败:', error)
  }
}

const getRemoteDatabase = async () => {
  try {
    await databaseStore.loadDatabases()
  } catch (error) {
    console.warn('加载知识库列表失败:', error)
  }
}

const checkWidth = () => {
  if (window.innerWidth < 1024) {
    isSidebarCollapsed.value = true
  } else {
    isSidebarCollapsed.value = false
  }
}

onMounted(async () => {
  // 加载信息配置
  await infoStore.loadInfoConfig()
  // 加载知识库数据（普通用户加载可访问知识库）
  await getRemoteDatabase()
  // 仅管理员加载系统配置和任务中心数据
  if (userStore.isAdmin) {
    await getRemoteConfig()
    taskerStore.loadTasks()
  }

  checkWidth()
  window.addEventListener('resize', checkWidth)
})

onUnmounted(() => {
  window.removeEventListener('resize', checkWidth)
})

// 打印当前页面的路由信息，使用 vue3 的 setup composition API
const route = useRoute()
console.log(route)

const activeTaskCount = computed(() => activeCountRef.value || 0)

// 下面是导航菜单部分，添加智能体项
const isLiteMode = import.meta.env.VITE_LITE_MODE === 'true'

const mainList = computed(() => {
  const items = [
    {
      name: '智能体',
      path: '/agent',
      icon: Bot,
      activeIcon: Bot
    }
  ]

  if (userStore.isAdmin) {
    if (!isLiteMode) {
      items.push(
        {
          name: '图谱',
          path: '/graph',
          icon: Waypoints,
          activeIcon: Waypoints
        },
        {
          name: '知识库',
          path: '/database',
          icon: LibraryBig,
          activeIcon: LibraryBig
        }
      )
    }

    if (userStore.isSuperAdmin) {
      items.push(
        {
          name: '扩展管理',
          path: '/extensions',
          icon: Blocks,
          activeIcon: Blocks
        },
        {
          name: '模型配置',
          path: '/model-providers',
          icon: SquareCode,
          activeIcon: SquareCode
        }
      )
    }

    items.push({
      name: 'Dashboard',
      path: '/dashboard',
      icon: BarChart3,
      activeIcon: BarChart3
    })
  }

  return items
})

// Provide settings modal methods to child components
provide('settingsModal', {
  openSettingsModal
})
</script>

<template>
  <div class="app-layout" :class="{ 'use-top-bar': layoutSettings.useTopBar, 'sidebar-collapsed': isSidebarCollapsed }">
    <div v-if="userStore.isAdmin" class="header" :class="{ 'top-bar': layoutSettings.useTopBar, 'collapsed': isSidebarCollapsed }">
      <div class="logo circle">
        <router-link to="/">
          <img :src="infoStore.organization.avatar" />
          <span class="logo-text" v-if="!isSidebarCollapsed">RAG Platform</span>
        </router-link>
      </div>
      <div class="nav">
        <!-- 使用mainList渲染导航项 -->
        <RouterLink
          v-for="(item, index) in mainList"
          :key="index"
          :to="item.path"
          v-show="!item.hidden"
          class="nav-item"
          active-class="active"
        >
          <a-tooltip placement="right">
            <template #title v-if="isSidebarCollapsed">{{ item.name }}</template>
            <div class="nav-item-content">
              <component
                class="icon"
                :is="route.path.startsWith(item.path) ? item.activeIcon : item.icon"
                size="22"
              />
              <span class="nav-text" v-if="!isSidebarCollapsed">{{ item.name }}</span>
            </div>
          </a-tooltip>
        </RouterLink>
        <div
          v-if="userStore.isAdmin"
          class="nav-item task-center"
          :class="{ active: isDrawerOpen }"
          @click="taskerStore.openDrawer()"
        >
          <a-tooltip placement="right">
            <template #title v-if="isSidebarCollapsed">任务中心</template>
            <div class="nav-item-content">
              <a-badge
                :count="activeTaskCount"
                :overflow-count="99"
                class="task-center-badge"
                size="small"
              >
                <CircleCheck class="icon" size="22" />
              </a-badge>
              <span class="nav-text" v-if="!isSidebarCollapsed">任务中心</span>
            </div>
          </a-tooltip>
        </div>
      </div>
      <div class="fill"></div>
      
      <div class="nav-bottom">
        <div class="nav-item user-info">
          <UserInfoComponent :showRole="!isSidebarCollapsed" />
        </div>
        <div class="toggle-btn" @click="toggleSidebar">
          <ChevronLeft v-if="!isSidebarCollapsed" size="20" />
          <ChevronRight v-else size="20" />
        </div>
      </div>
    </div>
    <router-view v-slot="{ Component, route }" id="app-router-view">
      <keep-alive v-if="route.meta.keepAlive !== false">
        <component :is="Component" />
      </keep-alive>
      <component :is="Component" v-else />
    </router-view>

    <!-- Debug Modal -->
    <a-modal
      v-model:open="showDebugModal"
      title="调试面板"
      width="90%"
      :footer="null"
      @cancel="handleDebugModalClose"
      :maskClosable="true"
      :destroyOnClose="true"
      class="debug-modal"
    >
      <DebugComponent />
    </a-modal>
    <TaskCenterDrawer v-if="userStore.isAdmin" />
    <SettingsModal v-model:visible="showSettingsModal" @close="() => (showSettingsModal = false)" />
  </div>
</template>

<style lang="less" scoped>
// Less 变量定义
@header-collapsed-width: 60px;
@header-expanded-width: 200px;

.app-layout {
  display: flex;
  flex-direction: row;
  width: 100%;
  height: 100vh;
  min-width: var(--min-width);
}

div.header,
#app-router-view {
  height: 100%;
  max-width: 100%;
  user-select: none;
}

#app-router-view {
  flex: 1 1 auto;
  overflow-y: auto;
  overflow-x: hidden;
}

.header {
  display: flex;
  flex-direction: column;
  flex: 0 0 @header-expanded-width;
  justify-content: flex-start;
  align-items: stretch;
  background-color: var(--main-0);
  height: 100%;
  width: @header-expanded-width;
  border-right: 1px solid var(--gray-100);
  transition: width 0.3s cubic-bezier(0.2, 0, 0, 1), flex 0.3s cubic-bezier(0.2, 0, 0, 1);
  overflow: hidden;

  &.collapsed {
    width: @header-collapsed-width;
    flex: 0 0 @header-collapsed-width;
    align-items: center;

    .logo {
      width: 34px;
      margin: 12px 0 20px 0;
      justify-content: center;
      img {
        margin: 0;
      }
    }

    .nav {
      padding: 0;
      align-items: center;
    }

    .nav-item {
      width: 40px;
      padding: 0;
      justify-content: center;
      
      .nav-item-content {
        justify-content: center;
      }
    }

    .nav-bottom {
      padding: 12px 0;
      align-items: center;
      
      .nav-item.user-info {
        padding: 4px 0;
        justify-content: center;
        &:hover {
          background-color: transparent;
        }
      }

      .toggle-btn {
        align-self: center;
      }
    }
  }

  .logo {
    display: flex;
    align-items: center;
    height: 34px;
    margin: 12px 16px 20px 16px;
    transition: all 0.3s cubic-bezier(0.2, 0, 0, 1);
    white-space: nowrap;
    overflow: hidden;

    a {
      display: flex;
      align-items: center;
      text-decoration: none;
      color: var(--gray-900);
      font-size: 18px;
      font-weight: bold;
    }

    img {
      width: 34px;
      height: 34px;
      border-radius: 4px;
      flex-shrink: 0;
    }

    .logo-text {
      margin-left: 12px;
      font-size: 16px;
      font-weight: 700;
      opacity: 1;
      transition: opacity 0.3s;
    }
  }

  .nav {
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    align-items: stretch;
    position: relative;
    gap: 8px;
    padding: 0 12px;
  }

  .fill {
    flex-grow: 1;
  }

  .nav-item {
    display: flex;
    align-items: center;
    width: 100%;
    height: 40px;
    padding: 0 12px;
    border: 1px solid transparent;
    border-radius: 8px;
    background-color: transparent;
    color: var(--gray-700);
    font-size: 14px;
    transition: all 0.2s ease-in-out;
    margin: 0;
    text-decoration: none;
    cursor: pointer;
    outline: none;

    .nav-item-content {
      display: flex;
      align-items: center;
      width: 100%;
    }

    .icon {
      flex-shrink: 0;
    }

    .nav-text {
      margin-left: 12px;
      white-space: nowrap;
      font-weight: 500;
    }

    & > svg:focus, & > svg:focus-visible {
      outline: none;
    }

    &.active {
      background-color: var(--main-10);
      color: var(--main-color);
      font-weight: 600;
    }

    &:hover {
      background-color: var(--gray-50);
      color: var(--main-color);
    }

    &.task-center {
      .task-center-badge {
        display: flex;
        justify-content: center;
        align-items: center;
      }
    }
  }

  .nav-bottom {
    display: flex;
    flex-direction: column;
    align-items: stretch;
    padding: 12px;
    border-top: 1px solid var(--gray-100);
    gap: 8px;

    .nav-item.user-info {
      width: 100%;
      height: auto;
      padding: 4px 12px;
      margin: 0;
      justify-content: flex-start;
      border-radius: 8px;
      &:hover {
        background-color: var(--gray-50);
      }
    }

    .toggle-btn {
      display: flex;
      align-items: center;
      justify-content: center;
      width: 32px;
      height: 32px;
      border-radius: 8px;
      color: var(--gray-500);
      cursor: pointer;
      transition: all 0.2s;
      align-self: flex-end;

      &:hover {
        background-color: var(--gray-100);
        color: var(--gray-900);
      }
    }
  }
}

.app-layout.use-top-bar {
  flex-direction: column;
}

.header.top-bar {
  flex-direction: row;
  flex: 0 0 50px;
  width: 100%;
  height: 50px;
  border-right: none;
  border-bottom: 1px solid var(--main-40);
  background-color: var(--main-20);
  padding: 0 20px;
  gap: 24px;
  align-items: center;

  .logo {
    width: fit-content;
    height: 28px;
    margin: 0 16px 0 0;
    display: flex;
    align-items: center;

    a {
      display: flex;
      align-items: center;
      text-decoration: none;
      color: inherit;
    }

    img {
      width: 28px;
      height: 28px;
      margin-right: 8px;
    }
  }

  .nav {
    flex-direction: row;
    height: auto;
    gap: 20px;
    padding: 0;
  }

  .nav-item {
    flex-direction: row;
    width: auto;
    padding: 4px 16px;
    margin: 0;

    .icon {
      margin-right: 8px;
      font-size: 15px; // 减小图标大小
      border: none;
      outline: none;

      &:focus,
      &:active {
        border: none;
        outline: none;
      }
    }

    .nav-text {
      margin-top: 0;
      margin-left: 0;
      font-size: 15px;
    }
  }

  .nav-bottom {
    flex-direction: row;
    padding: 0;
    border-top: none;
    margin-left: auto;
    gap: 16px;
    align-items: center;

    .toggle-btn {
      display: none; // Hide toggle button in top-bar mode
    }
  }
}
</style>
