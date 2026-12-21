<template>
  <div class="video-page">
    <p class="tip">滚轮上下滑动切换视频，模拟抖音竖屏信息流</p>
    <div class="feed-wrap">
      <VideoSwiper :videos="videos" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import VideoSwiper from '../components/video/VideoSwiper.vue'
import { getVideoFeed } from '../api'

const videos = ref([])

onMounted(async () => {
  videos.value = await getVideoFeed()
})
</script>

<style scoped>
.video-page { max-width: 420px; margin: 0 auto; }
.tip { text-align: center; color: #888; font-size: 13px; }
.feed-wrap { margin-top: 12px; }
</style>
