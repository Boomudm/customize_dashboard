import { defineStore } from 'pinia'

export interface WidgetConfig {
  id: string
  type: string
  title: string
  x: number
  y: number
  w: number
  h: number
  live?: boolean
}

export const useDashboardStore = defineStore('dashboard', {
  state: () => ({
    isEditMode: false,
    isSidebarOpen: false,
    widgets: [] as WidgetConfig[] // เริ่มต้นด้วยกระดานเปล่าๆ
  }),
  
  actions: {
    toggleEditMode() {
      this.isEditMode = !this.isEditMode
    },
    toggleSidebar() {
      this.isSidebarOpen = !this.isSidebarOpen
    },
    updateWidgetLayout(id: string, layout: { x?: number, y?: number, w?: number, h?: number }) {
      const widget = this.widgets.find(w => w.id === id)
      if (widget) {
        if (layout.x !== undefined) widget.x = layout.x
        if (layout.y !== undefined) widget.y = layout.y
        if (layout.w !== undefined) widget.w = layout.w
        if (layout.h !== undefined) widget.h = layout.h
      }
    },
    // ฟังก์ชันสร้าง Widget ใหม่
    addWidget(type: string, title: string) {
      const newId = `w-${type}-${Date.now()}`
      this.widgets.push({
        id: newId,
        type: type,
        title: title,
        x: 100, // โผล่มาที่แกน X: 100
        y: 100, // โผล่มาที่แกน Y: 100
        w: type === 'trend' || type === 'table' ? 800 : 400, 
        h: type === 'pie' || type === 'table' ? 400 : 300,
        live: type === 'trend'
      })
    },
    // ฟังก์ชันลบ Widget
    removeWidget(id: string) {
      this.widgets = this.widgets.filter(w => w.id !== id)
    }
  }
})