<template>
  <el-card class="user-card">
    <div class="profile">
      <el-avatar :size="72">D</el-avatar>
      <div>
        <h2>demo</h2>
        <p class="bio">演示账号 · 数据结构与算法课程设计</p>
      </div>
    </div>

    <el-divider />

    <el-row :gutter="16">
      <el-col :span="8" v-for="item in entries" :key="item.label">
        <el-card shadow="hover" class="entry" @click="$router.push(item.path)">
          <el-icon class="entry-icon"><component :is="item.icon" /></el-icon>
          <div>{{ item.label }}</div>
        </el-card>
      </el-col>
    </el-row>
  </el-card>
</template>

<script setup>
import { MapLocation, ChatLineSquare, VideoCamera, Position } from
  '@element-plus/icons-vue'

const entries = [
  { label: '地图探索', path: '/map', icon: MapLocation },
  { label: '路线规划', path: '/route', icon: Position },
  { label: '点评社区', path: '/review', icon: ChatLineSquare },
  { label: '短视频', path: '/video', icon: VideoCamera },
]
</script>

<style scoped>
.profile { display: flex; gap: 20px; align-items: center; }
.bio { color: #888; margin: 6px 0 0; }
.entry { text-align: center; cursor: pointer; margin-bottom: 16px; }
.entry-icon { font-size: 28px; color: #1976d2; margin-bottom: 8px; }
</style>
