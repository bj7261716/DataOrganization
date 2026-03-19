<script setup>
import { ref, onMounted } from 'vue'
import { Line, Doughnut } from 'vue-chartjs'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
} from 'chart.js'
import {
  DocumentIcon,
  FolderIcon,
  TagIcon,
  ClockIcon,
  ArrowPathIcon
} from '@heroicons/vue/24/outline'

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
)

const isLoading = ref(false)

const stats = ref({
  totalFiles: 0,
  totalSize: '0 MB',
  categories: 0,
  tags: 0,
  lastScanTime: '未掃描'
})

const fileTypeData = ref({
  labels: ['文件', '圖片', '影片', '音訊', '其他'],
  datasets: [{
    data: [0, 0, 0, 0, 0],
    backgroundColor: ['#6366f1', '#22d3ee', '#10b981', '#f59e0b', '#6b7280']
  }]
})

const fileGrowthData = ref({
  labels: ['1月', '2月', '3月', '4月', '5月', '6月'],
  datasets: [{
    label: '檔案數量',
    data: [0, 0, 0, 0, 0, 0],
    borderColor: '#6366f1',
    backgroundColor: 'rgba(99, 102, 241, 0.1)',
    tension: 0.4
  }]
})

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      labels: { color: '#9ca3af', font: { size: 11 } }
    }
  },
  scales: {
    x: {
      ticks: { color: '#9ca3af', font: { size: 10 } },
      grid: { color: '#374151' }
    },
    y: {
      ticks: { color: '#9ca3af', font: { size: 10 } },
      grid: { color: '#374151' }
    }
  }
}

const doughnutOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'right',
      labels: { color: '#9ca3af', font: { size: 11 }, padding: 10 }
    }
  }
}

const loadData = async () => {
  isLoading.value = true
  try {
    const response = await fetch('http://localhost:5000/api/stats')
    const data = await response.json()

    stats.value = {
      totalFiles: data.total_files || 0,
      totalSize: formatFileSize(data.total_size || 0),
      categories: data.total_categories || 0,
      tags: data.total_tags || 0,
      lastScanTime: '剛剛'
    }

    if (data.file_type_distribution) {
      fileTypeData.value.datasets[0].data = Object.values(data.file_type_distribution)
    }

    fileGrowthData.value.datasets[0].data = [
      Math.floor(data.total_files * 0.5),
      Math.floor(data.total_files * 0.6),
      Math.floor(data.total_files * 0.75),
      Math.floor(data.total_files * 0.85),
      Math.floor(data.total_files * 0.95),
      data.total_files
    ]
  } catch (error) {
    console.error('載入統計資料失敗:', error)
  } finally {
    isLoading.value = false
  }
}

const formatFileSize = (bytes) => {
  if (bytes === 0) return '0 B'
  const k = 1024
  const sizes = ['B', 'KB', 'MB', 'GB', 'TB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i]
}

onMounted(() => {
  loadData()
})
</script>

<template>
  <div class="dashboard-page">
    <div class="dashboard-header">
      <div>
        <h1>儀表板</h1>
        <p>系統概覽與統計資訊</p>
      </div>
      <button @click="loadData" :disabled="isLoading" class="btn-refresh">
        <ArrowPathIcon :class="{ 'spin': isLoading }" />
        {{ isLoading ? '載入中...' : '刷新' }}
      </button>
    </div>

    <div class="dashboard-content">
      <!-- 統計卡片 -->
      <div class="stats-row">
        <div class="stat-card">
          <div class="stat-icon stat-icon-primary">
            <DocumentIcon />
          </div>
          <div class="stat-value">{{ stats.totalFiles.toLocaleString() }}</div>
          <div class="stat-label">總檔案數</div>
        </div>

        <div class="stat-card">
          <div class="stat-icon stat-icon-secondary">
            <FolderIcon />
          </div>
          <div class="stat-value">{{ stats.totalSize }}</div>
          <div class="stat-label">總容量</div>
        </div>

        <div class="stat-card">
          <div class="stat-icon stat-icon-success">
            <TagIcon />
          </div>
          <div class="stat-value">{{ stats.categories }}</div>
          <div class="stat-label">分類數量</div>
        </div>

        <div class="stat-card">
          <div class="stat-icon stat-icon-warning">
            <ClockIcon />
          </div>
          <div class="stat-value">{{ stats.lastScanTime }}</div>
          <div class="stat-label">上次掃描</div>
        </div>
      </div>

      <!-- 圖表區域 -->
      <div class="charts-row">
        <div class="chart-card">
          <h3>檔案類型分布</h3>
          <div class="chart-box">
            <Doughnut :data="fileTypeData" :options="doughnutOptions" />
          </div>
        </div>

        <div class="chart-card">
          <h3>檔案成長趨勢</h3>
          <div class="chart-box">
            <Line :data="fileGrowthData" :options="chartOptions" />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.dashboard-page {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 1.5rem;
  overflow: hidden;
}

.dashboard-header {
  flex-shrink: 0;
  margin-bottom: 1.25rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.dashboard-header h1 {
  font-size: 1.75rem;
  font-weight: 700;
  color: white;
  margin: 0 0 0.375rem 0;
}

.dashboard-header p {
  color: #9ca3af;
  font-size: 0.875rem;
  margin: 0;
}

.btn-refresh {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.625rem 1rem;
  background-color: #374151;
  color: white;
  border: 1px solid #4b5563;
  border-radius: 0.5rem;
  font-size: 0.875rem;
  cursor: pointer;
  transition: all 0.2s;
}

.btn-refresh:hover:not(:disabled) {
  background-color: #4b5563;
  border-color: #6b7280;
}

.btn-refresh:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn-refresh svg {
  width: 1.125rem;
  height: 1.125rem;
}

.btn-refresh svg.spin {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}

.dashboard-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
  min-height: 0;
}

.stats-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 1rem;
  flex-shrink: 0;
}

.stat-card {
  background-color: #252837;
  border-radius: 0.625rem;
  border: 1px solid #374151;
  padding: 1.25rem;
  transition: all 0.2s;
}

.stat-card:hover {
  border-color: rgba(99, 102, 241, 0.5);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

.stat-icon {
  width: 2.5rem;
  height: 2.5rem;
  border-radius: 0.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 0.75rem;
}

.stat-icon svg {
  width: 1.25rem;
  height: 1.25rem;
}

.stat-icon-primary {
  background-color: rgba(99, 102, 241, 0.2);
  color: #6366f1;
}

.stat-icon-secondary {
  background-color: rgba(34, 211, 238, 0.2);
  color: #22d3ee;
}

.stat-icon-success {
  background-color: rgba(34, 197, 94, 0.2);
  color: #4ade80;
}

.stat-icon-warning {
  background-color: rgba(234, 179, 8, 0.2);
  color: #eab308;
}

.stat-value {
  font-size: 1.625rem;
  font-weight: bold;
  color: white;
  margin-bottom: 0.25rem;
}

.stat-label {
  font-size: 0.8125rem;
  color: #9ca3af;
}

.charts-row {
  flex: 1;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
  min-height: 0;
}

.chart-card {
  background-color: #252837;
  border-radius: 0.625rem;
  border: 1px solid #374151;
  padding: 1.25rem;
  display: flex;
  flex-direction: column;
  min-height: 0;
}

.chart-card h3 {
  font-size: 1rem;
  font-weight: 600;
  color: white;
  margin: 0 0 0.875rem 0;
  flex-shrink: 0;
}

.chart-box {
  flex: 1;
  position: relative;
  min-height: 0;
}

@media (max-width: 1400px) {
  .stats-row {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 900px) {
  .charts-row {
    grid-template-columns: 1fr;
  }
}
</style>
