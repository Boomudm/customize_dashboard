<template>
  <div class="gauge-card">
    
    <!-- Header -->
    <div class="header">
      <div>
        <h2>Precision Gauge</h2>
        <p>Realtime Weight Monitoring</p>
      </div>

      <div
        class="status-badge"
        :class="status"
      >
        {{ status.toUpperCase() }}
      </div>
    </div>

    <!-- Gauge -->
    <div class="gauge-wrapper">
      <svg class="gauge-svg" viewBox="0 0 10 130">
        
        <!-- Background Arc -->
        <path
          d="M20 100 A80 80 0 0 1 180 100"
          fill="none"
          stroke="#2b2b2b"
          stroke-width="16"
          stroke-linecap="round"
        />

        <!-- Active Arc -->
        <path
          d="M20 100 A80 80 0 0 1 180 100"
          fill="none"
          :stroke="statusColor"
          stroke-width="16"
          stroke-linecap="round"
          stroke-dasharray="251"
          :stroke-dashoffset="dashOffset"
          class="progress"
        />

      </svg>

      <!-- Center Content -->
      <div class="gauge-center">
        <h1 :style="{ color: statusColor }">
          {{ currentWeight.toFixed(2) }}
        </h1>

        <span>grams</span>
      </div>
    </div>

    <!-- Footer -->
    <div class="footer">
      <div class="limit-box">
        <span>MIN</span>
        <strong>{{ minLimit }}</strong>
      </div>

      <div class="limit-box">
        <span>MAX</span>
        <strong>{{ maxLimit }}</strong>
      </div>
    </div>

  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import axios from 'axios'

const currentWeight = ref(0)

const minLimit = 495
const maxLimit = 505

const fetchWeight = async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/current-weight')
    currentWeight.value = Number(response.data.weight)
  } catch (error) {
    console.error('Error:', error)
  }
}

let interval: ReturnType<typeof setInterval>

onMounted(() => {
  fetchWeight()
  interval = setInterval(fetchWeight, 1000)
})

onUnmounted(() => {
  clearInterval(interval)
})

const percentage = computed(() => {
  let pct = (currentWeight.value - minLimit) / (maxLimit - minLimit)
  pct = Math.max(0, Math.min(1, pct))
  return pct
})

const dashOffset = computed(() => {
  const circumference = 251
  return circumference - (percentage.value * circumference)
})

const status = computed(() => {
  if (currentWeight.value < minLimit) return 'under'
  if (currentWeight.value > maxLimit) return 'over'
  return 'pass'
})

const statusColor = computed(() => {
  if (status.value === 'under') return '#ffb020'
  if (status.value === 'over') return '#ff4d4f'
  return '#00d68f'
})
</script>

<style scoped>
.gauge-card {
  width: 100%;
  height: 100%;
  background: #111111;
  border-radius: 24px;
  padding: 24px;
  color: white;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  font-family: Inter, sans-serif;
  box-sizing: border-box;
  overflow: hidden;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
}

.header h2 {
  margin: 0;
  font-size: 22px;
  font-weight: 700;
}

.header p {
  margin-top: 4px;
  color: #888;
  font-size: 13px;
}

.status-badge {
  padding: 8px 14px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 700;
}

.status-badge.pass {
  background: rgba(0, 214, 143, 0.15);
  color: #00d68f;
}

.status-badge.under {
  background: rgba(255, 176, 32, 0.15);
  color: #ffb020;
}

.status-badge.over {
  background: rgba(255, 77, 79, 0.15);
  color: #ff4d4f;
}

.gauge-wrapper {
  position: relative;
  width: 100%;
  height: 260px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.gauge-svg {
  width: 100%;
  max-width: 320px;
  margin-left: 60px;
}

.progress {
  transition: stroke-dashoffset 0.5s ease, stroke 0.3s ease;
}

.gauge-center {
  position: absolute;
  top: 55%;
  left: 10%;
  transform: translateY(-50%);
  text-align: center;
}

.gauge-center h1 {
  margin: 0;
  font-size: 40px;
  font-weight: 800;
  line-height: 1;
}

.gauge-center span {
  color: #888;
  font-size: 14px;
}

.footer {
  display: flex;
  justify-content: space-between;
  gap: 12px;
}

.limit-box {
  flex: 1;
  background: #1b1b1b;
  border-radius: 16px;
  padding: 16px;
}

.limit-box span {
  display: block;
  color: #777;
  font-size: 12px;
  margin-bottom: 6px;
}

.limit-box strong {
  font-size: 22px;
}
</style>