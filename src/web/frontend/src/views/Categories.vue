<script setup>
import { ref } from 'vue'
import { TagIcon, PlusIcon } from '@heroicons/vue/24/outline'

const categories = ref([
  { id: 1, name: '工作文件', color: '#6366f1', count: 245 },
  { id: 2, name: '個人照片', color: '#22d3ee', count: 1523 },
  { id: 3, name: '專案資料', color: '#10b981', count: 89 }
])
</script>

<template>
  <div class="categories-page">
    <div class="page-header-compact">
      <h1>分類管理</h1>
      <p>管理檔案分類和標籤</p>
    </div>

    <div class="categories-content">
      <div class="categories-header">
        <h3>所有分類</h3>
        <button class="btn-primary btn-sm">
          <PlusIcon class="icon-sm" />
          新增分類
        </button>
      </div>

      <div class="categories-grid">
        <div v-for="cat in categories" :key="cat.id" class="category-card">
          <div class="category-icon" :style="{ backgroundColor: cat.color + '20' }">
            <TagIcon :style="{ color: cat.color }" class="icon-md" />
          </div>
          <div class="category-info">
            <div class="category-name">{{ cat.name }}</div>
            <div class="category-count">{{ cat.count }} 個檔案</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.categories-page {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 1.5rem;
  overflow: hidden;
}

.categories-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  background-color: #252837;
  border-radius: 0.625rem;
  border: 1px solid #374151;
  padding: 1.25rem;
  min-height: 0;
}

.categories-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.25rem;
  flex-shrink: 0;
}

.categories-header h3 {
  font-size: 1rem;
  font-weight: 600;
  color: white;
  margin: 0;
}

.icon-sm {
  width: 1rem;
  height: 1rem;
  margin-right: 0.375rem;
}

.icon-md {
  width: 1.25rem;
  height: 1.25rem;
}

.categories-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 1rem;
  overflow-y: auto;
}

.category-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1rem;
  background-color: #1a1d2e;
  border: 1px solid #374151;
  border-radius: 0.5rem;
  cursor: pointer;
  transition: all 0.2s;
}

.category-card:hover {
  border-color: rgba(99, 102, 241, 0.5);
  transform: translateY(-2px);
}

.category-icon {
  width: 2.5rem;
  height: 2.5rem;
  border-radius: 0.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.category-info {
  flex: 1;
  min-width: 0;
}

.category-name {
  font-weight: 500;
  color: white;
  font-size: 0.9375rem;
  margin-bottom: 0.25rem;
}

.category-count {
  font-size: 0.8125rem;
  color: #9ca3af;
}
</style>
