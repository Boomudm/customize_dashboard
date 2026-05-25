<template>
  <div class="topbar">
    <div class="logo">
      <div class="logo-dot"></div>
      Checkweigher IQ
    </div>
    <div class="topbar-tabs">
      <div class="tab active">Overview</div>
      <div class="tab">Line 2</div>
      <div class="tab">QC Report</div>
      <div class="tab" id="add-tab-btn" style="color:var(--text-ter)">+ New</div>
    </div>
    <div class="topbar-right">
      <div class="kpi-pill">
        <span>Total</span><strong>4,821</strong>
        <div class="sep"></div>
        <span>Pass rate</span><strong class="acc">86.2%</strong>
        <div class="sep"></div>
        <span>Throughput</span><strong>62/min</strong>
      </div>
      
      <div class="icon-btn" @click="isModalOpen = true" title="Add widget">
        <svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M7 1v12M1 7h12" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
      </div>

      <button 
        :class="['edit-btn', store.isEditMode ? 'edit-mode' : 'view-mode']" 
        @click="store.toggleEditMode()"
      >
        <svg v-if="!store.isEditMode" width="13" height="13" viewBox="0 0 13 13" fill="none"><path d="M9 2l2 2-6 6H3V8l6-6z" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round"/></svg>
        <svg v-else width="13" height="13" viewBox="0 0 13 13" fill="none"><path d="M2 7l3 3 6-6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
        {{ store.isEditMode ? 'Save Layout' : 'Edit Layout' }}
      </button>
    </div>
  </div>

  <div class="workspace">
    <div :class="['sidebar', { 'open': store.isSidebarOpen }]" id="sidebar">
      <div class="nav-btn active" title="Dashboard">
        <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><rect x="1" y="1" width="6" height="6" rx="1.5" stroke="currentColor" stroke-width="1.2"/><rect x="9" y="1" width="6" height="6" rx="1.5" stroke="currentColor" stroke-width="1.2"/><rect x="1" y="9" width="6" height="6" rx="1.5" stroke="currentColor" stroke-width="1.2"/><rect x="9" y="9" width="6" height="6" rx="1.5" stroke="currentColor" stroke-width="1.2"/></svg>
        <span class="nav-label">Dashboard</span>
      </div>
      <div class="nav-spacer"></div>
      <div class="nav-btn" @click="store.toggleSidebar()" title="Collapse">
        <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M6 4l4 4-4 4" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <span class="nav-label">Collapse</span>
      </div>
    </div>

    <div :class="['canvas', { 'edit-active': store.isEditMode }]" id="canvas">
      
      <div class="edit-banner" v-if="store.isEditMode">
        <svg width="12" height="12" viewBox="0 0 12 12" fill="none"><path d="M8.5 1.5l2 2-6 6H2.5v-2l6-6z" stroke="currentColor" stroke-width="1.2" stroke-linejoin="round"/></svg>
        EDIT MODE — drag to reposition, pull corner to resize
      </div>

      <WidgetWrapper 
        v-for="widget in store.widgets" 
        :key="widget.id"
        :title="widget.title"
        :live="widget.live"
        :x="widget.x" :y="widget.y" :w="widget.w" :h="widget.h"
        :isEditMode="store.isEditMode"
        @update-layout="store.updateWidgetLayout(widget.id, $event)"
        @remove="store.removeWidget(widget.id)"
      >
        <component :is="getWidgetComponent(widget.type)" />
      </WidgetWrapper>

    </div>

    <div class="modal-overlay" :class="{ 'open': isModalOpen }" @click.self="isModalOpen = false">
      <div class="modal-box">
        <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:16px">
          <div>
            <div class="modal-title">Add widget</div>
            <div class="modal-sub">Choose what to add to your canvas</div>
          </div>
          <div class="modal-close" @click="isModalOpen = false">✕</div>
        </div>
        
        <div class="widget-grid">
          <div class="widget-card" @click="addNewWidget('trend', 'Real-time trend')">
            <div class="widget-card-icon">📈</div>
            <div class="widget-card-name">Trend chart</div>
            <div class="widget-card-desc">Real-time line chart</div>
          </div>
          <div class="widget-card" @click="addNewWidget('gauge', 'Precision gauge')">
            <div class="widget-card-icon">⏱️</div>
            <div class="widget-card-name">Gauge</div>
            <div class="widget-card-desc">Arc gauge status</div>
          </div>
          <div class="widget-card" @click="addNewWidget('pie', 'Efficiency mix')">
            <div class="widget-card-icon">🥧</div>
            <div class="widget-card-name">Efficiency pie</div>
            <div class="widget-card-desc">PASS/OVER/UNDER ratio</div>
          </div>
          <div class="widget-card" @click="addNewWidget('table', 'Data stream')">
            <div class="widget-card-icon">📋</div>
            <div class="widget-card-name">Data table</div>
            <div class="widget-card-desc">Paginated log</div>
          </div>
        </div>
      </div>
    </div>

  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useDashboardStore } from '../stores/dashboard'
import WidgetWrapper from './WidgetWrapper.vue'
import EchartsTrend from './widgets/EchartsTrend.vue'
import GaugeStatus from './widgets/GaugeStatus.vue'
import EfficiencyPie from './widgets/EfficiencyPie.vue'
import DataGrid from './widgets/DataGrid.vue'

const store = useDashboardStore()
const isModalOpen = ref(false) // ตัวแปรคุมเปิด/ปิดหน้าต่าง Add Widget

const getWidgetComponent = (type: string) => {
  const components: Record<string, any> = {
    'trend': EchartsTrend,
    'gauge': GaugeStatus,
    'pie': EfficiencyPie,
    'table': DataGrid
  }
  return components[type]
}

// ฟังก์ชันเวลากดเพิ่ม Widget จากหน้าต่าง
const addNewWidget = (type: string, title: string) => {
  store.addWidget(type, title) // เพิ่มลง store
  isModalOpen.value = false // ปิดหน้าต่าง Modal
  
  // เปิดโหมด Edit อัตโนมัติเพื่อให้ลากจัดทรงได้เลย
  if (!store.isEditMode) {
    store.toggleEditMode()
  }
}
</script>