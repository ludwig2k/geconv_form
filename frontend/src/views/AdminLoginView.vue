<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";

const router = useRouter();
const password = ref("");
const error = ref("");

const login = () => {
  if (password.value === "abada") {
    localStorage.setItem("admin_auth", "true");
    router.push("/admin/tabela");
  } else {
    error.value = "Senha incorreta. Tente novamente.";
  }
};
</script>

<template>
  <div class="flex flex-col items-center justify-center min-h-screen bg-gray-100">
    <div class="bg-white shadow-lg rounded-xl p-8 w-96">
      <h2 class="text-2xl font-bold text-center mb-4 text-gray-800">
        Acesso do Administrador
      </h2>
      <input
        v-model="password"
        type="password"
        placeholder="Digite a senha"
        class="border border-gray-300 rounded-md w-full px-3 py-2 mb-3 focus:ring-2 focus:ring-blue-500 focus:outline-none"
      />
      <button
        @click="login"
        class="w-full bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-md py-2 transition"
      >
        Entrar
      </button>
      <p v-if="error" class="text-red-600 mt-3 text-center">{{ error }}</p>
    </div>
  </div>
</template>
