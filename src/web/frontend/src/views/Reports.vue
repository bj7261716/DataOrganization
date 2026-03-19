<script setup>
import { ref } from 'vue'
import { ChartBarIcon } from '@heroicons/vue/24/outline'

const reportType = ref('summary')
</script>

<template>
  <div class="reports-page">
    <div class="page-header-compact">
      <h1>統計報表</h1>
      <p>詳細的統計分析報表</p>
    </div>

    <div class="reports-content">
      <div class="reports-header">
        <div class="header-icon">
          <ChartBarIcon class="icon-md" />
        </div>
        <h3>報表類型</h3>
      </div>

      <div class="tabs">
        <div @click="reportType = 'summary'" :class="['tab', { active: reportType === 'summary' }]">
          總覽報表
        </div>
        <div @click="reportType = 'category'" :class="['tab', { active: reportType === 'category' }]">
          分類報表
        </div>
        <div @click="reportType = 'timeline'" :class="['tab', { active: reportType === 'timeline' }]">
          時間軸報表
        </div>
      </div>

      <div class="report-content">
        <div class="empty-state">
          <p>統計報表功能開發中...</p>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.reports-page {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 1.5rem;
  overflow: hidden;
}

.reports-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  background-color: #252837;
  border-radius: 0.625rem;
  border: 1px solid #374151;
  padding: 1.25rem;
  min-height: 0;
}

.reports-header {
  display: flex;
  align-items: center;
  gap: 0.875rem;
  margin-bottom: 1.25rem;
  flex-shrink: 0;
}

.header-icon {
  width: 1.5rem;
  height: 1.5rem;
  color: #6366f1;
}

.icon-md {
  width: 1.5rem;
  height: 1.5rem;
}

.reports-header h3 {
  font-size: 1rem;
  font-weight: 600;
  color: white;
  margin: 0;
}

.tabs {
  display: flex;
  border-bottom: 1px solid #374151;
  margin-bottom: 1.25rem;
  flex-shrink: 0;
}

.tab {
  padding: 0.75rem 1.25rem;
  color: #9ca3af;
  cursor: pointer;
  border-bottom: 2px solid transparent;
  transition: all 0.2s;
  font-size: 0.9375rem;
  margin-bottom: -1px;
}

.tab:hover {
  color: white;
}

.tab.active {
  color: #6366f1;
  border-bottom-color: #6366f1;
}

.report-content {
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
