<template>
  <section class="p-4 border rounded-lg bg-white shadow">
    <h2 class="text-xl font-semibold mb-2">{{ msg }}</h2>
    <p class="text-slate-700 text-sm">
      Este es un componente de ejemplo (HelloWorld.vue).
    </p>
  </section>
</template>

<script setup lang="ts">
interface Props {
  msg: string
}

const props = defineProps<Props>()
</script>
