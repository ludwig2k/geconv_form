<template>
    <div class="bg-white shadow-xl rounded-2xl p-8 border border-gray-100">
      <h2 class="text-2xl font-bold text-gray-800 mb-6 text-center">
        Cadastrar Novo CNPJ
      </h2>
  
      <form @submit.prevent="register" class="space-y-4">
        <input
        v-model="form.cnpj"
        @input="onInputCnpj"
        placeholder="CNPJ"
        class="w-full border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-primary focus:outline-none"
        />
        <input
          v-model="form.razao_social"
          placeholder="Razão Social"
          class="w-full border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-primary focus:outline-none"
        /> 
        <button
          type="submit"
          class="w-full bg-green-600 hover:bg-green-700 text-white py-3 rounded-lg font-medium transition"
        >
          Enviar Cadastro
        </button>
      </form>
  
      <p v-if="message" class="mt-6 text-center text-blue-600 font-medium">{{ message }}</p>
    </div>

    <!-- Modal -->
<div
  v-if="showModal"
  class="fixed inset-0 bg-black bg-opacity-40 flex items-center justify-center z-50"
>
  <div class="bg-white rounded-2xl shadow-2xl p-8 w-80 text-center animate-fade-in">
    <div class="flex justify-center mb-4">
      <div class="bg-green-100 p-4 rounded-full">
        <svg
          xmlns="http://www.w3.org/2000/svg"
          class="h-10 w-10 text-green-600"
          fill="none"
          viewBox="0 0 24 24"
          stroke="currentColor"
        >
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
            d="M5 13l4 4L19 7" />
        </svg>
      </div>
    </div>

    <h2 class="text-lg font-semibold text-gray-800 mb-2">
      Cadastro enviado!
    </h2>
    <p class="text-gray-600 mb-6">Seu cadastro foi enviado para análise.</p>

    <button
      @click="showModal = false"
      class="bg-green-600 hover:bg-green-700 text-white px-5 py-2 rounded-lg"
    >
      OK
    </button>
  </div>
</div>

  </template>
  
  <script setup>
  import { ref } from 'vue'
  import api from '../api'
  
  const showModal = ref(false)
  const form = ref({ cnpj: '', razao_social: '', email: '' })
  
  function onlyDigits(v) {
    return (v || '').replace(/\D/g, '')
  }
  
  function maskCNPJ(v) {
    const s = onlyDigits(v).slice(0, 14)
    if (s.length <= 2) return s
    if (s.length <= 5) return s.replace(/^(\d{2})(\d+)/, '$1.$2')
    if (s.length <= 8) return s.replace(/^(\d{2})(\d{3})(\d+)/, '$1.$2.$3')
    if (s.length <= 12) return s.replace(/^(\d{2})(\d{3})(\d{3})(\d+)/, '$1.$2.$3/$4')
    return s.replace(/^(\d{2})(\d{3})(\d{3})(\d{4})(\d{0,2}).*/, '$1.$2.$3/$4-$5')
  }
  
  function onInputCnpj(e) {
    form.value.cnpj = maskCNPJ(e.target.value)
  }
  
  async function register() {
    const cleanCnpj = onlyDigits(form.value.cnpj)
    if (cleanCnpj.length !== 14) return
  
    try {
      await api.post('/register', {
        ...form.value,
        cnpj: cleanCnpj
      })
  
      form.value = { cnpj: '', razao_social: '', email: '' }
  
      // Mostra modal
      showModal.value = true
  
    } catch {
      console.log('erro cadastro')
    }
  }
  </script>  
  <style>
  @keyframes fade-in {
    from { opacity: 0; transform: scale(0.9); }
    to { opacity: 1; transform: scale(1); }
  }
  .animate-fade-in {
    animation: fade-in 0.2s ease-out;
  }
  </style>
  
  
  
  