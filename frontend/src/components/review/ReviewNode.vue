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
      <span>{{ node.created_at }}</span>
      <el-button text size="small" type="primary">回复</el-button>
    </div>
    <div v-if="node.children && node.children.length" class="children">
      <ReviewNode v-for="child in node.children" :key="child.id"
                  :node="child" />
    </div>
  </div>
</template>

<script setup>
// SFC 按文件名 ReviewNode 自动支持模板内递归引用
defineProps({
  node: { type: Object, required: true },
})
</script>

<style scoped>
.review-node { padding: 14px 0; border-bottom: 1px solid #f0f0f0; }
.review-head { display: flex; gap: 10px; align-items: center; }
.author { font-weight: 600; font-size: 14px; }
.review-content { margin: 8px 0 4px; color: #333; line-height: 1.6; }
.review-footer { display: flex; justify-content: space-between;
                 align-items: center; color: #999; font-size: 12px; }
.children { margin-left: 42px; }
</style>
