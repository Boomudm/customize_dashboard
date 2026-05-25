<template>
  <DraggableComponent 
    class="widget"
    :class="{ 'is-editing': isEditMode }"
    v-model:x="localX"
    v-model:y="localY"
    v-model:w="localW"
    v-model:h="localH"
    :draggable="isEditMode" 
    :resizable="isEditMode"
    :active="isEditMode"
    :parent="true"
    drag-handle=".widget-header"
  >
    <div class="widget-header" :style="{ cursor: isEditMode ? 'grab' : 'default' }">
      <div class="widget-title">
        <div v-if="live" class="live-dot"></div> 
        {{ title }}
      </div>
      <div class="widget-actions" v-if="isEditMode">
        <div class="w-btn" @click="$emit('configure')">⚙️</div>
        <div class="w-btn danger" @click="$emit('remove')">✕</div>
      </div>
    </div>
    
    <div class="widget-body">
      <slot></slot>
    </div>
  </DraggableComponent>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'

// 📍 1. Import ตัวไลบรารีเข้ามา 📍
import _Draggable from 'vue3-draggable-resizable'
import 'vue3-draggable-resizable/dist/Vue3DraggableResizable.css'

// 📍 2. ดักจับบั๊ก Vite: ถ้ามันส่ง Object ซ้อนมา ให้เจาะเอา .default ไปใช้ 📍
const DraggableComponent = _Draggable.default || _Draggable

const props = defineProps({
  title: String,
  live: Boolean,
  x: { type: Number, default: 100 }, 
  y: { type: Number, default: 100 }, 
  w: { type: Number, default: 300 }, 
  h: { type: Number, default: 200 },
  isEditMode: Boolean
})

const emit = defineEmits(['update-layout', 'configure', 'remove'])

const localX = ref(props.x)
const localY = ref(props.y)
const localW = ref(props.w)
const localH = ref(props.h)

watch([localX, localY, localW, localH], ([nx, ny, nw, nh]) => {
  if (nx !== props.x || ny !== props.y || nw !== props.w || nh !== props.h) {
    emit('update-layout', { x: nx, y: ny, w: nw, h: nh })
  }
})

watch(() => props.x, (val) => localX.value = val)
watch(() => props.y, (val) => localY.value = val)
watch(() => props.w, (val) => localW.value = val)
watch(() => props.h, (val) => localH.value = val)
</script>

<style>
.widget {
  position: absolute;
  background: var(--bg1);
  border: 1px solid var(--border);
  border-radius: 12px;
  display: flex;
  flex-direction: column;
  user-select: none;
}

.widget-body {
  flex: 1;
  height: calc(100% - 35px);
  position: relative;
}

/* ปิดการรับเมาส์ของกราฟเวลาเปิด Edit Mode เพื่อให้ลากได้ */
.is-editing .widget-body {
  pointer-events: none !important;
}

.vdr-container .vdr-handle {
  width: 12px !important;
  height: 12px !important;
  background: var(--accent) !important;
  border-radius: 50%;
  border: 2px solid white;
}
.vdr-container {
  z-index: 10;
}
</style>