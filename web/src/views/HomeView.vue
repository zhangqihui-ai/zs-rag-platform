<template>
  <div class="home-redirect">
    <a-spin size="large" />
    <p>正在进入 zs-rag-platform...</p>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'

const router = useRouter()
const userStore = useUserStore()

onMounted(() => {
  if (userStore.isLoggedIn) {
    router.replace('/agent')
    return
  }
  router.replace('/login')
})
</script>

<style scoped>
.home-redirect {
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-direction: column;
  gap: 12px;
  color: var(--text-color-secondary, #666);
}
</style>
