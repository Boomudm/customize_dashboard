<template>
  <div class="table-wrap">
    <table>
      <thead>
        <tr>
          <th>Timestamp</th>
          <th>SKU</th>
          <th>Weight</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="row in logs" :key="row.id">
          <td>{{ formatTime(row.timestamp) }}</td>
          <td>{{ row.sku }}</td>
          <td class="weight-col">{{ row.weight.toFixed(2) }}g</td>
          <td>
            <span :class="['status-badge', row.status.toLowerCase()]">
              {{ row.status.toUpperCase() }}
            </span>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
<script setup lang="ts">
import { ref, onMounted, onUnmounted } from "vue";
import axios from "axios";

interface LogEntry {
  id: number;
  timestamp: string;
  sku: string;
  weight: number;
  status: string;
}

const logs = ref<LogEntry[]>([]);

const fetchLogs = async () => {
  try {
    const response = await axios.get(
      "http://localhost:8000/api/logs?limit=150",
    );
    logs.value = response.data;
  } catch (error) {
    console.error("Error fetching logs:", error);
  }
};

const formatTime = (isoString: string) => {
  const date = new Date(isoString);
  return (
    date.toLocaleTimeString("en-GB", { hour12: false }) +
    "." +
    String(date.getMilliseconds()).padStart(3, "0").slice(0, 2)
  );
};

let interval: ReturnType<typeof setInterval>;
onMounted(() => {
  fetchLogs();
  interval = setInterval(fetchLogs, 5000);
});

onUnmounted(() => clearInterval(interval));
</script>
