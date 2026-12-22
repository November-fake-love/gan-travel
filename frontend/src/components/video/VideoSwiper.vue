<template>
  <div class="video-feed" @wheel.prevent="onWheel">
    <div class="feed-track" :style="{ transform: `translateY(-${index * 100}%)` }">
      <div v-for="video in videos" :key="video.id" class="video-item">
        <!-- 点击跳转抖音观看 -->
        <a class="video-placeholder" :href="video.url" target="_blank"
           rel="noopener">
          <el-icon class="play-icon"><VideoPlay /></el-icon>
          <p class="go-douyin">点击前往抖音观看</p>
          <p class="video-url">{{ video.url }}</p>
        </a>

        <div class="video-meta">
          <h3>{{ video.title }}</h3>
          <p>@{{ video.author?.username || 'demo' }} · {{ video.spot || '' }}</p>
        </div>

        <!-- 右侧操作栏：点赞/收藏/评论 -->
        <div class="side-actions">
          <button class="act" @click="onLike(video)">
            <span class="act-ico">点赞</span>
            <span class="act-num">{{ likeCount(video) }}</span>
          </button>
          <button class="act" @click="onFavorite(video)">
            <el-icon class="act-ico" :class="{ faved: video.is_favorite }">
              <Star />
            </el-icon>
            <span class="act-num">
              {{ video.is_favorite ? '已收藏' : '收藏' }}
            </span>
          </button>
          <button class="act" @click="openComments(video)">
            <el-icon class="act-ico"><ChatDotRound /></el-icon>
            <span class="act-num">{{ video.comments_count }}</span>
          </button>
        </div>
      </div>
    </div>

    <div class="index-badge">{{ index + 1 }} / {{ videos.length }}</div>
    <div v-if="index === videos.length - 1" class="end-tip">已经到底啦</div>

    <!-- 评论面板 -->
    <div v-if="commentVideo" class="comment-mask" @click.self="closeComments">
      <div class="comment-box">
        <div class="comment-header">
          <span>评论 {{ commentVideo.comments_count }}</span>
          <button class="close" @click="closeComments">关闭</button>
        </div>
        <div class="comment-list">
          <div v-for="c in comments" :key="c.id" class="comment-item">
            <div class="c-author">{{ c.author }}</div>
            <div class="c-content">{{ c.content }}</div>
          </div>
          <p v-if="!comments.length" class="empty">还没有评论，来抢沙发</p>
        </div>
        <div class="comment-input">
          <input v-model="commentText" placeholder="友善发言，回车发送"
                 @keyup.enter="sendComment" />
          <button @click="sendComment">发送</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import { VideoPlay, Star, ChatDotRound } from '@element-plus/icons-vue'
import {
  likeVideo, favoriteVideo, getVideoComments, postVideoComment,
} from '../../api'

const props = defineProps({
  videos: { type: Array, default: () => [] },
})

const index = ref(0)
const likedMap = reactive({})
const commentVideo = ref(null)
const comments = ref([])
const commentText = ref('')
// 切换锁：过渡动画期间忽略后续滚轮，避免一次滚动连跳多页造成卡顿
const isSwitching = ref(false)

function onWheel(e) {
  if (isSwitching.value) {
    return
  }
  let next = index.value
  if (e.deltaY > 0) {
    // 边界限制在最后一条，不再无限下滑到空白
    next = Math.min(index.value + 1, props.videos.length - 1)
  } else {
    next = Math.max(index.value - 1, 0)
  }
  if (next === index.value) {
    return
  }
  index.value = next
  isSwitching.value = true
  setTimeout(() => {
    isSwitching.value = false
  }, 450)
}

function likeCount(video) {
  return (video.likes || 0) + (likedMap[video.id] ? 1 : 0)
}

async function onLike(video) {
  if (likedMap[video.id]) {
    ElMessage.info('已经点赞过啦')
    return
  }
  await likeVideo(video.id)
  likedMap[video.id] = true
}

async function onFavorite(video) {
  const res = await favoriteVideo(video.id)
  video.is_favorite = res.is_favorite
  ElMessage.success(res.is_favorite ? '已收藏' : '已取消收藏')
}

async function openComments(video) {
  commentVideo.value = video
  comments.value = await getVideoComments(video.id)
}

function closeComments() {
  commentVideo.value = null
  commentText.value = ''
}

async function sendComment() {
  const content = commentText.value.trim()
  if (!content) {
    return
  }
  await postVideoComment(commentVideo.value.id, content)
  commentText.value = ''
  comments.value = await getVideoComments(commentVideo.value.id)
  commentVideo.value.comments_count += 1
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
                     justify-content: center; color: #ccc;
                     background: linear-gradient(135deg, #1a1a2e, #16213e);
                     text-decoration: none; }
.video-placeholder:hover { color: #fff; }
.play-icon { font-size: 56px; color: rgba(255,255,255,0.8); }
.go-douyin { margin: 10px 0 4px; font-weight: 600; }
.video-url { font-size: 11px; color: #888; word-break: break-all;
             max-width: 90%; text-align: center; }
.video-meta { position: absolute; left: 16px; bottom: 20px; color: #fff;
              max-width: 60%; }
.video-meta h3 { margin: 0 0 6px; font-size: 16px; }
.video-meta p { margin: 0; font-size: 12px; opacity: 0.85; }
.side-actions { position: absolute; right: 12px; bottom: 90px;
                display: flex; flex-direction: column; gap: 18px; }
.act { background: none; border: none; color: #fff; cursor: pointer;
       display: flex; flex-direction: column; align-items: center; gap: 2px;
       padding: 0; }
.act-ico { font-size: 26px; }
.act-ico.faved { color: #ffcc00; }
.act-num { font-size: 12px; }
.index-badge { position: absolute; top: 12px; right: 12px; color: #fff;
               background: rgba(0,0,0,0.4); padding: 4px 10px;
               border-radius: 12px; font-size: 12px; }
.end-tip { position: absolute; bottom: 12px; left: 50%;
           transform: translateX(-50%); color: #fff;
           background: rgba(0,0,0,0.5); padding: 4px 14px;
           border-radius: 14px; font-size: 12px; white-space: nowrap; }
.comment-mask { position: absolute; inset: 0; background: rgba(0,0,0,0.5);
                display: flex; align-items: flex-end; z-index: 20; }
.comment-box { width: 100%; background: #fff; border-radius: 12px 12px 0 0;
               max-height: 70%; display: flex; flex-direction: column; }
.comment-header { display: flex; justify-content: space-between;
                  align-items: center; padding: 12px 16px;
                  border-bottom: 1px solid #f0f0f0; font-weight: 600; }
.close { border: none; background: none; color: #409eff; cursor: pointer; }
.comment-list { overflow-y: auto; padding: 8px 16px; flex: 1; }
.comment-item { padding: 10px 0; border-bottom: 1px solid #f5f5f5; }
.c-author { font-size: 13px; font-weight: 600; color: #333; }
.c-content { font-size: 14px; color: #555; margin-top: 4px; }
.empty { color: #999; text-align: center; padding: 20px 0; font-size: 13px; }
.comment-input { display: flex; gap: 8px; padding: 10px 16px;
                 border-top: 1px solid #f0f0f0; }
.comment-input input { flex: 1; border: 1px solid #dcdfe6; border-radius: 6px;
                       padding: 8px 10px; outline: none; }
.comment-input button { border: none; background: #409eff; color: #fff;
                        border-radius: 6px; padding: 0 16px; cursor: pointer; }
</style>
