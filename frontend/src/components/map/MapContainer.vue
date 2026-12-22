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
let markerLayer = null

onMounted(() => {
  map = L.map(mapEl.value).setView(props.center, props.zoom)
  // 高德矢量瓦片：国内可访问、街道级标注、无需申请 key
  L.tileLayer(
    'https://webrd0{s}.is.autonavi.com/appmaptile?lang=zh_cn&size=1&scale=1&style=8&x={x}&y={y}&z={z}',
    {
      subdomains: ['1', '2', '3', '4'],
      attribution: '&copy; 高德地图',
      maxZoom: 18,
    },
  ).addTo(map)
  markerLayer = L.layerGroup().addTo(map)
  renderMarkers(props.spots)
})

watch(() => props.spots, (spots) => {
  if (map) {
    renderMarkers(spots)
  }
})

watch(() => props.zoom, (zoom) => {
  if (map) {
    map.setZoom(zoom)
  }
})

function renderMarkers(spots) {
  // 先清空旧标记，避免切换城市时重复累积
  markerLayer.clearLayers()
  spots.forEach((spot) => {
    // circleMarker 为纯矢量，不依赖图片，避免默认图标 404
    const marker = L.circleMarker([spot.lat, spot.lon], {
      radius: 7,
      color: '#fff',
      weight: 2,
      fillColor: '#1976d2',
      fillOpacity: 0.95,
    })
    marker.bindTooltip(spot.name, { direction: 'top' })
    marker.on('click', () => router.push(`/spot/${spot.id}`))
    markerLayer.addLayer(marker)
  })
  if (spots.length) {
    map.fitBounds(spots.map((s) => [s.lat, s.lon]), { padding: [40, 40] })
  }
}
</script>

<style scoped>
.map-container { height: 560px; width: 100%; border-radius: 8px; overflow: hidden; }
</style>
