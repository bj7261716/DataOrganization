<script setup>
import { ref } from 'vue'
import { DocumentTextIcon, PlusIcon } from '@heroicons/vue/24/outline'

const rules = ref([
  { id: 1, name: '圖片自動分類', enabled: true, priority: 1 },
  { id: 2, name: '工作文件整理', enabled: true, priority: 2 },
  { id: 3, name: '舊檔案歸檔', enabled: false, priority: 3 }
])
</script>

<template>
  <div class="rules-page">
    <div class="page-header-compact">
      <h1>規則編輯</h1>
      <p>視覺化規則編輯器</p>
    </div>

    <div class="rules-content">
      <div class="rules-header">
        <h3>分類規則</h3>
        <button class="btn-primary btn-sm">
          <PlusIcon class="icon-sm" />
          新增規則
        </button>
      </div>

      <table class="rules-table">
        <thead>
          <tr>
            <th>規則名稱</th>
            <th>優先順序</th>
            <th>狀態</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="rule in rules" :key="rule.id">
            <td>
              <div class="rule-name">
                <DocumentTextIcon class="icon-sm-inline" />
                {{ rule.name }}
              </div>
            </td>
            <td>{{ rule.priority }}</td>
            <td>
              <span :class="rule.enabled ? 'badge-success' : 'badge-danger'">
                {{ rule.enabled ? '啟用' : '停用' }}
              </span>
            </td>
            <td>
              <button class="btn-ghost btn-sm">編輯</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.rules-page {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 1.5rem;
  overflow: hidden;
}

.rules-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  background-color: #252837;
  border-radius: 0.625rem;
  border: 1px solid #374151;
  padding: 1.25rem;
  min-height: 0;
}

.rules-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.25rem;
  flex-shrink: 0;
}

.rules-header h3 {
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

.icon-sm-inline {
  width: 1.125rem;
  height: 1.125rem;
  margin-right: 0.5rem;
  color: #6366f1;
}

.rules-table {
  width: 100%;
  font-size: 0.875rem;
}

.rules-table thead {
  border-bottom: 1px solid #374151;
}

.rules-table th {
  text-align: left;
  padding: 0.75rem;
  font-size: 0.75rem;
  color: #9ca3af;
  text-transform: uppercase;
  font-weight: 500;
}

.rules-table tbody tr {
  border-bottom: 1px solid #1f2937;
  transition: background-color 0.2s;
}

.rules-table tbody tr:hover {
  background-color: rgba(31, 41, 55, 0.5);
}

.rules-table td {
  padding: 0.875rem 0.75rem;
}

.rule-name {
  display: flex;
  align-items: center;
  color: #d1d5db;
}
</style>
