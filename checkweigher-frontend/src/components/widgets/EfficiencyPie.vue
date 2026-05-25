<template>
  <div class="pie-inner" style="display: flex; gap: 12px; align-items: center; width: 100%; height: 100%;">
    <v-chart class="chart" :option="chartOptions" autoresize style="width: 72px; height: 72px; flex-shrink: 0;" />
    
    <div class="pie-legend">
      <div class="leg-row">
        <div class="leg-dot" style="background:#00e5a0"></div>
        <span class="leg-label">PASS</span>
        <span class="leg-val">{{ data.pass }}%</span>
      </div>
      <div class="leg-row">
        <div class="leg-dot" style="background:#f5a623"></div>
        <span class="leg-label">UNDER</span>
        <span class="leg-val">{{ data.under }}%</span>
      </div>
      <div class="leg-row">
        <div class="leg-dot" style="background:#ff4d4d"></div>
        <span class="leg-label">OVER</span>
        <span class="leg-val">{{ data.over }}%</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { use } from 'echarts/core'
import { PieChart } from 'echarts/charts'
import { TooltipComponent } from 'echarts/components'
import { CanvasRenderer } from 'echarts/renderers'
import VChart from 'vue-echarts'
import axios from 'axios'

use([PieChart, TooltipComponent, CanvasRenderer])

const data = ref({ pass: 0, under: 0, over: 0 })

const fetchData = async () => {
  const response = await axios.get('http://localhost:8000/api/summary')
  data.value = {
    pass: response.data.pass_pct,
    under: response.data.under_pct,
    over: response.data.over_pct,
  }
}

let interval: ReturnType<typeof setInterval>
onMounted(() => {
  fetchData()
  interval = setInterval(fetchData, 5000) // pie ไม่จำเป็นต้อง poll ถี่เท่า chart หลัก
})
onUnmounted(() => clearInterval(interval))

const chartOptions = computed(() => ({
  tooltip: {
    trigger: 'item',
    backgroundColor: '#161c2a',
    borderColor: 'rgba(255,255,255,0.14)',
    textStyle: { color: '#e8eaf2', fontFamily: 'IBM Plex Mono', fontSize: 11 }
  },
  series: [
    {
      type: 'pie',
      radius: ['70%', '100%'],
      avoidLabelOverlap: false,
      itemStyle: {
        borderColor: '#111620',
        borderWidth: 2
      },
      label: { show: false },
      data: [
        { value: data.value.pass, name: 'PASS', itemStyle: { color: '#00e5a0' } },
        { value: data.value.under, name: 'UNDER', itemStyle: { color: '#f5a623' } },
        { value: data.value.over, name: 'OVER', itemStyle: { color: '#ff4d4d' } }
      ]
    }
  ]
}))
</script>