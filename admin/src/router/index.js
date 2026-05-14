import { createRouter, createWebHashHistory } from 'vue-router'
import ProductosView from '../views/ProductosView.vue'
import ProductoFormView from '../views/ProductoFormView.vue'
import CategoriasView from '../views/CategoriasView.vue'
import EstadisticasView from '../views/EstadisticasView.vue'

const routes = [
  { path: '/',              component: ProductosView    },
  { path: '/nuevo',         component: ProductoFormView },
  { path: '/editar/:id',    component: ProductoFormView },
  { path: '/categorias',    component: CategoriasView   },
  { path: '/estadisticas',  component: EstadisticasView }
]

export default createRouter({
  history: createWebHashHistory(),
  routes
})
