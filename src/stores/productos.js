import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

// ============================================================
// STORE DE PRODUCTOS - TIKTOPIA
// ============================================================
// Para anadir un producto, copia un objeto del array "productos"
// y rellena sus campos. Lee el README.md para mas info.
// ============================================================

export const useProductosStore = defineStore('productos', () => {

  // -- CATEGORIAS ----------------------------------------------
  const categorias = ref([
    {
      id: 'gadgets',
      nombre: 'Gadgets',
      slug: 'gadgets',
      emoji: '⚡',
      descripcion: 'Los gadgets mas locos que arrasan en TikTok'
    },
    {
      id: 'belleza',
      nombre: 'Belleza & Skin',
      slug: 'belleza',
      emoji: '✨',
      descripcion: 'Rutinas y productos de belleza virales'
    },
    {
      id: 'hogar',
      nombre: 'Hogar',
      slug: 'hogar',
      emoji: '🏠',
      descripcion: 'Organizacion y decoracion que se vuelven virales'
    },
    {
      id: 'fitness',
      nombre: 'Fitness',
      slug: 'fitness',
      emoji: '💪',
      descripcion: 'Entrena como los influencers de TikTok'
    },
    {
      id: 'cocina',
      nombre: 'Cocina',
      slug: 'cocina',
      emoji: '🍳',
      descripcion: 'Gadgets de cocina que vuelven locos a todos'
    },
    {
      id: 'mascotas',
      nombre: 'Mascotas',
      slug: 'mascotas',
      emoji: '🐾',
      descripcion: 'Los productos pet mas virales de internet'
    }
  ])

  // -- PRODUCTOS -----------------------------------------------
  // Campos de cada producto:
  //   id            Numero unico (nunca repetir)
  //   nombre        Nombre del producto
  //   slug          URL amigable (sin espacios, solo guiones)
  //   categoria     ID de la categoria (debe existir arriba)
  //   precio        Precio en euros (numero)
  //   precioAntes   Precio tachado (numero o null)
  //   imagen        URL imagen principal
  //   imagenes      Array de URLs para la galeria
  //   descripcion   Texto corto para la card
  //   descripcionLarga  HTML para la pagina de detalle
  //   afiliado      URL de afiliado Amazon con tu tag
  //   tienda        Nombre de la tienda
  //   viralScore    1 al 100
  //   badges        Array: "viral","nuevo","oferta","top","agotado"
  //   tiktokUrl     URL video TikTok o null
  //   likes         String ej: "2.3M"
  //   destacado     true = aparece en Hero
  //   activo        false = oculto sin borrar
  //   tags          Array palabras clave para busqueda

  const productos = ref([
    // --- GADGETS ---
    {
      id: 1,
      nombre: 'Lampara LED Lunar 3D',
      slug: 'lampara-led-lunar-3d',
      categoria: 'gadgets',
      precio: 22.99,
      precioAntes: 39.99,
      imagen: 'https://m.media-amazon.com/images/I/51aczlbzhoL._AC_SX342_SY445_QL70_ML2_.jpg',
      imagenes: [
        'https://m.media-amazon.com/images/I/51aczlbzhoL._AC_SX342_SY445_QL70_ML2_.jpg',
        'https://m.media-amazon.com/images/I/51j2jAs9E7L._AC_.jpg',
        'https://m.media-amazon.com/images/I/61S3oqOONrL._AC_SL1200_.jpg'
      ],
      descripcion: 'La lampara luna que arrasa en TikTok. Luz calida o fria, recargable USB, 16 colores.',
      descripcionLarga: '<p>La <strong>Lampara LED Lunar 3D</strong> es el producto de decoracion mas viral de los ultimos meses en TikTok, con mas de 50 millones de reproducciones acumuladas.</p><h3>Por que la quiere todo el mundo?</h3><p>Su diseno impresionante simula perfectamente la superficie de la luna con tecnologia de impresion 3D. Tiene 16 colores diferentes y 3 modos de brillo controlados con solo tocar la base.</p><ul><li>16 colores LED ajustables</li><li>Bateria recargable USB-C (dura hasta 8h)</li><li>Control tactil en la base</li><li>Diametro 15cm - ideal para mesita de noche</li><li>Perfecta como regalo</li></ul><p>Mas de 15.000 valoraciones en Amazon con una media de 4.6 estrellas.</p>',
      afiliado: 'https://amzn.to/4ddjrA4',
      tienda: 'Amazon',
      viralScore: 97,
      badges: ['viral', 'oferta'],
      tiktokUrl: null,
      likes: '52.3M',
      destacado: true,
      activo: true,
      tags: ['lampara', 'luna', 'led', 'decoracion', 'regalo', 'dormitorio']
    },
    {
      id: 2,
      nombre: 'Mini Proyector Portatil',
      slug: 'mini-proyector-portatil',
      categoria: 'gadgets',
      precio: 69.99,
      precioAntes: 129.99,
      imagen: 'https://m.media-amazon.com/images/I/71b2SCLu8+L._AC_SL1500_.jpg',
      imagenes: [
        'https://m.media-amazon.com/images/I/71b2SCLu8+L._AC_SL1500_.jpg',
        'https://m.media-amazon.com/images/I/61UqUc+FESL._AC_SL1000_.jpg',
        'https://m.media-amazon.com/images/I/61FUEPHbLXL._AC_SL1280_.jpg'
      ],
      descripcion: 'Proyector de bolsillo WiFi. Proyecta hasta 120 pulgadas en cualquier pared. Viral en millones de videos.',
      descripcionLarga: '<p>El <strong>Mini Proyector Portatil</strong> ha conquistado TikTok con videos de habitaciones transformadas en cines en cuestion de segundos.</p><h3>Caracteristicas principales</h3><ul><li>Proyeccion hasta 120 pulgadas</li><li>WiFi integrado - conecta Netflix, YouTube directo</li><li>Bateria 5000mAh (3h de pelicula sin cable)</li><li>Compatible con iOS y Android</li><li>Altavoz integrado estereo</li><li>Resolucion 1080p Full HD</li></ul><p>Perfecto para noches de pelicula, viajes o sorprender en una fiesta.</p>',
      afiliado: 'https://amzn.to/4d0ssh2',
      tienda: 'Amazon',
      viralScore: 94,
      badges: ['viral', 'top'],
      tiktokUrl: null,
      likes: '38.1M',
      destacado: true,
      activo: true,
      tags: ['proyector', 'cine', 'pelicula', 'portatil', 'wifi']
    },

    // --- BELLEZA ---
    {
      id: 3,
      nombre: 'Masajeador Facial Roller de Cuarzo Rosa',
      slug: 'masajeador-facial-roller-cuarzo',
      categoria: 'belleza',
      precio: 23.99,
      precioAntes: null,
      imagen: 'https://m.media-amazon.com/images/I/711QANZN8IL._AC_SL1500_.jpg',
      imagenes: [
        'https://m.media-amazon.com/images/I/711QANZN8IL._AC_SL1500_.jpg',
        'https://m.media-amazon.com/images/I/71eaCo52PRL._AC_SL1500_.jpg',
        'https://m.media-amazon.com/images/I/71OWS+2ekfL._AC_SL1500_.jpg'
      ],
      descripcion: 'El roller de cuarzo rosa viral de TikTok. Reduce puffiness, mejora circulacion y da efecto glow.',
      descripcionLarga: '<p>El <strong>Roller de Cuarzo Rosa</strong> se convirtio en el producto de skincare mas buscado tras arrasar en TikTok con el trend "glass skin".</p><h3>Beneficios demostrados</h3><ul><li>Reduce la inflamacion facial (puffiness)</li><li>Mejora la circulacion sanguinea</li><li>Potencia la absorcion de serums y cremas</li><li>Efecto drenante linfatico</li><li>Piedra natural de cuarzo rosa autentico</li><li>Doble cabezal: grande para mejillas, pequeno para contorno de ojos</li></ul><p>Usalo frio (guardalo en nevera 10 min) para maximo efecto deshinchante.</p>',
      afiliado: 'https://amzn.to/4nq4XBJ',
      tienda: 'Amazon',
      viralScore: 91,
      badges: ['viral', 'nuevo'],
      tiktokUrl: null,
      likes: '29.7M',
      destacado: false,
      activo: true,
      tags: ['belleza', 'skincare', 'roller', 'cuarzo', 'masaje', 'facial']
    },
    {
      id: 4,
      nombre: 'Suero Vitamina C con Acido Hialuronico',
      slug: 'suero-vitamina-c-20',
      categoria: 'belleza',
      precio: 16.95,
      precioAntes: 29.95,
      imagen: 'https://m.media-amazon.com/images/I/61uBcXPtUNL._AC_SL1500_.jpg',
      imagenes: [
        'https://m.media-amazon.com/images/I/61uBcXPtUNL._AC_SL1500_.jpg',
        'https://m.media-amazon.com/images/I/71QGUD3t8EL._AC_SL1500_.jpg',
        'https://m.media-amazon.com/images/I/71n7rsNJYLL._AC_SL1500_.jpg'
      ],
      descripcion: 'El serum mas recomendado en TikTok. Ilumina, unifica el tono y reduce manchas en 4 semanas.',
      descripcionLarga: '<p>El <strong>Serum de Vitamina C al 20%</strong> es el producto mas recomendado por dermatologos y creadores de contenido de skincare en TikTok.</p><h3>Que hace exactamente?</h3><ul><li>Ilumina el tono de la piel en 2 semanas</li><li>Reduce manchas oscuras y hiperpigmentacion</li><li>Antioxidante - protege contra radicales libres</li><li>Estimula la produccion de colageno</li><li>Con acido hialuronico y vitamina E</li><li>Apto para todo tipo de piel, incluso sensible</li></ul><p>Aplica 2-3 gotas cada manana antes del protector solar. Resultados visibles en 4 semanas.</p>',
      afiliado: 'https://amzn.to/4trhdmM',
      tienda: 'Amazon',
      viralScore: 89,
      badges: ['oferta', 'top'],
      tiktokUrl: null,
      likes: '21.4M',
      destacado: false,
      activo: true,
      tags: ['vitamina c', 'serum', 'manchas', 'iluminador', 'skincare']
    },

    // --- HOGAR ---
    {
      id: 5,
      nombre: 'Organizador de Cables Magnetico',
      slug: 'organizador-cables-magnetico',
      categoria: 'hogar',
      precio: 10.99,
      precioAntes: null,
      imagen: 'https://m.media-amazon.com/images/I/71z427f7WYL._SL1500_.jpg',
      imagenes: [
        'https://m.media-amazon.com/images/I/71z427f7WYL._SL1500_.jpg',
        'https://m.media-amazon.com/images/I/61-KMG9-hrL._SL1500_.jpg',
        'https://m.media-amazon.com/images/I/71phR2BWozL._SL1500_.jpg'
      ],
      descripcion: 'Di adios al caos de cables. El organizador magnetico viral que esta en todos los desk setup de TikTok.',
      descripcionLarga: '<p>Los videos de "desk setup" con este <strong>Organizador de Cables Magnetico</strong> acumulan millones de reproducciones. Y no es para menos: transforma cualquier escritorio en segundos.</p><h3>Por que lo necesitas</h3><ul><li>Adhesivo 3M - se pega a cualquier superficie sin danar</li><li>Material silicona flexible</li><li>Compatible con cables de hasta 8mm de diametro</li><li>Pack de 6 unidades - organiza todos tus dispositivos</li><li>Disponible en negro y blanco</li></ul><p>Compatible con cables USB-C, Lightning, HDMI, auriculares y mas.</p>',
      afiliado: 'https://amzn.to/48XUGGS',
      tienda: 'Amazon',
      viralScore: 85,
      badges: ['viral'],
      tiktokUrl: null,
      likes: '18.2M',
      destacado: false,
      activo: true,
      tags: ['organizador', 'cables', 'escritorio', 'orden', 'setup']
    },
    {
      id: 6,
      nombre: 'Humidificador Nube LED RGB',
      slug: 'humidificador-nube-led-rgb',
      categoria: 'hogar',
      precio: 19.99,
      precioAntes: 30.99,
      imagen: 'https://m.media-amazon.com/images/I/71+x4IGnePL._AC_SL1500_.jpg',
      imagenes: [
        'https://m.media-amazon.com/images/I/71+x4IGnePL._AC_SL1500_.jpg',
        'https://m.media-amazon.com/images/I/51UMMGRT48L._AC_SL1500_.jpg',
        'https://m.media-amazon.com/images/I/71DFiqoTIkL._AC_SL1500_.jpg'
      ],
      descripcion: 'El humidificador con forma de nube que cambia de color. El mas visto en TikTok room aesthetic.',
      descripcionLarga: '<p>El <strong>Humidificador Nube LED RGB</strong> es la estrella de los videos de "room aesthetic" y "cozy room" en TikTok. Combina funcionalidad con una estetica increible.</p><h3>Caracteristicas</h3><ul><li>Forma de nube con LEDs RGB de 7 colores</li><li>Efecto de lluvia con sonido relajante opcional</li><li>Humidificador ultrasonico silencioso</li><li>Deposito 300ml - dura hasta 6 horas</li><li>Apagado automatico sin agua</li><li>Mando a distancia incluido</li></ul>',
      afiliado: 'https://amzn.to/3Pho1VR',
      tienda: 'Amazon',
      viralScore: 92,
      badges: ['viral', 'oferta'],
      tiktokUrl: null,
      likes: '44.8M',
      destacado: true,
      activo: true,
      tags: ['humidificador', 'nube', 'led', 'decoracion', 'ambiente', 'habitacion']
    },

    // --- FITNESS ---
    {
      id: 7,
      nombre: 'Banda Elastica Resistencia Set 5',
      slug: 'banda-elastica-resistencia-set',
      categoria: 'fitness',
      precio: 49.99,
      precioAntes: 59.99,
      imagen: 'https://m.media-amazon.com/images/I/91cF+GNwv2L._AC_SX679_.jpg',
      imagenes: [
        'https://m.media-amazon.com/images/I/91cF+GNwv2L._AC_SX679_.jpg',
        'https://m.media-amazon.com/images/I/81Qg6OySyML._AC_SX679_.jpg',
        'https://m.media-amazon.com/images/I/812X-d9TQ9L._AC_SX679_.jpg'
      ],
      descripcion: 'El set de bandas elasticas viral del workout en casa. 5 niveles de resistencia, incluye bolsa.',
      descripcionLarga: '<p>Las <strong>Bandas Elasticas de Resistencia</strong> son protagonistas de millones de videos de workout en TikTok. Sin gym, sin excusas.</p><h3>El set incluye</h3><ul><li>5 bandas de diferentes resistencias (10-50kg)</li><li>Material latex natural premium - no se rompen</li><li>2 asas acolchadas + 2 tobilleras + ancla de puerta</li><li>Guia de ejercicios PDF descargable</li><li>Bolsa de transporte incluida</li><li>Sustituye pesos, poleas y maquinas del gym</li></ul><p>Ideal para gluteos, espalda, biceps, triceps y ejercicios de movilidad.</p>',
      afiliado: 'https://amzn.to/49JJWfp',
      tienda: 'Amazon',
      viralScore: 88,
      badges: ['top'],
      tiktokUrl: null,
      likes: '33.5M',
      destacado: false,
      activo: true,
      tags: ['fitness', 'bandas', 'gym', 'casa', 'workout', 'elasticas']
    },

    // --- COCINA ---
    {
      id: 8,
      nombre: 'Prensa para Ajos Profesional',
      slug: 'prensa-ajos-profesional',
      categoria: 'cocina',
      precio: 19.99,
      precioAntes: null,
      imagen: 'https://m.media-amazon.com/images/I/71FuM6gnKBL._AC_SL1500_.jpg',
      imagenes: [
        'https://m.media-amazon.com/images/I/71FuM6gnKBL._AC_SL1500_.jpg',
        'https://m.media-amazon.com/images/I/7126e1v3J-L._AC_SL1500_.jpg'
      ],
      descripcion: 'La prensa de ajos que rompio TikTok con millones de videos de cocina. Sin pelar, sin manchar.',
      descripcionLarga: '<p>La <strong>Prensa para Ajos Profesional</strong> se convirtio en viral cuando miles de creadores de recetas en TikTok mostraron que puedes prensar ajo SIN pelarlo.</p><h3>Por que es diferente</h3><ul><li>Funciona sin pelar el ajo - la piel queda dentro</li><li>Acero inoxidable 18/8 - apto lavavajillas</li><li>Mango ergonomico antideslizante</li><li>Limpiador integrado incluido</li><li>Tambien funciona con jengibre y nueces</li></ul>',
      afiliado: 'https://amzn.to/4fa6iu8',
      tienda: 'Amazon',
      viralScore: 83,
      badges: ['viral'],
      tiktokUrl: null,
      likes: '15.9M',
      destacado: false,
      activo: true,
      tags: ['cocina', 'ajo', 'prensa', 'gadget cocina', 'recetas']
    },
    {
      id: 9,
      nombre: 'Freidora de Aire 5.5L Smart',
      slug: 'freidora-aire-55l-smart',
      categoria: 'cocina',
      precio: 89.99,
      precioAntes: 109.99,
      imagen: 'https://m.media-amazon.com/images/I/51i53LeSIvL._AC_SL1024_.jpg',
      imagenes: [
        'https://m.media-amazon.com/images/I/51i53LeSIvL._AC_SL1024_.jpg',
        'https://m.media-amazon.com/images/I/71mLqyDQ0JL._AC_SL1500_.jpg',
        'https://m.media-amazon.com/images/I/81sVJ0yGOoL._AC_SL1500_.jpg',
        'https://m.media-amazon.com/images/I/71fqgrGBpkL._AC_SL1500_.jpg'
      ],
      descripcion: 'La air fryer que domina TikTok. 100+ recetas virales. Sin aceite, crujiente y delicioso.',
      descripcionLarga: '<p>La <strong>Freidora de Aire 5.5L Smart</strong> es sin duda el electrodomestico mas viral de los ultimos 3 anos en TikTok, con el hashtag #airfryer acumulando mas de 15 mil millones de visualizaciones.</p><h3>Caracteristicas</h3><ul><li>Capacidad 5.5L - ideal para familias de hasta 5 personas</li><li>8 programas preconfigurados</li><li>Pantalla digital tactil</li><li>Temperatura ajustable 80 a 200 grados</li><li>Temporizador hasta 60 minutos</li><li>Cesta antiadherente apta lavavajillas</li><li>Hasta un 80% menos de grasa que la fritura tradicional</li></ul>',
      afiliado: 'https://amzn.to/42saLRy',
      tienda: 'Amazon',
      viralScore: 99,
      badges: ['viral', 'top', 'oferta'],
      tiktokUrl: null,
      likes: '71.2M',
      destacado: true,
      activo: true,
      tags: ['freidora', 'air fryer', 'cocina', 'sin aceite', 'saludable']
    },

    // --- MASCOTAS ---
    {
      id: 10,
      nombre: 'Fuente Bebedero Gatos Silenciosa',
      slug: 'fuente-bebedero-gatos-silenciosa',
      categoria: 'mascotas',
      precio: 39.99,
      precioAntes: 49.99,
      imagen: 'https://m.media-amazon.com/images/I/712TyjKj6XL._AC_SL1500_.jpg',
      imagenes: [
        'https://m.media-amazon.com/images/I/712TyjKj6XL._AC_SL1500_.jpg',
        'https://m.media-amazon.com/images/I/71pCOvugBBL._AC_SL1500_.jpg'
      ],
      descripcion: 'La fuente de agua para gatos mas viral de TikTok. Silenciosa, con filtro, agua siempre fresca.',
      descripcionLarga: '<p>Los videos de gatos bebiendo en la <strong>Fuente Bebedero Silenciosa</strong> llevan meses rompiendo TikTok. Millones de gatos (y sus duenos) la adoran.</p><h3>Por que los gatos beben mas con ella?</h3><p>Los gatos instintivamente prefieren el agua en movimiento porque en la naturaleza el agua corriente es mas segura. Esta fuente simula ese flujo natural, animando a tu gato a hidratarse mas.</p><ul><li>Capacidad 2.5L - recarga cada varios dias</li><li>Motor ultra silencioso (menos de 30dB)</li><li>Triple filtracion: carbon activado + algodon + esponja</li><li>LED suave nocturno</li><li>Apta lavavajillas (excepto bomba)</li><li>Compatible con gatos y perros pequenos</li></ul>',
      afiliado: 'https://amzn.to/4u81Q3R',
      tienda: 'Amazon',
      viralScore: 90,
      badges: ['viral', 'oferta'],
      tiktokUrl: null,
      likes: '26.3M',
      destacado: false,
      activo: true,
      tags: ['gatos', 'mascotas', 'fuente', 'agua', 'bebedero']
    }
  ])

  // -- FILTROS ACTIVOS -----------------------------------------
  const filtroCategoria = ref(null)
  const filtroBadge = ref(null)
  const busqueda = ref('')
  const ordenPor = ref('viralScore') // viralScore | precio-asc | precio-desc | nombre

  // -- GETTERS -------------------------------------------------
  const productosActivos = computed(() =>
    productos.value.filter(p => p.activo)
  )

  const productosDestacados = computed(() =>
    productosActivos.value.filter(p => p.destacado)
  )

  const productosFiltrados = computed(() => {
    let lista = productosActivos.value

    if (filtroCategoria.value) {
      lista = lista.filter(p => p.categoria === filtroCategoria.value)
    }

    if (filtroBadge.value) {
      lista = lista.filter(p => p.badges.includes(filtroBadge.value))
    }

    if (busqueda.value.trim()) {
      const q = busqueda.value.toLowerCase()
      lista = lista.filter(p =>
        p.nombre.toLowerCase().includes(q) ||
        p.descripcion.toLowerCase().includes(q) ||
        p.tags.some(t => t.toLowerCase().includes(q))
      )
    }

    return [...lista].sort((a, b) => {
      if (ordenPor.value === 'viralScore') return b.viralScore - a.viralScore
      if (ordenPor.value === 'precio-asc') return a.precio - b.precio
      if (ordenPor.value === 'precio-desc') return b.precio - a.precio
      if (ordenPor.value === 'nombre') return a.nombre.localeCompare(b.nombre)
      return 0
    })
  })

  const productosPorCategoria = computed(() => {
    const agrupados = {}
    categorias.value.forEach(cat => {
      agrupados[cat.id] = productosActivos.value.filter(p => p.categoria === cat.id)
    })
    return agrupados
  })

  // -- ACCIONES ------------------------------------------------
  function getProductoPorSlug(slug) {
    return productosActivos.value.find(p => p.slug === slug) || null
  }

  function getCategoriaPorSlug(slug) {
    return categorias.value.find(c => c.slug === slug) || null
  }

  function getProductosPorCategoria(categoriaId) {
    return productosActivos.value.filter(p => p.categoria === categoriaId)
  }

  function setFiltroCategoria(cat) {
    filtroCategoria.value = cat
  }

  function setFiltroBadge(badge) {
    filtroBadge.value = badge
  }

  function setBusqueda(texto) {
    busqueda.value = texto
  }

  function setOrdenPor(orden) {
    ordenPor.value = orden
  }

  function resetFiltros() {
    filtroCategoria.value = null
    filtroBadge.value = null
    busqueda.value = ''
    ordenPor.value = 'viralScore'
  }

  return {
    productos,
    categorias,
    filtroCategoria,
    filtroBadge,
    busqueda,
    ordenPor,
    productosActivos,
    productosDestacados,
    productosFiltrados,
    productosPorCategoria,
    getProductoPorSlug,
    getCategoriaPorSlug,
    getProductosPorCategoria,
    setFiltroCategoria,
    setFiltroBadge,
    setBusqueda,
    setOrdenPor,
    resetFiltros
  }
})
