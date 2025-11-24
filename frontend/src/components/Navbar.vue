<template>
    <header class="bg-white border-b border-gray-200 shadow-sm sticky top-0 z-50">
      <nav class="max-w-6xl mx-auto flex justify-between items-center px-6 py-4">
        <div class="flex items-center space-x-2">
          <div class="h-8 w-8 bg-primary rounded-lg flex items-center justify-center text-white font-bold">PM</div>
          <h1 class="text-lg font-semibold text-gray-800 tracking-tight">
            <span class="text-primary">Planilha</span> Municípios
          </h1>
        </div>
  
        <ul class="flex items-center space-x-6 text-sm font-medium">
          <li>
            <RouterLink to="/" class="hover:text-primary transition" active-class="text-primary font-semibold">
              Consulta
            </RouterLink>
          </li>
          <li>
            <RouterLink to="/register" class="hover:text-primary transition" active-class="text-primary font-semibold">
              Cadastro
            </RouterLink>
          </li>
          <li>
            <RouterLink to="/admin" class="hover:text-primary transition" active-class="text-primary font-semibold">
              Admin
            </RouterLink>
          </li>
        </ul>
      </nav>
    </header>
  </template>
  
  <script setup>
  import { RouterLink } from 'vue-router'
  </script>
  