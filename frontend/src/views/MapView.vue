<template>
  <div>
    <div class="toolbar">
      <el-select v-model="cityCode" placeholder="选择城市" @change="loadSpots"
                 style="width:200px">
        <el-option v-for="city in cities" :key="city.code"
                   :label="city.name" :value="city.code" />
      </el-select>
      <span class="tip">共 {{ spots.length }} 个景点，点击标记查看详情</span>
    </div>
    <MapContainer :spots="spots" :zoom="cityCode ? 12 : 4" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import MapContainer from '../components/map/MapContainer.vue'
import { useSpotStore } from '../stores/spot'

const route = useRoute()
const store = useSpotStore()
const cities = ref([])
const spots = ref([])
const cityCode = ref(route.query.city || '')

onMounted(async () => {
  cities.value = await store.loadCities()
  if (cityCode.value) await loadSpots()
})

async function loadSpots() {
  spots.value = await store.loadSpots(cityCode.value)
}
</script>

<style scoped>
.toolbar { display: flex; align-items: center; gap: 16px; margin-bottom: 16px; }
.tip { color: #888; font-size: 13px; }
</style>
