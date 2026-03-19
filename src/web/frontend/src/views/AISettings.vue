<script setup>
import { ref } from 'vue'
import { CpuChipIcon } from '@heroicons/vue/24/outline'

const ocrSettings = ref({
  enabled: true,
  languages: ['chi_tra', 'eng'],
  confidence: 60
})

const imageRecognition = ref({
  enabled: false,
  model: 'clip'
})
</script>

<template>
  <div class="ai-settings-page">
    <div class="page-header-compact">
      <h1>AI 設定</h1>
      <p>Tesseract OCR 和 CLIP 模型設定</p>
    </div>

    <div class="ai-settings-content">
      <div class="settings-section">
        <div class="section-header">
          <div class="section-icon">
            <CpuChipIcon class="icon-md" />
          </div>
          <div>
            <h3>Tesseract OCR</h3>
            <p>免費本地 OCR 文字辨識</p>
          </div>
        </div>

        <div class="section-body">
          <label class="checkbox-label">
            <input v-model="ocrSettings.enabled" type="checkbox" />
            <span>啟用 OCR 文字辨識</span>
          </label>

          <div class="form-group">
            <label>辨識語言</label>
            <div class="checkbox-group">
              <label class="checkbox-label">
                <input type="checkbox" checked />
                <span>繁體中文</span>
              </label>
              <label class="checkbox-label">
                <input type="checkbox" checked />
                <span>英文</span>
              </label>
            </div>
          </div>

          <div class="form-group">
            <label>信心度閾值: {{ ocrSettings.confidence }}</label>
            <input v-model="ocrSettings.confidence" type="range" min="0" max="100" class="range-input" />
          </div>
        </div>
      </div>

      <div class="settings-section">
        <div class="section-header">
          <div class="section-icon section-icon-secondary">
            <CpuChipIcon class="icon-md" />
          </div>
          <div>
            <h3>CLIP 圖像辨識</h3>
            <p>免費本地圖像分類模型</p>
          </div>
        </div>

        <div class="section-body">
          <label class="checkbox-label">
            <input v-model="imageRecognition.enabled" type="checkbox" />
            <span>啟用圖像辨識</span>
          </label>

          <div class="info-box">
            <p>首次使用時會自動下載 CLIP 模型（約 350MB），請確保有足夠的儲存空間。</p>
          </div>
        </div>
      </div>

      <div class="actions">
        <button class="btn-outline">重設</button>
        <button class="btn-primary">儲存設定</button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.ai-settings-page {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 1.5rem;
  overflow: hidden;
}

.ai-settings-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
  overflow-y: auto;
}

.settings-section {
  background-color: #252837;
  border-radius: 0.625rem;
  border: 1px solid #374151;
  padding: 1.25rem;
  flex-shrink: 0;
}

.section-header {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 1.25rem;
}

.section-icon {
  width: 2.75rem;
  height: 2.75rem;
  background-color: rgba(99, 102, 241, 0.2);
  border-radius: 0.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #6366f1;
  flex-shrink: 0;
}

.section-icon-secondary {
  background-color: rgba(34, 211, 238, 0.2);
  color: #22d3ee;
}

.icon-md {
  width: 1.5rem;
  height: 1.5rem;
}

.section-header h3 {
  font-size: 1rem;
  font-weight: 600;
  color: white;
  margin: 0 0 0.25rem 0;
}

.section-header p {
  font-size: 0.8125rem;
  color: #9ca3af;
  margin: 0;
}

.section-body {
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.checkbox-label {
  display: flex;
  align-items: center;
  gap: 0.625rem;
  font-size: 0.9375rem;
  color: #d1d5db;
  cursor: pointer;
}

.checkbox-label input[type="checkbox"] {
  width: 1rem;
  height: 1rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.625rem;
}

.form-group label {
  font-size: 0.875rem;
  color: #9ca3af;
}

.checkbox-group {
  display: flex;
  gap: 1.5rem;
}

.range-input {
  width: 100%;
  height: 0.375rem;
  background-color: #374151;
  border-radius: 0.25rem;
  outline: none;
}

.info-box {
  padding: 0.875rem;
  background-color: rgba(234, 179, 8, 0.1);
  border: 1px solid rgba(234, 179, 8, 0.3);
  border-radius: 0.5rem;
}

.info-box p {
  font-size: 0.8125rem;
  color: #9ca3af;
  margin: 0;
}

.actions {
  display: flex;
  justify-content: flex-end;
  gap: 0.875rem;
  flex-shrink: 0;
}
</style>
