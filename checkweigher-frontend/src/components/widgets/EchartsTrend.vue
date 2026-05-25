<template>
  <div class="chart-wrap">
    <v-chart class="chart" :option="chartOptions" autoresize />
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import { use } from 'echarts/core'
import { LineChart } from 'echarts/charts'
import { GridComponent, TooltipComponent, MarkLineComponent } from 'echarts/components'
import { CanvasRenderer } from 'echarts/renderers'
import VChart from 'vue-echarts'
import axios from 'axios'

use([LineChart, GridComponent, TooltipComponent, MarkLineComponent, CanvasRenderer])

const chartData = ref([])
const chartOptions = ref({})

// จัดรูปแบบสีให้ตรงกับ Theme ใน UI ไฟล์ (เขียว, เหลือง, แดง)
const accentColor = '#00e5a0' // [cite: 2]

const updateChartOptions = (data) => {
  chartOptions.value = {
    tooltip: { trigger: 'axis' },
    grid: { top: 20, right: 10, bottom: 20, left: 40 },
    xAxis: { 
      type: 'time',
      splitLine: { show: false } 
    },
    yAxis: { 
      type: 'value', 
      min: 490, max: 510,
      splitLine: { lineStyle: { color: 'rgba(255,255,255,0.04)' } } // อ้างอิงสี grid UI [cite: 143]
    },
    series: [
      {
        name: 'Weight',
        type: 'line',
        data: data,
        showSymbol: false,
        sampling: 'lttb', // สำคัญ: ช่วยลดกระตุกเวลาข้อมูลหนาแน่น
        itemStyle: { color: accentColor },
        lineStyle: { width: 1.5 },
        markLine: {
          symbol: 'none',
          data: [
            { yAxis: 505, name: 'UPPER', lineStyle: { color: '#ff4d4d', type: 'dashed' } }, // [cite: 3]
            { yAxis: 495, name: 'LOWER', lineStyle: { color: '#f5a623', type: 'dashed' } }  // [cite: 2]
          ]
        }
      }
    ]
  }
}

const fetchData = async () => {
  // ดึงแค่ 100-200 จุดล่าสุดเพื่อให้กราฟลื่น
  const response = await axios.get('http://localhost:8000/api/logs?limit=150')
  const formattedData = response.data.map(d => [d.timestamp, d.weight])
  updateChartOptions(formattedData)
}

let interval
onMounted(() => {
  fetchData()
  interval = setInterval(fetchData, 1000) // Polling ข้อมูลทุก 1 วินาที
})

onUnmounted(() => {
  clearInterval(interval)
})
</script>

<style scoped>
.chart { width: 100%; height: 100%; }
</style>