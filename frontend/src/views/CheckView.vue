<template>
    <div class="bg-white shadow-xl rounded-2xl p-8 border border-gray-100 w-full max-w-lg mx-auto mt-12">
      <h2 class="text-2xl font-bold text-gray-800 mb-6 text-center">Consulta de CNPJ</h2>
  
      <div class="flex flex-col sm:flex-row gap-4">
        <input
          v-model="cnpj"
          @input="onInput"
          maxlength="18"
          placeholder="Digite o CNPJ"
          class="flex-1 border border-gray-300 rounded-lg px-4 py-3 focus:ring-2 focus:ring-blue-500 focus:outline-none text-gray-700"
        />
        <button
          @click="checkCnpj"
          :disabled="loading"
          class="bg-blue-600 hover:bg-blue-700 disabled:opacity-50 text-white font-semibold px-6 py-3 rounded-lg transition-all"
        >
          {{ loading ? 'Verificando...' : 'Verificar' }}
        </button>
      </div>
  
      <div v-if="error" class="mt-6 text-center text-red-600 font-semibold">
        {{ error }}
      </div>
  
      <div v-if="result" class="mt-8 border-t pt-6 text-gray-700 animate-fadeIn">

<!-- CABEÇALHO -->
<h3 class="text-xl font-semibold text-center mb-4">Resultado da Consulta</h3>

<!-- Requerente -->
<p><strong>Requerente:</strong> {{ result.requerente || result.convenente }}</p>

<!-- CNPJ -->
<p class="mt-1"><strong>CNPJ:</strong> {{ cnpj }}</p>

<!-- Pendências -->
<p class="mt-1">
  <strong>Processos com Pendência:</strong>
  {{ result.processos_com_pendencia || 'Nenhum' }}
</p>

<!-- STATUS: PENDÊNCIA -->
<div v-if="result.status === 'pendencia'"
     class="mt-6 bg-red-100 border border-red-300 text-red-800 px-4 py-3 rounded-md text-center font-semibold">
  ⚠️ Este convenente possui pendências!
</div>

<!-- STATUS: ANÁLISE -->
<div v-if="result.status === 'analise'"
     class="mt-6 bg-yellow-100 border border-yellow-300 text-yellow-800 px-4 py-3 rounded-md text-center font-semibold">
  ⏳ Seu cadastro está em análise pela equipe.
</div>

<!-- STATUS: REJEITADO -->
<div v-if="result.status === 'rejeitado'"
     class="mt-6 bg-red-100 border border-red-300 text-red-800 px-4 py-3 rounded-md text-center font-semibold">
  ❌ Seu cadastro foi rejeitado. Entre em contato: suporte@goias.gov.br
</div>

<!-- STATUS: APROVADO -->
<div v-if="result.status === 'aprovado'" class="mt-6 text-center">
  <div class="bg-green-100 border border-green-300 text-green-800 px-4 py-3 rounded-md font-semibold mb-4">
    ✅ Cadastro aprovado! Sua certidão está disponível.
  </div>

  <a :href="result.pdf_url"
     target="_blank"
     class="bg-blue-600 hover:bg-blue-700 text-white px-5 py-2 rounded-lg font-semibold">
    📄 Baixar Certidão PDF
  </a>
</div>

<!-- STATUS: OK (sem pendências do banco principal) -->
<div v-if="result.status === 'ok'"
     class="mt-6 bg-green-100 border border-green-300 text-green-800 px-4 py-3 rounded-md text-center font-semibold">
  ✅ Nenhuma pendência encontrada!
</div>

</div>

    </div>
  </template>
  
  <script setup>
  import { ref } from 'vue'
  import api from '../api'
  
  const cnpj = ref('')
  const result = ref(null)
  const error = ref('')
  const loading = ref(false)
  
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
  
  function onInput(e) {
    cnpj.value = maskCNPJ(e.target.value)
  }
  
  async function checkCnpj() {
    error.value = ''
    result.value = null
    const digits = onlyDigits(cnpj.value)
  
    if (digits.length !== 14) {
      error.value = 'CNPJ inválido. Digite os 14 dígitos.'
      return
    }
  
    loading.value = true
    try {
      const { data } = await api.get('/verificar_cnpj', {
        params: { cnpj: digits },
      })
      result.value = data
    } catch (err) {
      if (err.response?.status === 404) {
        error.value = 'Nenhum registro encontrado para este CNPJ.'
      } else {
        error.value = 'Erro ao consultar o CNPJ.'
      }
    } finally {
      loading.value = false
    }
  }
  </script>
  
  
  <style scoped>
  @keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
  }
  .animate-fadeIn { animation: fadeIn 0.4s ease-in-out; }
  </style>
  