<script setup>
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import api from "@/api";
import { DataTable, Column } from "primevue";

const router = useRouter();
const convenentes = ref([]);
const loading = ref(true);

onMounted(async () => {
  // Verifica autenticação local
  if (localStorage.getItem("admin_auth") !== "true") {
    router.push("/admin");
    return;
  }

  const { data } = await api.get("/convenentes");
  convenentes.value = data;
  loading.value = false;
});

const salvarAlteracao = async (rowData) => {
  await api.put(`/convenentes/${rowData.id}`, rowData);
};
</script>

<template>
  <div class="p-8 bg-gray-50 min-h-screen">
    <div class="flex justify-between items-center mb-4">
      <h1 class="text-2xl font-bold text-gray-700">Gerenciar Convenentes</h1>
      <button
        @click="() => { localStorage.removeItem('admin_auth'); router.push('/admin'); }"
        class="bg-red-600 hover:bg-red-700 text-white rounded-md px-4 py-2"
      >
        Sair
      </button>
    </div>

    <DataTable
      :value="convenentes"
      v-model:editingRows="convenentes"
      editMode="row"
      dataKey="id"
      :loading="loading"
      class="shadow-lg rounded-lg bg-white"
    >
      <Column field="convenente" header="Convenente" editor></Column>
      <Column field="tipo" header="Tipo" editor></Column>
      <Column field="cnpj" header="CNPJ" editor></Column>
      <Column field="processos_com_pendencia" header="Pendências" editor></Column>
      <Column field="observacao" header="Observação" editor></Column>
      <Column header="Salvar">
  <template #body="slotProps">
    <button
      @click="salvarAlteracao(slotProps.data)"
      class="bg-blue-600 text-white px-3 py-1 rounded-md hover:bg-blue-700"
    >
      💾
    </button>
  </template>
</Column>
    </DataTable>
  </div>
</template>

<style>
.p-datatable {
  font-size: 0.95rem;
}
</style>
