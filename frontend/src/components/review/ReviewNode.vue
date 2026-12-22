<template>
  <div class="review-node">
    <div class="review-head">
      <el-avatar :size="32">{{ node.author?.charAt(0) || '游' }}</el-avatar>
      <div>
        <div class="author">{{ node.author || '游客' }}</div>
        <el-rate :model-value="node.rating" disabled size="small" />
      </div>
    </div>
    <p class="review-content">{{ node.content }}</p>
    <div class="review-footer">
      <span class="time">{{ node.created_at }}</span>
      <div class="btns">
        <el-button text size="small" type="primary" @click="onLike">
          赞 {{ node.likes || 0 }}
        </el-button>
        <el-button text size="small" type="primary"
                   @click="showReply = !showReply">回复</el-button>
        <el-button text size="small" type="danger" @click="onDelete">
          删除
        </el-button>
      </div>
    </div>

    <div v-if="showReply" class="reply-box">
      <el-input v-model="replyContent" size="small" placeholder="写下你的回复"
                style="flex:1" @keyup.enter="submitReply" />
      <el-button size="small" type="primary" @click="submitReply">发送</el-button>
    </div>

    <div v-if="node.children && node.children.length" class="children">
      <ReviewNode v-for="child in node.children" :key="child.id"
                  :node="child" :spot-id="spotId" @changed="bubble" />
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { likeReview, deleteReview, postReview } from '../../api'

const props = defineProps({
  node: { type: Object, required: true },
  spotId: { type: [Number, String], default: null },
})
const emit = defineEmits(['changed'])

const showReply = ref(false)
const replyContent = ref('')

function bubble() {
  emit('changed')
}

async function onLike() {
  await likeReview(props.node.id)
  props.node.likes = (props.node.likes || 0) + 1
}

async function submitReply() {
  const content = replyContent.value.trim()
  if (!content) {
    return
  }
  // 回复挂在当前节点下，parent_id 为当前点评 id
  await postReview({
    spot_id: props.spotId || props.node.spot_id,
    content, parent_id: props.node.id, rating: 5, user_id: 1,
  })
  replyContent.value = ''
  showReply.value = false
  ElMessage.success('回复成功')
  emit('changed')
}

async function onDelete() {
  await ElMessageBox.confirm('确定删除这条点评及其全部回复吗？', '删除确认', {
    type: 'warning', confirmButtonText: '删除', cancelButtonText: '取消',
  })
  const res = await deleteReview(props.node.id)
  ElMessage.success(`已删除 ${res.deleted} 条`)
  emit('changed')
}
</script>

<style scoped>
.review-node { padding: 14px 0; border-bottom: 1px solid #f0f0f0; }
.review-head { display: flex; gap: 10px; align-items: center; }
.author { font-weight: 600; font-size: 14px; }
.review-content { margin: 8px 0 4px; color: #333; line-height: 1.6; }
.review-footer { display: flex; justify-content: space-between;
                 align-items: center; color: #999; font-size: 12px; }
.btns { display: flex; gap: 2px; }
.reply-box { display: flex; gap: 8px; align-items: center; margin: 8px 0; }
.time { font-size: 12px; }
.children { margin-left: 42px; }
</style>
