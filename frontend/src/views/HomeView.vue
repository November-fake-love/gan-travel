<template>
  <div>
    <el-card class="hero" shadow="never">
      <h1>全球文旅路线智能规划</h1>
      <p>手写邻接表、二叉堆、Dijkstra、A* 与分层分区图，覆盖 11 座国内外城市</p>
      <el-autocomplete
        v-model="keyword"
        :fetch-suggestions="querySearch"
        value-key="name"
        placeholder="搜索景点，如：滕王阁、埃菲尔铁塔"
        style="width:480px"
        clearable
        @select="handleSelect"
        @keyup.enter="onEnter"
      >
        <template #default="{ item }">
          <div class="sug-item">
            <span class="sug-name">{{ item.name }}</span>
            <span class="sug-city">{{ item.city }}</span>
          </div>
        </template>
      </el-autocomplete>
    </el-card>

    <h2 class="section-title">选择目的地</h2>
    <div class="city-grid">
      <el-card v-for="city in cities" :key="city.code" class="city-card"
               shadow="hover" @click="goCity(city)">
        <div class="city-name">{{ city.name }}</div>
        <div class="city-country">{{ city.country }}</div>
        <el-tag size="small" :type="city.tier === 'oversea' ? 'warning' : ''">
          {{ city.tier === 'oversea' ? '海外' : '国内' }}
        </el-tag>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useSpotStore } from '../stores/spot'
import { suggestSpots } from '../api'

const router = useRouter()
const store = useSpotStore()
const cities = ref([])
const keyword = ref('')
const lastResults = ref([])

onMounted(async () => {
  cities.value = await store.loadCities()
})

function goCity(city) {
  router.push({ path: '/map', query: { city: city.code } })
}

async function querySearch(q, cb) {
  if (!q) {
    lastResults.value = []
    cb([])
    return
  }
  const results = await suggestSpots(q)
  lastResults.value = results
  cb(results)
}

function handleSelect(item) {
  router.push(`/spot/${item.id}`)
}

function onEnter() {
  // 输入完整名称回车，直接跳第一个匹配结果
  if (lastResults.value.length) {
    router.push(`/spot/${lastResults.value[0].id}`)
  }
}
</script>

<style scoped>
.hero { background: linear-gradient(135deg, #e3f2fd, #f3e5f5); border: none; }
.hero h1 { margin: 0 0 8px; color: #1565c0; }
.hero p { color: #555; margin: 0 0 18px; }
.sug-item { display: flex; justify-content: space-between; align-items: center;
            width: 100%; gap: 12px; }
.sug-name { font-weight: 600; }
.sug-city { color: #999; font-size: 12px; }
.section-title { margin: 28px 0 16px; }
.city-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
             gap: 16px; }
.city-card { cursor: pointer; text-align: center; }
.city-name { font-size: 18px; font-weight: 700; }
.city-country { color: #888; font-size: 13px; margin: 6px 0; }
</style>
