<template>
  <div ref="mapEl" class="map-container"></div>
</template>

<script setup>
import { onMounted, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import L from 'leaflet'

const props = defineProps({
  spots: { type: Array, default: () => [] },
  center: { type: Array, default: () => [30.5, 114.5] },
  zoom: { type: Number, default: 5 },
})

const router = useRouter()
const mapEl = ref(null)
let map = null

onMounted(() => {
  map = L.map(mapEl.value).setView(props.center, props.zoom)
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: '&copy; OpenStreetMap',
    maxZoom: 19,
  }).addTo(map)
  addMarkers(props.spots)
})

watch(() => props.spots, (spots) => {
  if (map) addMarkers(spots)
})

function addMarkers(spots) {
  spots.forEach((spot) => {
    const marker = L.marker([spot.lat, spot.lon]).addTo(map)
    marker.bindPopup(
      `<b>${spot.name}</b><br/><span style="color:#1976d2">点击查看详情</span>`)
    marker.on('popupclick', () => router.push(`/spot/${spot.id}`))
    marker.on('click', () => {
      if (spot.id) router.push(`/spot/${spot.id}`)
    })
  })
  if (spots.length) {
    map.fitBounds(spots.map((s) => [s.lat, s.lon]), { padding: [40, 40] })
  }
}
</script>

<style scoped>
.map-container { height: 520px; width: 100%; border-radius: 8px; overflow: hidden; }
</style>
