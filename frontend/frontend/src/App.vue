<template>
  <div class="min-h-screen bg-slate-100">
    <header class="bg-indigo-600 text-white py-4 shadow">
      <div class="max-w-4xl mx-auto px-4">
        <h1 class="text-2xl font-bold">Librería - Frontend Vue + FastAPI</h1>
        <p class="text-indigo-100 text-sm">
          Consumiendo la API de FastAPI en http://127.0.0.1:8000
        </p>
      </div>
    </header>

    <main class="max-w-4xl mx-auto px-4 py-8">
      <RouterView />
    </main>
  </div>
</template>

<script setup lang="ts">
import { RouterView } from 'vue-router'
</script>
