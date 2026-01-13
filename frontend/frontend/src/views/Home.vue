<template>
  <div>
    <div
      v-if="loading"
      class="min-h-[50vh] flex items-center justify-center bg-slate-100"
    >
      <p class="text-slate-700 text-lg">Cargando datos...</p>
    </div>

    <div
      v-else-if="error"
      class="min-h-[50vh] flex items-center justify-center bg-red-50"
    >
      <p class="text-red-600 font-semibold">Error: {{ error }}</p>
    </div>

    <div v-else>
      <p v-if="books.length === 0" class="text-slate-700">
        No hay libros disponibles.
      </p>
      <div v-else class="grid gap-4 md:grid-cols-2">
        <article
          v-for="book in books"
          :key="book.id"
          class="bg-white rounded-lg shadow p-4 border border-slate-200"
        >
          <h2 class="text-lg font-semibold text-slate-900">
            {{ book.title ?? book.titulo ?? 'Sin título' }}
          </h2>
          <p v-if="book.author || book.autor" class="text-slate-600 text-sm">
            Autor: {{ book.author ?? book.autor }}
          </p>
          <p v-if="book.description || book.descripcion" class="mt-2 text-slate-700 text-sm">
            {{ book.description ?? book.descripcion }}
          </p>
        </article>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'

interface Book {
  id?: number
  title?: string
  titulo?: string
  author?: string
  autor?: string
  description?: string
  descripcion?: string
}

const books = ref<Book[]>([])
const loading = ref(true)
const error = ref<string | null>(null)

onMounted(async () => {
  try {
    const response = await fetch('http://127.0.0.1:8000/libros', {
      headers: {
        'X-API-Token': 'Qwerty1234asdf',
      },
    })
    if (!response.ok) {
      throw new Error('Error al obtener datos de la API')
    }
    const data = await response.json()
    books.value = data
  } catch (err) {
    error.value = err instanceof Error ? err.message : 'Error desconocido'
  } finally {
    loading.value = false
  }
})
</script>
