<template>
  <div id="app-wrapper">
    <AppHeader />
    <main>
      <RouterView />
    </main>
    <AppFooter />
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import AppHeader from '@/components/AppHeader.vue'
import AppFooter from '@/components/AppFooter.vue'
import { useProductosStore } from '@/stores/productos'

const store = useProductosStore()
onMounted(() => store.inicializar())
</script>
