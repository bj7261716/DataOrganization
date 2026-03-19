<script setup>
import { ref } from 'vue'
import { MagnifyingGlassIcon } from '@heroicons/vue/24/outline'

const isScanning = ref(false)
const scanProgress = ref(0)
const scanResult = ref(null)
const scanError = ref(null)
const scanConfig = ref({
  path: 'D:\\_In_progress\\other\\DataOrganization_Claude\\Test',
  recursive: true,
  includeHidden: false
})

const startScan = async () => {
  isScanning.value = true
  scanProgress.value = 0
  scanResult.value = null
  scanError.value = null

  try {
    // 開始進度動畫
    const progressInterval = setInterval(() => {
      if (scanProgress.value < 90) {
        scanProgress.value += 5
      }
    }, 300)

    // 呼叫後端 API
    const response = await fetch('http://localhost:5000/api/scan', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        path: scanConfig.value.path,
        recursive: scanConfig.value.recursive,
        includeHidden: scanConfig.value.includeHidden
      })
    })

    clearInterval(progressInterval)

    if (!response.ok) {
      const error = await response.json()
      throw new Error(error.error || '掃描失敗')
    }

    const data = await response.json()
    scanProgress.value = 100
    scanResult.value = data

    // 延遲重置進度條
    setTimeout(() => {
      isScanning.value = false
      scanProgress.value = 0
    }, 2000)

  } catch (error) {
    console.error('掃描失敗:', error)
    scanError.value = error.message
    isScanning.value = false
    scanProgress.value = 0
  }
}
</script>

<template>
  <div class="scanner-page">
    <div class="page-header-compact">
      <h1>掃描分析</h1>
      <p>掃描並分析檔案系統</p>
    </div>

    <div class="scanner-content">
      <div class="scanner-card">
        <h3>掃描設定</h3>

        <div class="form-group">
          <label>掃描路徑</label>
          <input v-model="scanConfig.path" type="text" class="input" />
        </div>

        <div class="checkbox-group">
          <label>
            <input v-model="scanConfig.recursive" type="checkbox" />
            <span>遞迴掃描子目錄</span>
          </label>
          <label>
            <input v-model="scanConfig.includeHidden" type="checkbox" />
            <span>包含隱藏檔案</span>
          </label>
        </div>

        <button @click="startScan" :disabled="isScanning" class="btn-primary">
          <MagnifyingGlassIcon class="btn-icon" />
          {{ isScanning ? '掃描中...' : '開始掃描' }}
        </button>

        <div v-if="isScanning" class="progress-section">
          <div class="progress-info">
            <span>掃描進度</span>
            <span class="progress-percent">{{ scanProgress }}%</span>
          </div>
          <div class="progress">
            <div class="progress-bar" :style="{ width: scanProgress + '%' }"></div>
          </div>
        </div>
      </div>

      <div class="scanner-result">
        <h3>掃描結果</h3>

        <div v-if="scanError" class="error-message">
          <p>❌ 掃描失敗</p>
          <p class="hint">{{ scanError }}</p>
        </div>

        <div v-else-if="scanResult" class="result-success">
          <div class="result-item">
            <span class="result-label">總共掃描：</span>
            <span class="result-value">{{ scanResult.total_scanned }} 個檔案</span>
          </div>
          <div class="result-item">
            <span class="result-label">新增檔案：</span>
            <span class="result-value success">{{ scanResult.new_files }} 個</span>
          </div>
          <div class="result-item">
            <span class="result-label">更新檔案：</span>
            <span class="result-value info">{{ scanResult.updated_files }} 個</span>
          </div>
          <p class="hint">掃描完成！請前往儀表板查看統計資料。</p>
        </div>

        <div v-else class="empty-state">
          <p>尚未掃描檔案</p>
          <p class="hint">點擊「開始掃描」按鈕開始掃描</p>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.scanner-page {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 1.5rem;
  overflow: hidden;
}

.page-header-compact {
  flex-shrink: 0;
  margin-bottom: 1.25rem;
}

.page-header-compact h1 {
  font-size: 1.75rem;
  font-weight: 700;
  color: white;
  margin: 0 0 0.375rem 0;
}

.page-header-compact p {
  color: #9ca3af;
  font-size: 0.875rem;
  margin: 0;
}

.scanner-content {
  flex: 1;
  display: grid;
  grid-template-columns: 400px 1fr;
  gap: 1.25rem;
  min-height: 0;
}

.scanner-card,
.scanner-result {
  background-color: #252837;
  border-radius: 0.625rem;
  border: 1px solid #374151;
  padding: 1.25rem;
  display: flex;
  flex-direction: column;
}

.scanner-card h3,
.scanner-result h3 {
  font-size: 1rem;
  font-weight: 600;
  color: white;
  margin: 0 0 1rem 0;
}

.form-group {
  margin-bottom: 1rem;
}

.form-group label {
  display: block;
  font-size: 0.875rem;
  color: #9ca3af;
  margin-bottom: 0.5rem;
}

.checkbox-group {
  display: flex;
  gap: 1.5rem;
  margin-bottom: 1.25rem;
}

.checkbox-group label {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.875rem;
  color: #d1d5db;
  cursor: pointer;
}

.checkbox-group input[type="checkbox"] {
  width: 1rem;
  height: 1rem;
}

.btn-icon {
  width: 1.125rem;
  height: 1.125rem;
  margin-right: 0.5rem;
}

.progress-section {
  margin-top: 1.25rem;
  padding-top: 1.25rem;
  border-top: 1px solid #374151;
}

.progress-info {
  display: flex;
  justify-content: space-between;
  margin-bottom: 0.5rem;
  font-size: 0.875rem;
  color: #9ca3af;
}

.progress-percent {
  color: #6366f1;
  font-weight: 600;
}

.scanner-result {
  overflow-y: auto;
}

.empty-state {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #6b7280;
}

.empty-state p {
  margin: 0.25rem 0;
}

.empty-state .hint {
  font-size: 0.875rem;
}

.error-message {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  color: #ef4444;
}

.error-message p {
  margin: 0.25rem 0;
}

.error-message .hint {
  font-size: 0.875rem;
  color: #9ca3af;
}

.result-success {
  padding: 1.25rem;
  background-color: rgba(34, 197, 94, 0.1);
  border: 1px solid rgba(34, 197, 94, 0.3);
  border-radius: 0.5rem;
}

.result-item {
  display: flex;
  justify-content: space-between;
  margin-bottom: 0.75rem;
  font-size: 0.9375rem;
}

.result-label {
  color: #9ca3af;
}

.result-value {
  color: white;
  font-weight: 600;
}

.result-value.success {
  color: #4ade80;
}

.result-value.info {
  color: #22d3ee;
}

.result-success .hint {
  margin-top: 0.75rem;
  padding-top: 0.75rem;
  border-top: 1px solid rgba(34, 197, 94, 0.2);
  font-size: 0.875rem;
  color: #9ca3af;
  text-align: center;
}

@media (max-width: 1200px) {
  .scanner-content {
    grid-template-columns: 1fr;
    grid-template-rows: auto 1fr;
  }
}
</style>
