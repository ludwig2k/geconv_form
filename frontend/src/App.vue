<template>
  <div class="min-h-screen flex flex-col font-sans bg-gray-50 text-gray-800">
    <!-- Navbar -->
    <Navbar />

    <!-- Conteúdo -->
    <main class="flex-1 flex justify-center items-start px-4 sm:px-8 py-10">
      <div class="w-full max-w-5xl">
        <RouterView />
      </div>
    </main>

    <!-- Rodapé -->
    <footer class="bg-gray-900 text-gray-400 text-center py-4 text-sm">
      © {{ new Date().getFullYear() }}
      <span class="text-white font-medium">Planilha Municípios</span> — Todos os direitos reservados
    </footer>
  </div>
</template>

<script setup>
import Navbar from '@/components/Navbar.vue'
import { RouterView } from 'vue-router'
</script>
