<template>
  <div class="review-page">
    <el-card>
      <div class="picker">
        <el-select v-model="cityCode" placeholder="选择城市" @change="loadSpots"
                   style="width:150px">
          <el-option v-for="c in cities" :key="c.code"
                     :label="c.name" :value="c.code" />
        </el-select>
        <el-select v-model="spotId" placeholder="选择景点" @change="loadReviews"
                   style="width:220px">
          <el-option v-for="s in spots" :key="s.id"
                     :label="s.name" :value="s.id" />
        </el-select>
      </div>

      <el-divider />
      <h4>发表点评</h4>
      <el-rate v-model="form.rating" />
      <el-input v-model="form.content" type="textarea" :rows="3"
                placeholder="分享你的游玩体验" style="margin:10px 0" />
      <el-button type="primary" :disabled="!spotId" @click="submit">
        发布点评
      </el-button>
    </el-card>

    <el-card style="margin-top:16px">
      <template #header>全部点评（楼中楼）</template>
      <ReviewList :reviews="reviews" :spot-id="spotId"
                  @changed="loadReviews" />
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useSpotStore } from '../stores/spot'
import { getReviews, postReview } from '../api'
import ReviewList from '../components/review/ReviewList.vue'

const store = useSpotStore()
const cities = ref([])
const spots = ref([])
const reviews = ref([])
const cityCode = ref('')
const spotId = ref(null)
const form = reactive({ content: '', rating: 5 })

onMounted(async () => {
  cities.value = await store.loadCities()
})

async function loadSpots() {
  spots.value = await store.loadSpots(cityCode.value)
}

async function loadReviews() {
  reviews.value = await getReviews(spotId.value)
}

async function submit() {
  await postReview({ spot_id: spotId.value, content: form.content,
                     rating: form.rating, user_id: 1 })
  form.content = ''
  await loadReviews()
}
</script>

<style scoped>
.picker { display: flex; gap: 12px; }
</style>
