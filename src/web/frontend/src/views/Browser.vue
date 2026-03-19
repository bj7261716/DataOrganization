<script setup>
import { ref } from 'vue'
import { MagnifyingGlassIcon, Squares2X2Icon, ListBulletIcon } from '@heroicons/vue/24/outline'

const viewMode = ref('grid')
const searchQuery = ref('')
</script>

<template>
  <div class="browser-page">
    <div class="page-header-compact">
      <h1>檔案瀏覽</h1>
      <p>類似 Windows 檔案總管的檔案瀏覽器</p>
    </div>

    <div class="browser-content">
      <div class="browser-toolbar">
        <div class="search-box">
          <MagnifyingGlassIcon class="search-icon-small" />
          <input v-model="searchQuery" type="text" class="search-input" placeholder="搜尋檔案..." />
        </div>
        <div class="view-controls">
          <button @click="viewMode = 'grid'" :class="['view-btn', { active: viewMode === 'grid' }]">
            <Squares2X2Icon class="icon-btn" />
          </button>
          <button @click="viewMode = 'list'" :class="['view-btn', { active: viewMode === 'list' }]">
            <ListBulletIcon class="icon-btn" />
          </button>
        </div>
      </div>

      <div class="browser-main">
        <div class="empty-state">
          <p>檔案瀏覽器功能開發中...</p>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.browser-page {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 1.5rem;
  overflow: hidden;
}

.browser-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  background-color: #252837;
  border-radius: 0.625rem;
  border: 1px solid #374151;
  padding: 1.25rem;
  min-height: 0;
}

.browser-toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1rem;
  flex-shrink: 0;
}

.search-box {
  position: relative;
  width: 300px;
}

.search-icon-small {
  position: absolute;
  left: 0.75rem;
  top: 50%;
  transform: translateY(-50%);
  width: 1.125rem;
  height: 1.125rem;
  color: #6b7280;
}

.search-input {
  width: 100%;
  padding: 0.5rem 0.875rem 0.5rem 2.5rem;
  background-color: #1a1d2e;
  border: 1px solid #374151;
  border-radius: 0.5rem;
  color: white;
  font-size: 0.875rem;
}

.view-controls {
  display: flex;
  gap: 0.5rem;
}

.view-btn {
  padding: 0.5rem;
  background-color: transparent;
  border: 1px solid #374151;
  border-radius: 0.375rem;
  cursor: pointer;
  transition: all 0.2s;
  color: #9ca3af;
}

.view-btn:hover {
  background-color: #1f2937;
}

.view-btn.active {
  background-color: #1f2937;
  border-color: #6366f1;
  color: #6366f1;
}

.icon-btn {
  width: 1.125rem;
  height: 1.125rem;
}

.browser-main {
  flex: 1;
  border: 1px solid #374151;
  border-radius: 0.5rem;
  overflow-y: auto;
}

.empty-state {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #6b7280;
}
</style>
