// Plugin de ejemplo para Element Plus
// Si no quieres usar Element Plus todavía, puedes dejar este archivo sin registrar en main.ts
import type { App } from 'vue'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'

export function registerElementPlus(app: App) {
  app.use(ElementPlus)
}
