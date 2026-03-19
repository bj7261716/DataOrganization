<script setup>
import { ref } from 'vue'

const settings = ref({
  theme: 'dark',
  language: 'zh-TW',
  autoScan: true,
  scanInterval: 24
})
</script>

<template>
  <div class="settings-page">
    <div class="page-header-compact">
      <h1>系統設定</h1>
      <p>全域設定和偏好</p>
    </div>

    <div class="settings-content">
      <div class="settings-card">
        <h3>一般設定</h3>

        <div class="settings-form">
          <div class="form-group">
            <label>主題</label>
            <select v-model="settings.theme" class="input">
              <option value="light">淺色</option>
              <option value="dark">深色</option>
            </select>
          </div>

          <div class="form-group">
            <label>語言</label>
            <select v-model="settings.language" class="input">
              <option value="zh-TW">繁體中文</option>
              <option value="en">English</option>
            </select>
          </div>

          <div class="divider"></div>

          <label class="checkbox-label">
            <input v-model="settings.autoScan" type="checkbox" />
            <span>啟用自動掃描</span>
          </label>

          <div v-if="settings.autoScan" class="form-group">
            <label>掃描間隔（小時）</label>
            <input v-model="settings.scanInterval" type="number" class="input" />
          </div>

          <div class="divider"></div>

          <div class="actions">
            <button class="btn-outline">重設為預設值</button>
            <button class="btn-primary">儲存設定</button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.settings-page {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 1.5rem;
  overflow: hidden;
}

.settings-content {
  flex: 1;
  overflow-y: auto;
}

.settings-card {
  background-color: #252837;
  border-radius: 0.625rem;
  border: 1px solid #374151;
  padding: 1.5rem;
  max-width: 600px;
}

.settings-card h3 {
  font-size: 1.125rem;
  font-weight: 600;
  color: white;
  margin: 0 0 1.5rem 0;
}

.settings-form {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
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

.divider {
  height: 1px;
  background-color: #374151;
  margin: 0.5rem 0;
}

.actions {
  display: flex;
  justify-content: flex-end;
  gap: 0.875rem;
}
</style>
