<template>
  <div class="video-feed" @wheel.prevent="onWheel">
    <div class="feed-track" :style="{ transform: `translateY(-${index * 100}%)` }">
      <div v-for="(video, i) in videos" :key="video.id" class="video-item">
        <div class="video-placeholder">
          <el-icon class="play-icon"><VideoPlay /></el-icon>
          <p class="video-url">{{ video.url }}</p>
        </div>
        <div class="video-meta">
          <h3>{{ video.title }}</h3>
          <p>@{{ video.author?.username || 'demo' }} · {{ video.spot || '' }}</p>
          <div class="actions">
            <span><el-icon><Star /></el-icon> {{ video.likes }}</span>
            <span><el-icon><ChatDotRound /></el-icon> {{ video.comments_count }}</span>
          </div>
        </div>
      </div>
    </div>
    <div class="index-badge">{{ index + 1 }} / {{ videos.length }}</div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { VideoPlay, Star, ChatDotRound } from '@element-plus/icons-vue'

defineProps({
  videos: { type: Array, default: () => [] },
})

const index = ref(0)

function onWheel(e) {
  if (e.deltaY > 0) {
    index.value = Math.min(index.value + 1, 99)
  } else {
    index.value = Math.max(index.value - 1, 0)
  }
}
</script>

<style scoped>
.video-feed { position: relative; height: 600px; overflow: hidden;
             border-radius: 12px; background: #000; }
.feed-track { transition: transform 0.4s ease; height: 100%; }
.video-item { height: 600px; position: relative; display: flex;
              align-items: center; justify-content: center; }
.video-placeholder { width: 100%; height: 100%; display: flex;
                     flex-direction: column; align-items: center;
                     justify-content: center; color: #888;
                     background: linear-gradient(135deg, #1a1a2e, #16213e); }
.play-icon { font-size: 56px; color: rgba(255,255,255,0.7); }
.video-url { font-size: 12px; }
.video-meta { position: absolute; left: 20px; bottom: 24px; color: #fff; }
.video-meta h3 { margin: 0 0 6px; }
.video-meta p { margin: 0 0 10px; font-size: 13px; opacity: 0.85; }
.actions { display: flex; gap: 18px; font-size: 14px; }
.actions span { display: flex; align-items: center; gap: 4px; }
.index-badge { position: absolute; top: 12px; right: 12px; color: #fff;
               background: rgba(0,0,0,0.4); padding: 4px 10px;
               border-radius: 12px; font-size: 12px; }
</style>
