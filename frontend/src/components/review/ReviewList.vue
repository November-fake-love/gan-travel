<template>
  <div class="review-list">
    <ReviewNode v-for="node in reviews" :key="node.id"
                :node="node" :spot-id="spotId" @changed="bubble" />
    <el-empty v-if="!reviews.length" description="还没有点评，来抢沙发" />
  </div>
</template>

<script setup>
import ReviewNode from './ReviewNode.vue'

defineProps({
  reviews: { type: Array, default: () => [] },
  spotId: { type: [Number, String], default: null },
})
const emit = defineEmits(['changed'])

function bubble() {
  emit('changed')
}
</script>
