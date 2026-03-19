<script setup>
import { ref } from 'vue'

const currentStep = ref(1)
const ruleOptions = ref([
  { id: 'type', label: '檔案類型', enabled: true },
  { id: 'date', label: '日期', enabled: true },
  { id: 'category', label: '主題分類', enabled: true },
  { id: 'tags', label: '標籤', enabled: false }
])

const nextStep = () => {
  if (currentStep.value < 4) currentStep.value++
}

const prevStep = () => {
  if (currentStep.value > 1) currentStep.value--
}
</script>

<template>
  <div class="organizer-page">
    <div class="page-header-compact">
      <h1>一鍵整理</h1>
      <p>自動整理並分類檔案</p>
    </div>

    <div class="organizer-content">
      <!-- 步驟指示器 -->
      <div class="step-indicator">
        <div v-for="i in 4" :key="i" :class="['step', i < currentStep ? 'completed' : i === currentStep ? 'active' : 'inactive']">
          <div class="step-number">{{ i }}</div>
          <span class="step-label">
            {{ i === 1 ? '選擇規則' : i === 2 ? '預覽結果' : i === 3 ? '確認執行' : '完成' }}
          </span>
        </div>
      </div>

      <!-- 步驟內容 -->
      <div class="step-content">
        <div v-if="currentStep === 1" class="step-panel">
          <h3>選擇分類規則</h3>
          <div class="rule-list">
            <label v-for="rule in ruleOptions" :key="rule.id" class="rule-item">
              <input v-model="rule.enabled" type="checkbox" />
              <span>{{ rule.label }}</span>
            </label>
          </div>
        </div>

        <div v-else-if="currentStep === 2" class="step-panel">
          <h3>預覽整理結果</h3>
          <div class="preview-info">即將整理 0 個檔案</div>
        </div>

        <div v-else-if="currentStep === 3" class="step-panel">
          <h3>確認並執行</h3>
          <div class="confirm-info">確認要開始整理嗎？</div>
        </div>

        <div v-else class="step-panel">
          <h3>整理完成</h3>
          <div class="success-info">已成功整理檔案</div>
        </div>
      </div>

      <!-- 操作按鈕 -->
      <div class="step-actions">
        <button @click="prevStep" :disabled="currentStep === 1" class="btn-outline">上一步</button>
        <button @click="nextStep" :disabled="currentStep === 4" class="btn-primary">
          {{ currentStep === 3 ? '確認執行' : currentStep === 4 ? '完成' : '下一步' }}
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.organizer-page {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 1.5rem;
  overflow: hidden;
}

.organizer-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-height: 0;
}

.step-indicator {
  display: flex;
  justify-content: space-between;
  margin-bottom: 2rem;
  flex-shrink: 0;
}

.step {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  flex: 1;
}

.step-number {
  width: 2.25rem;
  height: 2.25rem;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  border: 2px solid;
  font-size: 0.9375rem;
}

.step.active .step-number {
  background-color: #6366f1;
  border-color: #6366f1;
  color: white;
}

.step.completed .step-number {
  background-color: #10b981;
  border-color: #10b981;
  color: white;
}

.step.inactive .step-number {
  border-color: #4b5563;
  color: #4b5563;
}

.step-label {
  font-size: 0.875rem;
  color: #9ca3af;
}

.step.active .step-label {
  color: white;
  font-weight: 500;
}

.step-content {
  flex: 1;
  min-height: 0;
  margin-bottom: 1.5rem;
}

.step-panel {
  background-color: #252837;
  border-radius: 0.625rem;
  border: 1px solid #374151;
  padding: 1.5rem;
  height: 100%;
  overflow-y: auto;
}

.step-panel h3 {
  font-size: 1.125rem;
  font-weight: 600;
  color: white;
  margin: 0 0 1.25rem 0;
}

.rule-list {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
}

.rule-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem;
  background-color: #1a1d2e;
  border: 1px solid #374151;
  border-radius: 0.5rem;
  cursor: pointer;
  transition: all 0.2s;
}

.rule-item:hover {
  border-color: #6366f1;
}

.rule-item input {
  width: 1.125rem;
  height: 1.125rem;
}

.rule-item span {
  color: #d1d5db;
  font-size: 0.9375rem;
}

.preview-info,
.confirm-info,
.success-info {
  text-align: center;
  padding: 3rem;
  color: #9ca3af;
  font-size: 1.125rem;
}

.step-actions {
  display: flex;
  justify-content: space-between;
  gap: 1rem;
  flex-shrink: 0;
}

.step-actions button {
  min-width: 120px;
}
</style>
