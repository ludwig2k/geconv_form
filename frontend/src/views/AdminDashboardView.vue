<template>
    <div class="p-8">
  
      <!-- SENHA DE ACESSO -->
      <div v-if="!acessoPermitido" class="flex justify-center items-center h-screen">
        <div class="bg-white shadow-xl rounded-xl p-8 w-96">
          <h2 class="text-xl font-bold mb-4 text-center">Acesso Restrito</h2>
          <input
            v-model="senhaDigitada"
            type="password"
            placeholder="Digite a senha"
            class="w-full border rounded-lg px-4 py-2 mb-4"
          />
          <button
            @click="validarSenha"
            class="w-full bg-blue-600 text-white py-2 rounded-lg hover:bg-blue-700"
          >
            Entrar
          </button>
          <p v-if="erroSenha" class="text-red-500 mt-3 text-center">{{ erroSenha }}</p>
        </div>
      </div>
  
      <!-- CONTEÚDO SOMENTE APÓS SENHA -->
      <div v-else>
        <h1 class="text-2xl font-bold mb-4">Cadastros Pendentes</h1>
  
        <div v-if="pending.length === 0" class="text-gray-600">
          Nenhum cadastro pendente.
        </div>
  
        <table v-else class="w-full border-collapse border">
          <thead class="bg-gray-100">
            <tr>
              <th class="border p-2">CNPJ</th>
              <th class="border p-2">Requerente</th>
              <th class="border p-2">Status</th>
              <th class="border p-2">Ações</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="p in pending" :key="p.id">
              <td class="border p-2">{{ p.cnpj }}</td>
              <td class="border p-2">{{ p.requerente }}</td>
              <td class="border p-2">{{ p.status }}</td>
              <td class="border p-2 text-center">
                <button
                  @click="abrirConfirmacao('approve', p)"
                  class="bg-green-600 text-white px-3 py-1 rounded mr-2 hover:bg-green-700"
                >
                  Aprovar
                </button>
  
                <button
                  @click="abrirConfirmacao('reject', p)"
                  class="bg-red-600 text-white px-3 py-1 rounded hover:bg-red-700"
                >
                  Rejeitar
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
  
      <!-- MODAL DE CONFIRMAÇÃO -->
      <div
        v-if="modalAberto"
        class="fixed inset-0 bg-black/40 flex justify-center items-center"
      >
        <div class="bg-white w-96 p-6 rounded-xl shadow-lg">
          <h2 class="text-xl font-semibold text-center mb-3">
            {{ acao === 'approve' ? 'Aprovar Cadastro?' : 'Rejeitar Cadastro?' }}
          </h2>
  
          <p class="text-gray-700 text-center mb-6">
            Deseja realmente
            <strong>{{ acao === 'approve' ? 'aprovar' : 'rejeitar' }}</strong>
            o cadastro do CNPJ:
            <strong>{{ selecionado?.cnpj }}</strong>?
          </p>
  
          <div class="flex justify-between mt-4">
            <button
              @click="modalAberto = false"
              class="px-4 py-2 rounded bg-gray-300 hover:bg-gray-400"
            >
              Cancelar
            </button>
  
            <button
              @click="confirmar()"
              class="px-4 py-2 rounded text-white"
              :class="acao === 'approve' ? 'bg-green-600 hover:bg-green-700' : 'bg-red-600 hover:bg-red-700'"
            >
              Confirmar
            </button>
          </div>
        </div>
      </div>
  
    </div>
  </template>
  
  <script setup>
  import { ref, onMounted } from "vue";
  import api from "../api";
  
  // senha de acesso
  const acessoPermitido = ref(false);
  const senhaDigitada = ref("");
  const erroSenha = ref("");
  
  function validarSenha() {
    if (senhaDigitada.value === "abada") {
      acessoPermitido.value = true;
    } else {
      erroSenha.value = "Senha incorreta";
    }
  }
  
  // dados
  const pending = ref([]);
  
  async function fetchPending() {
    try {
      const { data } = await api.get("/admin/pending");
      pending.value = data;
    } catch (error) {
      console.error("Erro ao buscar pendentes:", error);
    }
  }
  
  onMounted(fetchPending);
  
  // modal
  const modalAberto = ref(false);
  const acao = ref(null);
  const selecionado = ref(null);
  
  function abrirConfirmacao(tipo, registro) {
    acao.value = tipo;
    selecionado.value = registro;
    modalAberto.value = true;
  }
  
  async function confirmar() {
    if (!selecionado.value) return;
  
    if (acao.value === "approve") {
      await api.post(`/admin/approve/${selecionado.value.id}`);
    } else if (acao.value === "reject") {
      await api.post(`/admin/reject/${selecionado.value.id}`);
    }
  
    modalAberto.value = false;
    fetchPending();
  }
  </script>
  