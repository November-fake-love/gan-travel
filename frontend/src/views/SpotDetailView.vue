<template>
  <div v-if="spot">
    <el-page-header @back="$router.back()" class="back">
      <template #content>{{ spot.name }}</template>
    </el-page-header>

    <el-card class="detail">
      <div class="meta">
        <el-tag>{{ spot.category }}</el-tag>
        <el-rate :model-value="spot.rating" disabled allow-half />
        <span class="city">{{ spot.city }}</span>
      </div>
      <p class="desc">{{ spot.description }}</p>
      <div class="tags">
        <el-tag v-for="t in spot.tags" :key="t" size="small" effect="plain">
          {{ t }}
        </el-tag>
      </div>
      <p class="coord">坐标：{{ spot.lon }}, {{ spot.lat }}</p>

      <el-divider />
      <h4>外部链接</h4>
      <el-link type="primary" :href="spot.wiki_url" target="_blank"
               :underline="false" class="wiki">
        查看百科介绍：{{ spot.wiki_url }}
      </el-link>
    </el-card>

    <el-card class="review-card">
      <template #header>游客点评</template>
      <ReviewList :reviews="reviews" :spot-id="route.params.id"
                  @changed="reload" />
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { getSpotDetail, getReviews } from '../api'
import ReviewList from '../components/review/ReviewList.vue'

const route = useRoute()
const spot = ref(null)
const reviews = ref([])

onMounted(async () => {
  spot.value = await getSpotDetail(route.params.id)
  reviews.value = await getReviews(route.params.id)
})

async function reload() {
  reviews.value = await getReviews(route.params.id)
}
</script>

<style scoped>
.back { margin-bottom: 16px; }
.meta { display: flex; gap: 12px; align-items: center; }
.city { color: #888; }
.desc { line-height: 1.8; color: #333; }
.tags { display: flex; gap: 8px; margin: 10px 0; }
.coord { color: #999; font-size: 13px; }
.wiki { word-break: break-all; }
.review-card { margin-top: 16px; }
</style>
