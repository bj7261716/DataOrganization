<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import {
  HomeIcon,
  MagnifyingGlassIcon,
  ArrowPathIcon,
  FolderIcon,
  TagIcon,
  DocumentTextIcon,
  CpuChipIcon,
  Cog6ToothIcon,
  ChartBarIcon
} from '@heroicons/vue/24/outline'

const router = useRouter()
const route = useRoute()

const menuItems = [
  { name: 'Dashboard', path: '/', icon: HomeIcon, label: '儀表板' },
  { name: 'Scanner', path: '/scanner', icon: MagnifyingGlassIcon, label: '掃描分析' },
  { name: 'Organizer', path: '/organizer', icon: ArrowPathIcon, label: '一鍵整理' },
  { name: 'Browser', path: '/browser', icon: FolderIcon, label: '檔案瀏覽' },
  { name: 'Categories', path: '/categories', icon: TagIcon, label: '分類管理' },
  { name: 'Rules', path: '/rules', icon: DocumentTextIcon, label: '規則編輯' },
  { name: 'AISettings', path: '/ai-settings', icon: CpuChipIcon, label: 'AI設定' },
  { name: 'Reports', path: '/reports', icon: ChartBarIcon, label: '統計報表' },
  { name: 'Settings', path: '/settings', icon: Cog6ToothIcon, label: '系統設定' }
]

const isActive = (path) => {
  return route.path === path
}

const navigateTo = (path) => {
  router.push(path)
}
</script>

<template>
  <div class="app-container">
    <aside class="sidebar">
      <div class="sidebar-logo">
        <div class="logo-icon">
          <FolderIcon class="icon-md" />
        </div>
        <div class="logo-text">
          <div class="logo-title">資料整理系統</div>
          <div class="logo-subtitle">Data Organizer</div>
        </div>
      </div>

      <nav class="sidebar-nav">
        <div
          v-for="item in menuItems"
          :key="item.name"
          @click="navigateTo(item.path)"
          :class="['sidebar-nav-item', { active: isActive(item.path) }]"
        >
          <component :is="item.icon" class="icon-sm" />
          <span class="nav-label">{{ item.label }}</span>
        </div>
      </nav>

      <div class="sidebar-footer">
        <div class="footer-text">版本 v1.0.0</div>
        <div class="footer-text">2025 © 資料整理系統</div>
      </div>
    </aside>

    <main class="main-content">
      <router-view />
    </main>
  </div>
</template>

<style scoped>
.icon-sm {
  width: 1.25rem;
  height: 1.25rem;
  flex-shrink: 0;
}

.icon-md {
  width: 1.5rem;
  height: 1.5rem;
}

.logo-title {
  color: white;
  font-weight: bold;
  font-size: 1rem;
}

.logo-subtitle {
  font-size: 0.75rem;
  color: #6b7280;
}

.footer-text {
  font-size: 0.75rem;
  color: #6b7280;
  margin-top: 0.25rem;
}

.footer-text:first-child {
  margin-top: 0;
}
</style>
