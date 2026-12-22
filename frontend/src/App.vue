<template>
  <div class="app-shell">
    <header class="topbar">
      <div class="brand" @click="$router.push('/')">环球文旅</div>
      <el-menu mode="horizontal" :router="true" :default-active="$route.path"
               class="nav-menu" ellipsis="false">
        <el-menu-item index="/">首页</el-menu-item>
        <el-menu-item index="/map">地图</el-menu-item>
        <el-menu-item index="/route">路线规划</el-menu-item>
        <el-menu-item index="/review">点评社区</el-menu-item>
        <el-menu-item index="/video">短视频</el-menu-item>
        <el-menu-item index="/user">我的</el-menu-item>
      </el-menu>
    </header>

    <main class="content">
      <router-view />
    </main>

    <footer class="footer">
      数据结构与算法课程设计 · 手写图算法内核 · 全球 11 城演示数据
    </footer>
  </div>
</template>

<style>
* { box-sizing: border-box; }
body { margin: 0; font-family: -apple-system, 'PingFang SC', 'Microsoft YaHei', sans-serif; }
.app-shell { min-height: 100vh; display: flex; flex-direction: column; }
.topbar { display: flex; align-items: center; padding: 0 24px; background: #fff;
          border-bottom: 1px solid #eee; position: sticky; top: 0; z-index: 1000; }
.brand { font-size: 22px; font-weight: 700; color: #1976d2; cursor: pointer;
         margin-right: 32px; white-space: nowrap; }
.nav-menu { flex: 1; border-bottom: none; }
.content { flex: 1; max-width: 1200px; width: 100%; margin: 0 auto; padding: 24px; }
.footer { text-align: center; color: #999; font-size: 13px; padding: 20px; }
</style>
