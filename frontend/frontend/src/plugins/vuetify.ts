// Plugin de ejemplo para Vuetify 3
// Solo úsalo si añades los estilos en main.ts
import type { App } from 'vue'
import { createVuetify } from 'vuetify'
import 'vuetify/styles'

const vuetify = createVuetify({})

export function registerVuetify(app: App) {
  app.use(vuetify)
}
