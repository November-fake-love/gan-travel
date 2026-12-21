<template>
  <el-card>
    <el-radio-group v-model="mode" class="mode">
      <el-radio-button value="intra">城市内规划</el-radio-button>
      <el-radio-button value="intercity">跨城枢纽规划</el-radio-button>
    </el-radio-group>

    <div v-if="mode === 'intra'" class="form">
      <el-select v-model="form.city" placeholder="城市" @change="onCity"
                 style="width:150px">
        <el-option v-for="c in cities" :key="c.code"
                   :label="c.name" :value="c.code" />
      </el-select>
      <el-select v-model="form.start" placeholder="起点" style="width:180px">
        <el-option v-for="s in spots" :key="s.id" :label="s.name" :value="s.name" />
      </el-select>
      <el-select v-model="form.goal" placeholder="终点" style="width:180px">
        <el-option v-for="s in spots" :key="s.id" :label="s.name" :value="s.name" />
      </el-select>
      <el-select v-model="form.algorithm" style="width:140px">
        <el-option label="Dijkstra" value="dijkstra" />
        <el-option label="A*" value="astar" />
        <el-option label="Floyd" value="floyd" />
      </el-select>
      <el-button type="primary" @click="runIntra">开始规划</el-button>
    </div>

    <div v-else class="form">
      <el-select v-model="hub.start" placeholder="起点城市" style="width:180px">
        <el-option v-for="c in cities" :key="c.code"
                   :label="c.name" :value="c.code" />
      </el-select>
      <el-select v-model="hub.goal" placeholder="终点城市" style="width:180px">
        <el-option v-for="c in cities" :key="c.code"
                   :label="c.name" :value="c.code" />
      </el-select>
      <el-button type="primary" @click="runInter">开始规划</el-button>
    </div>

    <el-divider />

    <div v-if="result.path" class="result">
      <h3>规划结果（{{ result.algorithm }}）</h3>
      <el-steps :active="result.path.length - 1" align-center>
        <el-step v-for="(p, i) in result.path" :key="i" :title="p" />
      </el-steps>
      <p class="cost">
        总成本：<b>{{ Number(result.cost).toFixed(2) }}</b>
        <span v-if="result.visited_count !== undefined">
          · 扩展节点数：{{ result.visited_count }}
        </span>
      </p>
    </div>
  </el-card>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useSpotStore } from '../stores/spot'
import { planIntra, planIntercity } from '../api'

const store = useSpotStore()
const cities = ref([])
const spots = ref([])
const mode = ref('intra')
const result = ref({})
const form = reactive({ city: '', start: '', goal: '', algorithm: 'dijkstra' })
const hub = reactive({ start: '', goal: '' })

onMounted(async () => {
  cities.value = await store.loadCities()
})

async function onCity() {
  spots.value = await store.loadSpots(form.city)
}

async function runIntra() {
  result.value = await planIntra(form)
}

async function runInter() {
  result.value = await planIntercity(hub.start, hub.goal)
}
</script>

<style scoped>
.mode { margin-bottom: 20px; }
.form { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; }
.result h3 { color: #1565c0; }
.cost { color: #555; margin-top: 16px; }
</style>
