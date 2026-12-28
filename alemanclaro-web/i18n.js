/* Multilingual dictionary & Cloudflare region detection for alemanclaro.online */
(function () {
  const LANG_KEY = 'alemanclaro_lang_v1';
  const SUPPORTED = new Set(['es', 'en', 'de']);
  const DACH_COUNTRIES = new Set(['DE', 'AT', 'CH', 'LI']);
  const HISPANIC_COUNTRIES = new Set([
    'ES', 'MX', 'PE', 'AR', 'CO', 'CL', 'EC', 'VE', 'BO', 'PY', 'UY',
    'CR', 'PA', 'GT', 'HN', 'SV', 'NI', 'DO', 'CU', 'PR', 'GQ'
  ]);

  const UI = {
    es: {
      meta: {
        title: 'alemanclaro.online — Alemán claro para hispanohablantes (A1–B1)',
        description: 'Plataforma gratuita para aprender alemán de A1 a B1 sin registros ni relleno. Diccionario didáctico, artículos por color, declinaciones visuales y práctica directa.'
      },
      nav: {
        contrasts: 'Contrastes',
        prefixes: 'Prefijos',
        dictionary: 'Diccionario',
        grammar: 'Gramática',
        flashcards: 'Flashcards',
        guides: 'Guías',
        reviewPrefix: 'Mi repaso',
        openMenu: 'Abrir menú',
        themeLight: 'Cambiar a modo claro',
        themeDark: 'Cambiar a modo oscuro',
        langGroupLabel: 'Seleccionar idioma de la interfaz',
        regionDetected: 'Región detectada',
        regionAuto: 'Automático',
        regionManual: 'Manual'
      },
      hero: {
        eyebrow: 'Alemán A1 – B1 · Sin cuentas ni suscripciones',
        h1Start: 'Alemán claro,',
        h1Highlight: 'directo al grano',
        h1End: 'y sin rodeos.',
        lead: 'Si alguna vez te quedaste en blanco dudando entre der, die o das en el súper o en una cita médica, esta web es para ti. Busca sin preocuparte por tildes ni diéresis y practica en segundos.',
        searchPlaceholder: 'Busca palabra (anrufen, mesa, uber)...',
        searchAria: 'Buscar palabra en alemán o español',
        searchBtn: 'Buscar',
        quickLabel: 'Prueba rápida:',
        legendDer: 'masculino',
        legendDie: 'femenino / plural',
        legendDas: 'neutro',
        nounTag: 'Sustantivo',
        listen: 'Escuchar',
        listenAria: 'Escuchar pronunciación en alemán',
        flipHint: '¿Cuál es su artículo? Haz clic para voltear',
        quizPrompt: 'Elige el artículo:',
        prev: 'Anterior',
        flip: 'Voltear tarjeta',
        next: 'Siguiente',
        feedbackCorrect: 'Correcto: ',
        feedbackWrongPrefix: 'No es {guess}; es '
      },
      contrasts: {
        eyebrow: 'Errores típicos al hablar',
        title: 'Palabras que en español suenan igual, pero en alemán cambian todo',
        sub: 'Cuatro mapas visuales para dejar de traducir palabra por palabra. Pulsa cualquier verbo para abrir su ficha completa.',
        map1Tag: 'Mapa 1',
        map1Title: '“Saber / Conocer”',
        map1R1: 'Datos / hechos',
        map1R2: 'Personas / lugares',
        map1R3: 'Habilidad aprendida',
        map2Tag: 'Mapa 2',
        map2Title: '“Poner vs. Estar ubicado”',
        map2R1: 'Movimiento (¿a dónde?)',
        map2R1Ex: 'sobre la mesa (horizontal / vertical)',
        map2R2: 'Reposo (¿dónde está?)',
        map2R2Ex: 'sobre la mesa (ya colocado)',
        map3Tag: 'Mapa 3',
        map3Title: '“Venir / Llegar / Recibir”',
        map3R1: 'Venir / origen',
        map3R2: 'Llegar a destino',
        map3R3: 'Recibir (falso amigo)',
        map4Tag: 'Mapa 4',
        map4Title: '“Vivir y Alquilar”',
        map4R1: 'Domicilio vs. vida',
        map4R2: 'Inquilino vs. dueño'
      },
      prefixes: {
        eyebrow: 'Un verbo, varios sentidos',
        title: 'Cómo un prefijo cambia por completo la acción',
        sub: 'En alemán no hace falta memorizar mil verbos sueltos: entiendes la raíz y ves qué aporta an-, aus-, ein-, mit-, um-, be- o ver-.',
        rootPrefix: 'Verbo raíz: ',
        viewCard: 'Ver ficha de "{root}"',
        rootTag: ' (raíz)',
        viewConj: 'Ver conjugación →',
        hear: 'Oír',
        hearAria: 'Escuchar {word}'
      },
      dict: {
        eyebrow: '16,725 palabras a mano',
        title: 'Diccionario práctico por nivel, tema y repaso',
        sub: 'Filtra lo que necesitas hoy, oculta los significados para ponerte a prueba y guarda tus dudas en tu lista personal.',
        placeholder: 'Buscar alemán o español...',
        hideMeanings: 'Ocultar significados',
        showMeanings: 'Mostrar significados',
        clearFilters: 'Limpiar filtros',
        lblLevel: 'Nivel',
        lblPos: 'Categoría',
        lblTopic: 'Tema',
        lblRegister: 'Registro',
        lblState: 'Estado',
        lblVoice: 'Voz alemana',
        optAllM: 'Todos',
        optAllF: 'Todas',
        optA1: 'A1 (Esenciales)',
        optA2: 'A2 (Esenciales)',
        optB1: 'B1 (Verbos clave)',
        optB2: 'B2 (Avanzado)',
        optC1: 'C1 (Técnico)',
        optNoun: 'Sustantivos',
        optVerb: 'Verbos',
        optAdj: 'Adjetivos',
        optOther: 'Conectores / Otros',
        topicDaily: 'Vida diaria',
        topicWork: 'Trabajo',
        topicTravel: 'Viajes',
        topicHousing: 'Vivienda',
        topicFood: 'Comida',
        topicHealth: 'Salud',
        topicStudy: 'Estudio',
        regStandard: 'Estándar',
        regFormal: 'Formal',
        regColloquial: 'Coloquial',
        stSaved: 'Guardadas / Repaso',
        stMastered: 'Dominadas',
        stNew: 'Nuevas (sin marcar)',
        voiceAutoDefault: 'Automática (de-DE)',
        voiceBrowserStd: 'Estándar del navegador (de-DE)',
        loading: 'Cargando palabras...',
        searching: 'Buscando en todo el diccionario (16,725 lemas)...',
        globalLabel: 'Búsqueda global "{q}"',
        filteredLabel: 'Filtros activos (vocabulario A1–C1)',
        letterLabel: 'Letra {letter}',
        loadError: 'No se pudo cargar el fragmento del diccionario.',
        emptyResult: '{mode}: 0 coincidencias con los filtros actuales.',
        showingResult: '{mode}: mostrando {shown} de {total} palabras. Haz clic en cualquier tarjeta para abrir su ficha completa.',
        showMore: 'Mostrar más resultados',
        posVerb: 'Verbo',
        posNoun: 'Sust.',
        posAdj: 'Adj.',
        posWord: 'Palabra',
        removeReview: 'Quitar de repaso',
        saveReview: 'Guardar para repaso',
        noTranslation: 'Sin traducción registrada',
        revealMeaning: 'Pulsa para revelar significado',
        sepTag: 'Separable',
        insepTag: 'Inseparable',
        auxPerfekt: 'Auxiliar (Perfekt): ',
        pluralPrefix: 'Plural: ',
        hintVerb: 'Ver conjugación y casos',
        hintNoun: 'Ver declinación',
        hintOther: 'Ver detalle',
        toCard: 'A tarjeta',
        meaningTag: ''
      },
      modal: {
        close: 'Cerrar',
        stateNew: 'Nueva',
        stateSaved: 'En repaso',
        stateMastered: 'Dominada',
        levelPrefix: 'Nivel {lvl}',
        vocabBadge: 'Vocabulario',
        sensesTitle: 'Acepciones',
        collocationsTitle: 'Colocaciones y familia léxica',
        usageNote: 'Nota de uso: ',
        rootDynTitle: 'Raíz y dinámica del verbo',
        sepPrefixNote: '(prefijo separable)',
        insepPrefixNote: '(prefijo inseparable)',
        rootVerbNote: 'verbo principal',
        rootFallback: 'raíz',
        finalVerbNote: '(verbo final)',
        mainVerbPrefix: 'Verbo principal: ',
        caseTitle: 'Caso gramatical que exige',
        conjTitle: 'Conjugación',
        selectTense: 'Seleccionar tiempo verbal',
        tensePrs: 'Präsens (Presente)',
        tensePrt: 'Präteritum (Imperfecto)',
        tensePrf: 'Perfekt (Pasado hablado)',
        personCol: 'Persona',
        exampleCol: 'Ejemplo',
        contextExTitle: 'Ejemplo en contexto',
        nounDeclTitle: 'Declinación del artículo con este sustantivo',
        caseCol: 'Caso',
        singCol: 'Singular',
        plurCol: 'Plural',
        shortExCol: 'Ejemplo breve',
        nomDesc: 'Nominativo (sujeto)',
        akkDesc: 'Acusativo (obj. directo)',
        datDesc: 'Dativo (obj. indirecto)',
        genDesc: 'Genitivo (posesión)',
        practiceNounBtn: 'Practicar este sustantivo en tarjeta',
        antonymTitle: 'Contrario / Antónimo',
        formsTitle: 'Formas registradas'
      },
      why: {
        eyebrow: 'Cómo está pensado',
        title: 'Menos teoría suelta, más memoria visual',
        sub: 'Tres reglas prácticas para no olvidar al día siguiente lo que estudias hoy.',
        c1Title: 'Cada género con su color',
        c1Desc: 'Memorizar Tisch sin saber si es der, die o das te hace dudar al hablar. Aquí asocias azul (der), rojo (die) y verde (das) desde el primer minuto.',
        c2Title: 'Acusativo azul, Dativo rojo',
        c2Desc: 'Sin definiciones largas de libro de texto. Ves qué caso exige cada verbo directamente dentro de una frase real de uso diario.',
        c3Title: 'Abres y estudias, sin registros',
        c3Desc: 'Sin formularios ni contraseñas. Tu lista de repaso y tus aciertos se quedan guardados en tu propio dispositivo.'
      },
      practice: {
        eyebrow: 'Práctica activa',
        title: 'Módulo de artículos y vocabulario',
        sub: 'Filtra por nivel, evalúa tu memoria y guarda tu progreso localmente en este dispositivo.',
        all: 'Todos',
        scoreLabel: 'Aciertos en sesión:',
        chooseArticleAria: 'Elegir artículo para {word}',
        correctPrefix: 'Correcto: ',
        wrongPrefix: 'Es '
      },
      grammar: {
        eyebrow: 'Referencia rápida',
        title: 'Declinación de artículos definidos',
        sub: 'El mapa esencial que usarás en A1, A2 y B1. Observa cómo solo cambian unas pocas casillas clave.',
        colCase: 'Caso',
        colFunc: 'Función en la oración',
        colMasc: 'Masculino (der)',
        colFem: 'Femenino (die)',
        colNeut: 'Neutro (das)',
        colPlur: 'Plural (die)',
        nom: 'Nominativo',
        nomFn: 'Sujeto (quién hace la acción)',
        akk: 'Acusativo',
        akkFn: 'Objeto directo (qué / a quién)',
        dat: 'Dativo',
        datFn: 'Objeto indirecto (a / para quién)',
        gen: 'Genitivo',
        genFn: 'Posesión o pertenencia (de quién)',
        vTitle: 'Tiempos verbales principales',
        vSub: 'Cómo cambian los verbos según el tiempo: presente habitual (Präsens), pasado escrito o de verbos clave (Präteritum) y pasado hablado (Perfekt con haben o sein).',
        vColType: 'Tipo de verbo',
        vColInf: 'Infinitivo',
        vColPrs: 'Präsens (ich · du · er/sie)',
        vColPrt: 'Präteritum',
        vColPrf: 'Perfekt (aux + Partizip II)',
        vReg: 'Regular',
        vIrreg: 'Irregular (cambio vocálico)',
        vSep: 'Separable + movimiento',
        vState: 'Verbo de estado',
        vMake: '(hacer)',
        vRead: '(leer)',
        vGetUp: '(levantarse)',
        vBe: '(ser / estar)'
      },
      guides: {
        eyebrow: 'Ruta por niveles · A1 a B1',
        title: 'Qué vas a dominar en cada etapa',
        sub: 'Tres bloques ordenados para pasar de pedir un café y hacer trámites básicos a desenvolverte en el trabajo.',
        a1Badge: 'Nivel A1',
        a1Meta: '12 guías · 400 términos',
        a1Title: 'Defenderte en el día a día',
        a1Desc: 'Pronunciación, verbo en segunda posición, artículos cotidianos, compras, citas médicas y trámites iniciales.',
        a1L1: 'Presente y verbos separables',
        a1L2: 'Acusativo con haben y brauchen',
        a1L3: 'Frases clave para empezar desde cero',
        a2Badge: 'Nivel A2',
        a2Meta: '14 guías · 200 términos',
        a2Title: 'Conversación real y pasado',
        a2Desc: 'Contar lo que hiciste ayer con naturalidad, explicar motivos y entender situaciones en la oficina o buscando piso.',
        a2L1: 'Perfekt hablado y Präteritum clave',
        a2L2: 'Preposiciones con dativo y acusativo',
        a2L3: 'Oraciones con weil, dass y wenn',
        b1Badge: 'Nivel B1',
        b1Meta: '16 guías · en preparación',
        b1Title: 'Soltura y examen oficial',
        b1Desc: 'Argumentar opiniones, redactar correos formales y dominar las estructuras que evalúan los exámenes Goethe y telc B1.',
        b1L1: 'Oraciones de relativo y voz pasiva',
        b1L2: 'Konjunktiv II para cortesía e hipótesis',
        b1L3: 'Plantillas de correos y conectores',
        showcaseEyebrow: 'Proyecto autodidacta y abierto',
        showcaseTitle: 'Hecho para estudiar sin distracciones y mejorar entre todos',
        showcaseDesc: 'Cada bloque visual de alemanclaro.online sigue el mismo código de colores para que tu memoria asocie género y caso al instante. Además, el proyecto es abierto en GitHub para que otros estudiantes puedan proponer ejemplos o corregir detalles.',
        showcaseBtnDict: 'Explorar diccionario',
        showcaseBtnRepo: 'Ver código en GitHub'
      },
      support: {
        eyebrow: 'Gratis en la web · Kits de pago único',
        title: 'La web es gratuita siempre. Si lo quieres en papel o sin conexión, elige un kit.',
        desc: 'Todo el diccionario (16,725 palabras), los mapas mentales, las tablas, el audio y tu lista de repaso son gratis en el navegador. Los kits financiables de 2 € y 10 € mantienen el proyecto sin anuncios ni suscripciones.',
        liFree: 'Gratis (0 €): web completa online + lista personal en tu dispositivo.',
        liOnce: 'Pago único: descargas una vez y es tuyo para siempre.',
        o1Title: 'Chuleta Rápida A1–A2 + Mazos Anki',
        o1Desc: 'Para empezar hoy por menos de lo que cuesta un café: PDF de bolsillo (artículos por color, Acusativo vs. Dativo y 50 verbos clave) + archivo Anki/CSV con las 400 palabras A1.',
        o1Btn: 'Descargar pack · 2 €',
        o2Title: 'Kit Completo Offline A1–B1',
        o2Desc: 'Cuaderno completo en PDF imprimible + web HTML 100 % offline (para estudiar en el tren o sin cobertura), los 604 términos A1–A2, 172 verbos conjugados, mazos Anki completos y plantillas de correos en Alemania.',
        o2Btn: 'Obtener kit completo · 10 €'
      },
      footer: {
        tagline: 'Alemán práctico para hispanohablantes · A1 a B1',
        kits: 'Kits offline'
      },
      ads: {
        label: 'Publicidad',
        leftAria: 'Espacio publicitario lateral izquierdo',
        rightAria: 'Espacio publicitario lateral derecho',
        mobileAria: 'Espacio publicitario adaptado a móvil',
        skyTitle: 'Espacio lateral',
        skyDesc: 'Reservado para AdSense o patrocinio educativo. Ayuda a mantener gratis el diccionario.',
        bannerDesc: 'Espacio para banner adaptado (AdSense / patrocinio) para mantener gratis la web.',
        fallbackLink: 'O apoya con un kit (2 €)'
      },
      deckItems: {
        Tisch: { meaning: 'la mesa', exEs: 'La mesa es de madera.' },
        Rechnung: { meaning: 'la cuenta / factura', exEs: 'La cuenta, por favor.' },
        Zimmer: { meaning: 'la habitación', exEs: 'La habitación es muy luminosa.' },
        Termin: { meaning: 'la cita', exEs: 'Mañana tengo una cita.' },
        Erfahrung: { meaning: 'la experiencia', exEs: 'Ella tiene mucha experiencia en el trabajo.' },
        Ergebnis: { meaning: 'el resultado', exEs: 'El resultado fue claro.' }
      },
      prefixData: {
        kommen: {
          meaning: 'venir / desplazarse',
          summary: 'Un prefijo cambia dirección, compañía o convierte el movimiento en "recibir".',
          items: {
            ankommen: { meaning: 'llegar a un destino', behavior: 'Separable · Auxiliar: sein', exEs: 'El tren llega a las ocho.' },
            mitkommen: { meaning: 'acompañar / venir con alguien', behavior: 'Separable · Auxiliar: sein', exEs: '¿Vienes al cine con nosotros hoy?' },
            bekommen: { meaning: 'recibir / obtener (falso amigo)', behavior: 'Inseparable (sin ge-) · Auxiliar: haben', exEs: 'Hoy recibo una carta.' }
          }
        },
        ziehen: {
          meaning: 'tirar / mover',
          summary: 'Al aplicarse a ropa o vivienda, cada prefijo indica ponerse, quitarse o cambiar de casa.',
          items: {
            anziehen: { meaning: 'ponerse ropa', behavior: 'Separable · Auxiliar: haben (+ Akk.)', exEs: 'Hace frío, ponte una chaqueta.' },
            ausziehen: { meaning: 'quitarse ropa / mudarse fuera', behavior: 'Separable · Auxiliar: haben / sein', exEs: 'En el pasillo me quito los zapatos.' },
            umziehen: { meaning: 'mudarse de vivienda', behavior: 'Separable · Auxiliar: sein', exEs: 'Nos mudamos la próxima semana.' }
          }
        },
        kaufen: {
          meaning: 'comprar',
          summary: 'Distingue entre comprar algo puntual, hacer la compra diaria o el sentido inverso (vender).',
          items: {
            kaufen: { meaning: 'comprar (un objeto concreto)', behavior: 'Verbo base · Auxiliar: haben (+ Akk.)', exEs: 'Hoy compro un libro nuevo.' },
            einkaufen: { meaning: 'hacer la compra (víveres / mercado)', behavior: 'Separable · Auxiliar: haben', exEs: 'Hacemos la compra los sábados en el súper.' },
            verkaufen: { meaning: 'vender (sentido contrario)', behavior: 'Inseparable (sin ge-) · Auxiliar: haben', exEs: 'Él vende su coche viejo.' }
          }
        },
        stehen: {
          meaning: 'estar de pie',
          summary: 'De la postura física pasa a levantarse o a "ponerse en lugar de una idea" (entender).',
          items: {
            stehen: { meaning: 'estar de pie / estar escrito', behavior: 'Verbo base · Auxiliar: haben (+ Dat. lugar)', exEs: 'La silla está delante de la ventana.' },
            aufstehen: { meaning: 'levantarse (hacia arriba)', behavior: 'Separable · Auxiliar: sein', exEs: 'Me levanto a las siete.' },
            verstehen: { meaning: 'entender / comprender', behavior: 'Inseparable (sin ge-) · Auxiliar: haben', exEs: 'Entiendo la nueva regla.' }
          }
        },
        suchen: {
          meaning: 'buscar',
          summary: 'Según el prefijo pasa de buscar en general a seleccionar entre opciones o visitar a alguien.',
          items: {
            suchen: { meaning: 'buscar (en general)', behavior: 'Verbo base · Auxiliar: haben (+ Akk.)', exEs: 'Busco un apartamento nuevo.' },
            aussuchen: { meaning: 'elegir / seleccionar', behavior: 'Separable · Auxiliar: haben', exEs: 'Ella elige un vestido.' },
            besuchen: { meaning: 'visitar (persona o lugar)', behavior: 'Inseparable (sin ge-) · Auxiliar: haben', exEs: 'El domingo visito a mis padres.' }
          }
        }
      }
    },

    en: {
      meta: {
        title: 'alemanclaro.online — Clear German for learners (A1–B1)',
        description: 'Free, no-sign-up platform to learn German from A1 to B1. Didactic German-Spanish dictionary, color-coded articles, visual declensions, and active flashcard practice.'
      },
      nav: {
        contrasts: 'Confusions',
        prefixes: 'Prefixes',
        dictionary: 'Dictionary',
        grammar: 'Grammar',
        flashcards: 'Flashcards',
        guides: 'Guides',
        reviewPrefix: 'My review',
        openMenu: 'Open menu',
        themeLight: 'Switch to light mode',
        themeDark: 'Switch to dark mode',
        langGroupLabel: 'Select interface language',
        regionDetected: 'Detected region',
        regionAuto: 'Auto',
        regionManual: 'Manual'
      },
      hero: {
        eyebrow: 'German A1 – B1 · No accounts, no subscriptions',
        h1Start: 'Clear German,',
        h1Highlight: 'straight to the point',
        h1End: 'with zero fluff.',
        lead: 'If you have ever frozen between der, die or das at the supermarket or a doctor appointment, this site is for you. Search without worrying about umlauts and practice in seconds.',
        searchPlaceholder: 'Search a word (anrufen, mesa, uber)...',
        searchAria: 'Search a German or Spanish word',
        searchBtn: 'Search',
        quickLabel: 'Quick try:',
        legendDer: 'masculine',
        legendDie: 'feminine / plural',
        legendDas: 'neuter',
        nounTag: 'Noun',
        listen: 'Listen',
        listenAria: 'Listen to German pronunciation',
        flipHint: 'Which article is it? Click to flip',
        quizPrompt: 'Pick the article:',
        prev: 'Prev',
        flip: 'Flip card',
        next: 'Next',
        feedbackCorrect: 'Correct: ',
        feedbackWrongPrefix: 'Not {guess}; it is '
      },
      contrasts: {
        eyebrow: 'Common speaking traps',
        title: 'Words that translate the same, yet change everything in German',
        sub: 'Four visual mind maps so you stop translating word by word. Click any verb to open its full card.',
        map1Tag: 'Map 1',
        map1Title: '“To know / Can”',
        map1R1: 'Facts / data',
        map1R2: 'People / places',
        map1R3: 'Learned skill',
        map2Tag: 'Map 2',
        map2Title: '“To place vs. To be located”',
        map2R1: 'Motion (where to?)',
        map2R1Ex: 'onto the table (flat / upright)',
        map2R2: 'Position (where is it?)',
        map2R2Ex: 'on the table (already placed)',
        map3Tag: 'Map 3',
        map3Title: '“Come / Arrive / Receive”',
        map3R1: 'Come / origin',
        map3R2: 'Arrive at destination',
        map3R3: 'Receive (false friend)',
        map4Tag: 'Map 4',
        map4Title: '“Live & Rent”',
        map4R1: 'Residence vs. life',
        map4R2: 'Tenant vs. landlord'
      },
      prefixes: {
        eyebrow: 'One root, multiple meanings',
        title: 'How a single prefix completely shifts the action',
        sub: 'You do not need to memorize a thousand isolated verbs: learn the root and see what an-, aus-, ein-, mit-, um-, be-, or ver- adds.',
        rootPrefix: 'Root verb: ',
        viewCard: 'Open "{root}" card',
        rootTag: ' (root)',
        viewConj: 'See conjugation →',
        hear: 'Listen',
        hearAria: 'Listen to {word}'
      },
      dict: {
        eyebrow: '16,725 entries at hand',
        title: 'Practical dictionary by level, topic, and review state',
        sub: 'Filter what you need today, hide translations to test yourself, and save tricky words to your personal review list. Entries include German–Spanish meanings.',
        placeholder: 'Search German or Spanish...',
        hideMeanings: 'Hide meanings',
        showMeanings: 'Show meanings',
        clearFilters: 'Clear filters',
        lblLevel: 'Level',
        lblPos: 'Category',
        lblTopic: 'Topic',
        lblRegister: 'Register',
        lblState: 'Status',
        lblVoice: 'German voice',
        optAllM: 'All',
        optAllF: 'All',
        optA1: 'A1 (Essentials)',
        optA2: 'A2 (Essentials)',
        optB1: 'B1 (Key verbs)',
        optB2: 'B2 (Upper-int.)',
        optC1: 'C1 (Technical)',
        optNoun: 'Nouns',
        optVerb: 'Verbs',
        optAdj: 'Adjectives',
        optOther: 'Connectors / Other',
        topicDaily: 'Daily life',
        topicWork: 'Work',
        topicTravel: 'Travel',
        topicHousing: 'Housing',
        topicFood: 'Food',
        topicHealth: 'Health',
        topicStudy: 'Study',
        regStandard: 'Standard',
        regFormal: 'Formal',
        regColloquial: 'Colloquial',
        stSaved: 'Saved / Review',
        stMastered: 'Mastered',
        stNew: 'New (unmarked)',
        voiceAutoDefault: 'Automatic (de-DE)',
        voiceBrowserStd: 'Browser default (de-DE)',
        loading: 'Loading words...',
        searching: 'Searching across the entire dictionary (16,725 lemmas)...',
        globalLabel: 'Global search "{q}"',
        filteredLabel: 'Active filters (A1–C1 core)',
        letterLabel: 'Letter {letter}',
        loadError: 'Could not load this dictionary shard.',
        emptyResult: '{mode}: 0 matches with the active filters.',
        showingResult: '{mode}: showing {shown} of {total} words. Click any card to open its full sheet.',
        showMore: 'Show more results',
        posVerb: 'Verb',
        posNoun: 'Noun',
        posAdj: 'Adj.',
        posWord: 'Word',
        removeReview: 'Remove from review',
        saveReview: 'Save for review',
        noTranslation: 'No translation recorded',
        revealMeaning: 'Click to reveal meaning',
        sepTag: 'Separable',
        insepTag: 'Inseparable',
        auxPerfekt: 'Auxiliary (Perfekt): ',
        pluralPrefix: 'Plural: ',
        hintVerb: 'View conjugation & cases',
        hintNoun: 'View declension',
        hintOther: 'View details',
        toCard: 'Practice',
        meaningTag: 'ES: '
      },
      modal: {
        close: 'Close',
        stateNew: 'New',
        stateSaved: 'Reviewing',
        stateMastered: 'Mastered',
        levelPrefix: 'Level {lvl}',
        vocabBadge: 'Vocabulary',
        sensesTitle: 'Meanings',
        collocationsTitle: 'Collocations & word family',
        usageNote: 'Usage note: ',
        rootDynTitle: 'Root & verb structure',
        sepPrefixNote: '(separable prefix)',
        insepPrefixNote: '(inseparable prefix)',
        rootVerbNote: 'root verb',
        rootFallback: 'root',
        finalVerbNote: '(compound verb)',
        mainVerbPrefix: 'Root verb: ',
        caseTitle: 'Required grammatical case',
        conjTitle: 'Conjugation',
        selectTense: 'Select verb tense',
        tensePrs: 'Präsens (Present)',
        tensePrt: 'Präteritum (Simple past)',
        tensePrf: 'Perfekt (Spoken past)',
        personCol: 'Person',
        exampleCol: 'Example',
        contextExTitle: 'Example in context',
        nounDeclTitle: 'Article declension with this noun',
        caseCol: 'Case',
        singCol: 'Singular',
        plurCol: 'Plural',
        shortExCol: 'Short example',
        nomDesc: 'Nominative (subject)',
        akkDesc: 'Accusative (direct obj.)',
        datDesc: 'Dative (indirect obj.)',
        genDesc: 'Genitive (possession)',
        practiceNounBtn: 'Practice this noun on flashcard',
        antonymTitle: 'Opposite / Antonym',
        formsTitle: 'Recorded forms'
      },
      why: {
        eyebrow: 'Why it works',
        title: 'Less abstract theory, stronger visual recall',
        sub: 'Three practical rules so you remember tomorrow what you study today.',
        c1Title: 'Color-coded gender from day one',
        c1Desc: 'Memorizing Tisch without knowing der, die, or das makes you hesitate when speaking. Associate blue (der), red (die), and green (das) immediately.',
        c2Title: 'Accusative blue, Dative red',
        c2Desc: 'No textbook walls of text. See which case each verb governs directly inside real everyday sentences.',
        c3Title: 'Open and study, zero sign-ups',
        c3Desc: 'No forms or passwords. Your review list and quiz score stay saved locally on your own device.'
      },
      practice: {
        eyebrow: 'Active practice',
        title: 'Articles & core vocabulary trainer',
        sub: 'Filter by level, test your recall, and keep your session progress locally.',
        all: 'All',
        scoreLabel: 'Session score:',
        chooseArticleAria: 'Pick article for {word}',
        correctPrefix: 'Correct: ',
        wrongPrefix: 'It is '
      },
      grammar: {
        eyebrow: 'Quick reference',
        title: 'Definite article declension',
        sub: 'The core table you will use across A1, A2, and B1. Notice how few cells actually change.',
        colCase: 'Case',
        colFunc: 'Role in the sentence',
        colMasc: 'Masculine (der)',
        colFem: 'Feminine (die)',
        colNeut: 'Neuter (das)',
        colPlur: 'Plural (die)',
        nom: 'Nominative',
        nomFn: 'Subject (who performs the action)',
        akk: 'Accusative',
        akkFn: 'Direct object (what / whom)',
        dat: 'Dative',
        datFn: 'Indirect object (to / for whom)',
        gen: 'Genitive',
        genFn: 'Possession / belonging (whose)',
        vTitle: 'Main verb tenses',
        vSub: 'How verbs change by tense: everyday present (Präsens), written/core past (Präteritum), and spoken past (Perfekt with haben or sein).',
        vColType: 'Verb type',
        vColInf: 'Infinitive',
        vColPrs: 'Präsens (ich · du · er/sie)',
        vColPrt: 'Präteritum',
        vColPrf: 'Perfekt (aux + Partizip II)',
        vReg: 'Regular',
        vIrreg: 'Irregular (vowel shift)',
        vSep: 'Separable + motion',
        vState: 'State verb',
        vMake: '(to do / make)',
        vRead: '(to read)',
        vGetUp: '(to get up)',
        vBe: '(to be)'
      },
      guides: {
        eyebrow: 'Level roadmap · A1 to B1',
        title: 'What you master at every stage',
        sub: 'Three structured steps from ordering coffee and handling paperwork to speaking comfortably at work.',
        a1Badge: 'Level A1',
        a1Meta: '12 guides · 400 terms',
        a1Title: 'Everyday survival',
        a1Desc: 'Pronunciation, verb in second position, everyday articles, shopping, doctor visits, and basic errands.',
        a1L1: 'Present tense & separable verbs',
        a1L2: 'Accusative with haben and brauchen',
        a1L3: 'Core phrases to start from zero',
        a2Badge: 'Level A2',
        a2Meta: '14 guides · 200 terms',
        a2Title: 'Real conversations & past tense',
        a2Desc: 'Talk naturally about yesterday, explain reasons, and handle office or apartment-hunting situations.',
        a2L1: 'Spoken Perfekt & key Präteritum',
        a2L2: 'Prepositions with dative and accusative',
        a2L3: 'Clauses with weil, dass, and wenn',
        b1Badge: 'Level B1',
        b1Meta: '16 guides · in progress',
        b1Title: 'Fluency & official exams',
        b1Desc: 'Express opinions, write formal emails, and master structures tested in Goethe and telc B1 exams.',
        b1L1: 'Relative clauses & passive voice',
        b1L2: 'Konjunktiv II for politeness & hypotheses',
        b1L3: 'Email templates & connectors',
        showcaseEyebrow: 'Self-taught & open source',
        showcaseTitle: 'Built to study without distractions and improve together',
        showcaseDesc: 'Every visual module on alemanclaro.online uses the same color logic so your memory links gender and case automatically. The source is open on GitHub for learners and contributors.',
        showcaseBtnDict: 'Explore dictionary',
        showcaseBtnRepo: 'View on GitHub'
      },
      support: {
        eyebrow: 'Free online · One-time offline kits',
        title: 'The web platform stays free. Want it printable or offline? Pick a kit.',
        desc: 'All 16,725 dictionary entries, mind maps, grammar tables, audio, and review tools are free in your browser. Optional 2 € and 10 € kits keep the project ad-free with no subscriptions.',
        liFree: 'Free (0 €): full web platform + personal review list on your device.',
        liOnce: 'One-time payment: download once and keep it forever.',
        o1Title: 'A1–A2 Quick Cheat Sheet + Anki Decks',
        o1Desc: 'Less than a coffee: pocket PDF (color-coded articles, Accusative vs. Dative & 50 essential verbs) plus Anki/CSV file with 400 A1 words.',
        o1Btn: 'Download pack · 2 €',
        o2Title: 'Complete Offline Kit A1–B1',
        o2Desc: 'Printable workbook PDF + 100% offline HTML web bundle (great for train commutes), all 604 A1–A2 terms, 172 conjugated verbs, full Anki decks & email templates.',
        o2Btn: 'Get full kit · 10 €'
      },
      footer: {
        tagline: 'Practical German for Spanish speakers · A1 to B1',
        kits: 'Offline kits'
      },
      ads: {
        label: 'Advertising',
        leftAria: 'Left sidebar ad space',
        rightAria: 'Right sidebar ad space',
        mobileAria: 'Responsive mobile ad space',
        skyTitle: 'Sidebar slot',
        skyDesc: 'Reserved for AdSense or educational sponsors. Keeps the dictionary 100% free.',
        bannerDesc: 'Responsive banner slot (AdSense / sponsor) to keep the web platform free.',
        fallbackLink: 'Or support with a kit (2 €)'
      },
      deckItems: {
        Tisch: { meaning: 'table (ES: la mesa)', exEs: 'The table is made of wood.' },
        Rechnung: { meaning: 'bill / invoice (ES: la cuenta)', exEs: 'The bill, please.' },
        Zimmer: { meaning: 'room (ES: la habitación)', exEs: 'The room is very bright.' },
        Termin: { meaning: 'appointment (ES: la cita)', exEs: 'I have an appointment tomorrow.' },
        Erfahrung: { meaning: 'experience (ES: la experiencia)', exEs: 'She has a lot of work experience.' },
        Ergebnis: { meaning: 'result (ES: el resultado)', exEs: 'The result was clear.' }
      },
      prefixData: {
        kommen: {
          meaning: 'to come / move',
          summary: 'A prefix shifts direction, company, or turns motion into "to receive".',
          items: {
            ankommen: { meaning: 'to arrive at a destination', behavior: 'Separable · Auxiliary: sein', exEs: 'The train arrives at eight.' },
            mitkommen: { meaning: 'to come along / join', behavior: 'Separable · Auxiliary: sein', exEs: 'Are you coming to the cinema with us today?' },
            bekommen: { meaning: 'to receive / get (false friend)', behavior: 'Inseparable (no ge-) · Auxiliary: haben', exEs: 'I am receiving a letter today.' }
          }
        },
        ziehen: {
          meaning: 'to pull / move',
          summary: 'Used with clothes or housing, each prefix means put on, take off, or move house.',
          items: {
            anziehen: { meaning: 'to put on clothes', behavior: 'Separable · Auxiliary: haben (+ Akk.)', exEs: 'It is cold, put on a jacket.' },
            ausziehen: { meaning: 'to take off / move out', behavior: 'Separable · Auxiliary: haben / sein', exEs: 'In the hallway I take off my shoes.' },
            umziehen: { meaning: 'to move home', behavior: 'Separable · Auxiliary: sein', exEs: 'We are moving next week.' }
          }
        },
        kaufen: {
          meaning: 'to buy',
          summary: 'Distinguish buying one item, doing groceries, or the opposite action (selling).',
          items: {
            kaufen: { meaning: 'to buy (a specific item)', behavior: 'Base verb · Auxiliary: haben (+ Akk.)', exEs: 'Today I am buying a new book.' },
            einkaufen: { meaning: 'to shop for groceries', behavior: 'Separable · Auxiliary: haben', exEs: 'We shop at the supermarket on Saturdays.' },
            verkaufen: { meaning: 'to sell (opposite meaning)', behavior: 'Inseparable (no ge-) · Auxiliary: haben', exEs: 'He is selling his old car.' }
          }
        },
        stehen: {
          meaning: 'to stand',
          summary: 'From physical posture to getting up or "understanding" an idea.',
          items: {
            stehen: { meaning: 'to stand / be written', behavior: 'Base verb · Auxiliary: haben (+ Dat. place)', exEs: 'The chair is in front of the window.' },
            aufstehen: { meaning: 'to get up / stand up', behavior: 'Separable · Auxiliary: sein', exEs: 'I get up at seven.' },
            verstehen: { meaning: 'to understand', behavior: 'Inseparable (no ge-) · Auxiliary: haben', exEs: 'I understand the new rule.' }
          }
        },
        suchen: {
          meaning: 'to search',
          summary: 'Depending on the prefix: search generally, pick from options, or visit someone.',
          items: {
            suchen: { meaning: 'to look for / search', behavior: 'Base verb · Auxiliary: haben (+ Akk.)', exEs: 'I am looking for a new apartment.' },
            aussuchen: { meaning: 'to choose / pick out', behavior: 'Separable · Auxiliary: haben', exEs: 'She picks out a dress.' },
            besuchen: { meaning: 'to visit (person or place)', behavior: 'Inseparable (no ge-) · Auxiliary: haben', exEs: 'On Sunday I visit my parents.' }
          }
        }
      }
    },

    de: {
      meta: {
        title: 'alemanclaro.online — Klares Deutsch für Spanischsprachige (A1–B1)',
        description: 'Kostenlose Lernplattform ohne Registrierung für Deutsch A1 bis B1. Didaktisches Wörterbuch (DE–ES), farbcodierte Artikel, Deklinationen und interaktive Lernkarten.'
      },
      nav: {
        contrasts: 'Verwechslungen',
        prefixes: 'Präfixe',
        dictionary: 'Wörterbuch',
        grammar: 'Grammatik',
        flashcards: 'Lernkarten',
        guides: 'Leitfaden',
        reviewPrefix: 'Merkliste',
        openMenu: 'Menü öffnen',
        themeLight: 'Zum hellen Modus wechseln',
        themeDark: 'Zum dunklen Modus wechseln',
        langGroupLabel: 'Oberflächensprache wählen',
        regionDetected: 'Erkannte Region',
        regionAuto: 'Automatisch',
        regionManual: 'Manuell'
      },
      hero: {
        eyebrow: 'Deutsch A1 – B1 · Ohne Konto und ohne Abo',
        h1Start: 'Klares Deutsch,',
        h1Highlight: 'direkt auf den Punkt',
        h1End: 'ohne Umwege.',
        lead: 'Ideal für Spanischsprachige im Alltag in Deutschland: Artikel (der, die, das) auf einen Blick erkennen, ohne Umlaut-Sorgen suchen und in Sekunden aktiv üben.',
        searchPlaceholder: 'Wort suchen (anrufen, Tisch, mesa)...',
        searchAria: 'Wort auf Deutsch oder Spanisch suchen',
        searchBtn: 'Suchen',
        quickLabel: 'Schnelltest:',
        legendDer: 'maskulin',
        legendDie: 'feminin / Plural',
        legendDas: 'neutrum',
        nounTag: 'Nomen',
        listen: 'Anhören',
        listenAria: 'Deutsche Aussprache anhören',
        flipHint: 'Welcher Artikel passt? Klicken zum Umdrehen',
        quizPrompt: 'Artikel wählen:',
        prev: 'Zurück',
        flip: 'Karte drehen',
        next: 'Weiter',
        feedbackCorrect: 'Richtig: ',
        feedbackWrongPrefix: 'Nicht {guess}; richtig ist '
      },
      contrasts: {
        eyebrow: 'Typische Stolpersteine',
        title: 'Verben, die im Spanischen gleich klingen – im Deutschen aber alles ändern',
        sub: 'Vier visuelle Mindmaps gegen Wort-für-Wort-Übersetzungen. Klicke auf ein Verb für die vollständige Karteikarte.',
        map1Tag: 'Mindmap 1',
        map1Title: '„Saber / Conocer“ (Wissen & Können)',
        map1R1: 'Fakten / Daten',
        map1R2: 'Personen / Orte',
        map1R3: 'Gelernte Fähigkeit',
        map2Tag: 'Mindmap 2',
        map2Title: '„Legen vs. Liegen / Stellen vs. Stehen“',
        map2R1: 'Richtung (wohin?)',
        map2R1Ex: 'auf den Tisch (Bewegung)',
        map2R2: 'Position (wo?)',
        map2R2Ex: 'auf dem Tisch (Ruhe)',
        map3Tag: 'Mindmap 3',
        map3Title: '„Kommen / Ankommen / Bekommen“',
        map3R1: 'Herkunft / Bewegung',
        map3R2: 'Am Ziel eintreffen',
        map3R3: 'Erhalten (Falscher Freund!)',
        map4Tag: 'Mindmap 4',
        map4Title: '„Wohnen, Leben & Mieten“',
        map4R1: 'Wohnsitz vs. Leben',
        map4R2: 'Mieter vs. Vermieter'
      },
      prefixes: {
        eyebrow: 'Ein Stamm, viele Bedeutungen',
        title: 'Wie ein Präfix die Bedeutung komplett verändert',
        sub: 'Statt hunderte Verben isoliert zu pauken, siehst du direkt, was an-, aus-, ein-, mit-, um-, be- oder ver- am Stammverb ändert.',
        rootPrefix: 'Stammverb: ',
        viewCard: 'Karte für „{root}“ öffnen',
        rootTag: ' (Stamm)',
        viewConj: 'Konjugation ansehen →',
        hear: 'Hören',
        hearAria: '{word} anhören'
      },
      dict: {
        eyebrow: '16.725 Wörter griffbereit',
        title: 'Praxis-Wörterbuch nach Niveau, Thema und Lernstatus',
        sub: 'Filtere gezielt nach Niveau oder Thema, blende spanische Übersetzungen zum Selbsttest aus und speichere schwierige Wörter lokal.',
        placeholder: 'Deutsch oder Spanisch suchen...',
        hideMeanings: 'Bedeutungen ausblenden',
        showMeanings: 'Bedeutungen anzeigen',
        clearFilters: 'Filter zurücksetzen',
        lblLevel: 'Niveau',
        lblPos: 'Wortart',
        lblTopic: 'Thema',
        lblRegister: 'Stil',
        lblState: 'Lernstatus',
        lblVoice: 'Deutsche Stimme',
        optAllM: 'Alle',
        optAllF: 'Alle',
        optA1: 'A1 (Basiswortschatz)',
        optA2: 'A2 (Basiswortschatz)',
        optB1: 'B1 (Kernverben)',
        optB2: 'B2 (Aufbau)',
        optC1: 'C1 (Fachsprache)',
        optNoun: 'Nomen',
        optVerb: 'Verben',
        optAdj: 'Adjektive',
        optOther: 'Konnektoren / Sonstiges',
        topicDaily: 'Alltag',
        topicWork: 'Beruf & Arbeit',
        topicTravel: 'Reisen',
        topicHousing: 'Wohnen',
        topicFood: 'Essen & Trinken',
        topicHealth: 'Gesundheit',
        topicStudy: 'Lernen & Studium',
        regStandard: 'Standard',
        regFormal: 'Formell',
        regColloquial: 'Umgangssprache',
        stSaved: 'Gemerkt / Wiederholen',
        stMastered: 'Sicher gekonnt',
        stNew: 'Neu (unmarkiert)',
        voiceAutoDefault: 'Automatisch (de-DE)',
        voiceBrowserStd: 'Browser-Standard (de-DE)',
        loading: 'Wörter werden geladen...',
        searching: 'Durchsuche gesamtes Wörterbuch (16.725 Einträge)...',
        globalLabel: 'Globale Suche „{q}“',
        filteredLabel: 'Aktive Filter (A1–C1 Wortschatz)',
        letterLabel: 'Buchstabe {letter}',
        loadError: 'Wörterbuch-Fragment konnte nicht geladen werden.',
        emptyResult: '{mode}: 0 Treffer mit den aktuellen Filtern.',
        showingResult: '{mode}: {shown} von {total} Einträgen angezeigt. Klicke auf eine Karte für Details.',
        showMore: 'Mehr Ergebnisse laden',
        posVerb: 'Verb',
        posNoun: 'Nomen',
        posAdj: 'Adj.',
        posWord: 'Wort',
        removeReview: 'Von Merkliste entfernen',
        saveReview: 'Für Wiederholung merken',
        noTranslation: 'Keine Übersetzung hinterlegt',
        revealMeaning: 'Klicken zum Aufdecken',
        sepTag: 'Trennbar',
        insepTag: 'Untrennbar',
        auxPerfekt: 'Hilfsverb (Perfekt): ',
        pluralPrefix: 'Plural: ',
        hintVerb: 'Konjugation & Kasus',
        hintNoun: 'Deklination ansehen',
        hintOther: 'Details ansehen',
        toCard: 'Üben',
        meaningTag: 'ES: '
      },
      modal: {
        close: 'Schließen',
        stateNew: 'Neu',
        stateSaved: 'Gemerkt',
        stateMastered: 'Gekonnt',
        levelPrefix: 'Niveau {lvl}',
        vocabBadge: 'Wortschatz',
        sensesTitle: 'Bedeutungen',
        collocationsTitle: 'Kollokationen & Wortfamilie',
        usageNote: 'Gebrauchshinweis: ',
        rootDynTitle: 'Wortstamm & Verbaufbau',
        sepPrefixNote: '(trennbares Präfix)',
        insepPrefixNote: '(untrennbares Präfix)',
        rootVerbNote: 'Stammverb',
        rootFallback: 'Wurzel',
        finalVerbNote: '(Gesamtverb)',
        mainVerbPrefix: 'Stammverb: ',
        caseTitle: 'Geforderter Kasus',
        conjTitle: 'Konjugation',
        selectTense: 'Zeitform wählen',
        tensePrs: 'Präsens (Gegenwart)',
        tensePrt: 'Präteritum (Vergangenheit)',
        tensePrf: 'Perfekt (gesprochene Vergangenheit)',
        personCol: 'Person',
        exampleCol: 'Beispiel',
        contextExTitle: 'Beispiel im Kontext',
        nounDeclTitle: 'Artikeldeklination für dieses Nomen',
        caseCol: 'Kasus',
        singCol: 'Singular',
        plurCol: 'Plural',
        shortExCol: 'Kurzbeispiel',
        nomDesc: 'Nominativ (Subjekt)',
        akkDesc: 'Akkusativ (direktes Obj.)',
        datDesc: 'Dativ (indirektes Obj.)',
        genDesc: 'Genitiv (Zugehörigkeit)',
        practiceNounBtn: 'Dieses Nomen als Lernkarte üben',
        antonymTitle: 'Gegenteil / Antonym',
        formsTitle: 'Erfasste Formen'
      },
      why: {
        eyebrow: 'Didaktisches Prinzip',
        title: 'Weniger abstrakte Theorie, mehr visuelles Gedächtnis',
        sub: 'Drei klare Regeln für Spanischsprachige, damit Gelerntes im Alltag abrufbar bleibt.',
        c1Title: 'Jedes Genus mit fester Farbe',
        c1Desc: 'Tisch ohne Artikel zu lernen führt beim Sprechen zu Unsicherheit. Blau (der), Rot (die) und Grün (das) verankern das Genus sofort.',
        c2Title: 'Akkusativ blau, Dativ rot',
        c2Desc: 'Keine trockenen Grammatikwände: Du siehst direkt im Satzbeispiel, welchen Kasus das Verb verlangt.',
        c3Title: 'Öffnen & lernen, ohne Anmeldung',
        c3Desc: 'Keine Formulare oder Passwörter. Deine Merkliste und Treffer bleiben lokal auf deinem Gerät gespeichert.'
      },
      practice: {
        eyebrow: 'Aktives Training',
        title: 'Artikel- und Wortschatztrainer',
        sub: 'Nach Niveau filtern, Gedächtnis testen und Fortschritt lokal speichern.',
        all: 'Alle',
        scoreLabel: 'Treffer in dieser Sitzung:',
        chooseArticleAria: 'Artikel für {word} wählen',
        correctPrefix: 'Richtig: ',
        wrongPrefix: 'Richtig: '
      },
      grammar: {
        eyebrow: 'Schnellübersicht',
        title: 'Deklination der bestimmten Artikel',
        sub: 'Die Kerntabelle für A1, A2 und B1 – nur wenige Felder ändern sich je nach Fall.',
        colCase: 'Kasus',
        colFunc: 'Funktion im Satz',
        colMasc: 'Maskulin (der)',
        colFem: 'Feminin (die)',
        colNeut: 'Neutrum (das)',
        colPlur: 'Plural (die)',
        nom: 'Nominativ',
        nomFn: 'Subjekt (wer führt die Handlung aus?)',
        akk: 'Akkusativ',
        akkFn: 'Direktes Objekt (wen oder was?)',
        dat: 'Dativ',
        datFn: 'Indirektes Objekt (wem?)',
        gen: 'Genitiv',
        genFn: 'Besitz / Zugehörigkeit (wessen?)',
        vTitle: 'Die wichtigsten Zeitformen',
        vSub: 'Wie sich Verben nach Zeitform ändern: Gegenwart (Präsens), schriftliche Vergangenheit (Präteritum) und gesprochene Vergangenheit (Perfekt mit haben oder sein).',
        vColType: 'Verbtyp',
        vColInf: 'Infinitiv',
        vColPrs: 'Präsens (ich · du · er/sie)',
        vColPrt: 'Präteritum',
        vColPrf: 'Perfekt (Hilfsverb + Partizip II)',
        vReg: 'Regelmäßig',
        vIrreg: 'Unregelmäßig (Vokalwechsel)',
        vSep: 'Trennbar + Bewegung',
        vState: 'Zustandsverb',
        vMake: '(machen / tun)',
        vRead: '(lesen)',
        vGetUp: '(aufstehen)',
        vBe: '(sein)'
      },
      guides: {
        eyebrow: 'Lernpfad · A1 bis B1',
        title: 'Was du auf jeder Stufe beherrschst',
        sub: 'Drei strukturierte Etappen vom ersten Kaffee-Bestellen und Behördengängen bis zum sicheren Berufsalltag.',
        a1Badge: 'Niveau A1',
        a1Meta: '12 Leitfäden · 400 Wörter',
        a1Title: 'Sicher im Alltag ankommen',
        a1Desc: 'Aussprache, Verbzweitstellung, Alltagsartikel, Einkaufen, Arzttermine und erste Formulare.',
        a1L1: 'Präsens und trennbare Verben',
        a1L2: 'Akkusativ mit haben und brauchen',
        a1L3: 'Schlüsselsätze für den Einstieg ohne Vorkenntnisse',
        a2Badge: 'Niveau A2',
        a2Meta: '14 Leitfäden · 200 Wörter',
        a2Title: 'Echte Gespräche & Vergangenheit',
        a2Desc: 'Natürlich über gestern berichten, Gründe erklären und Situationen im Büro oder bei der Wohnungssuche meistern.',
        a2L1: 'Perfekt im Alltag & wichtiges Präteritum',
        a2L2: 'Präpositionen mit Dativ und Akkusativ',
        a2L3: 'Nebensätze mit weil, dass und wenn',
        b1Badge: 'Niveau B1',
        b1Meta: '16 Leitfäden · in Vorbereitung',
        b1Title: 'Sicherheit & offizielle Prüfung',
        b1Desc: 'Meinungen begründen, formelle E-Mails schreiben und Kernstrukturen für Goethe- und telc-B1-Prüfungen festigen.',
        b1L1: 'Relativsätze und Passiv',
        b1L2: 'Konjunktiv II für Höflichkeit & Hypothesen',
        b1L3: 'E-Mail-Vorlagen und Konnektoren',
        showcaseEyebrow: 'Selbstlern- & Open-Source-Projekt',
        showcaseTitle: 'Ohne Ablenkung lernen und gemeinsam verbessern',
        showcaseDesc: 'Jedes Modul auf alemanclaro.online folgt demselben Farbsystem, damit Genus und Kasus intuitiv sitzen. Der Code ist offen auf GitHub für Lernende, Lehrkräfte und Mitwirkende.',
        showcaseBtnDict: 'Wörterbuch öffnen',
        showcaseBtnRepo: 'Code auf GitHub'
      },
      support: {
        eyebrow: 'Im Web kostenlos · Einmalige Offline-Kits',
        title: 'Die Webplattform bleibt dauerhaft kostenlos. Für unterwegs gibt es optionale Kits.',
        desc: 'Das komplette Wörterbuch (16.725 Einträge), Mindmaps, Grammatiktabellen, Audio und die Merkliste sind im Browser frei zugänglich. Optionale Kits für 2 € und 10 € finanzieren das Projekt werbefrei ohne Abo.',
        liFree: 'Kostenlos (0 €): volle Online-Plattform + lokale Merkliste auf deinem Gerät.',
        liOnce: 'Einmalzahlung: einmal herunterladen, dauerhaft behalten.',
        o1Title: 'Spickzettel A1–A2 + Anki-Decks',
        o1Desc: 'Kompaktes PDF (farbcodierte Artikel, Akkusativ vs. Dativ & 50 Schlüsselverben) plus Anki/CSV-Datei mit 400 A1-Wörtern.',
        o1Btn: 'Paket laden · 2 €',
        o2Title: 'Komplettes Offline-Kit A1–B1',
        o2Desc: 'Druckbares PDF-Arbeitsheft + 100 % offline nutzbare HTML-Version (ideal für die Bahn), alle 604 A1–A2-Begriffe, 172 konjugierte Verben, Anki-Decks & E-Mail-Vorlagen.',
        o2Btn: 'Komplett-Kit holen · 10 €'
      },
      footer: {
        tagline: 'Praxisnahes Deutsch für Spanischsprachige · A1 bis B1',
        kits: 'Offline-Kits'
      },
      ads: {
        label: 'Anzeige',
        leftAria: 'Linke Werbefläche',
        rightAria: 'Rechte Werbefläche',
        mobileAria: 'Responsive Werbefläche',
        skyTitle: 'Seiten-Banner',
        skyDesc: 'Reserviert für AdSense oder Bildungssponsoren – hält das Wörterbuch dauerhaft kostenlos.',
        bannerDesc: 'Responsiver Banner-Platz (AdSense / Sponsoring), damit die Plattform kostenlos bleibt.',
        fallbackLink: 'Oder mit Kit unterstützen (2 €)'
      },
      deckItems: {
        Tisch: { meaning: 'la mesa · table', exEs: 'Holzmöbel / ES: La mesa es de madera.' },
        Rechnung: { meaning: 'la cuenta · bill / invoice', exEs: 'Im Restaurant / ES: La cuenta, por favor.' },
        Zimmer: { meaning: 'la habitación · room', exEs: 'Wohnung / ES: La habitación es muy luminosa.' },
        Termin: { meaning: 'la cita · appointment', exEs: 'Kalender / ES: Mañana tengo una cita.' },
        Erfahrung: { meaning: 'la experiencia · experience', exEs: 'Beruf / ES: Ella tiene mucha experiencia.' },
        Ergebnis: { meaning: 'el resultado · result', exEs: 'Prüfung / ES: El resultado fue claro.' }
      },
      prefixData: {
        kommen: {
          meaning: 'Bewegung / Herkunft',
          summary: 'Ein Präfix verändert Richtung, Begleitung oder macht aus Bewegung „erhalten“.',
          items: {
            ankommen: { meaning: 'am Ziel eintreffen (ES: llegar)', behavior: 'Trennbar · Hilfsverb: sein', exEs: 'ES: El tren llega a las ocho.' },
            mitkommen: { meaning: 'begleiten (ES: venir con alguien)', behavior: 'Trennbar · Hilfsverb: sein', exEs: 'ES: ¿Vienes al cine con nosotros hoy?' },
            bekommen: { meaning: 'erhalten / kriegen (ES: recibir)', behavior: 'Untrennbar (ohne ge-) · Hilfsverb: haben', exEs: 'ES: Hoy recibo una carta.' }
          }
        },
        ziehen: {
          meaning: 'Bewegung / Kleidung',
          summary: 'Bei Kleidung oder Wohnung bestimmt das Präfix anziehen, ausziehen oder umziehen.',
          items: {
            anziehen: { meaning: 'Kleidung anlegen (ES: ponerse ropa)', behavior: 'Trennbar · Hilfsverb: haben (+ Akk.)', exEs: 'ES: Hace frío, ponte una chaqueta.' },
            ausziehen: { meaning: 'ausziehen / wegziehen (ES: quitarse / mudarse)', behavior: 'Trennbar · Hilfsverb: haben / sein', exEs: 'ES: En el pasillo me quito los zapatos.' },
            umziehen: { meaning: 'Wohnort wechseln (ES: mudarse)', behavior: 'Trennbar · Hilfsverb: sein', exEs: 'ES: Nos mudamos la próxima semana.' }
          }
        },
        kaufen: {
          meaning: 'Erwerb / Handel',
          summary: 'Unterscheide Einzelkauf, Alltagseinkauf oder das Gegenteil (verkaufen).',
          items: {
            kaufen: { meaning: 'etwas Bestimmtes erwerben (ES: comprar)', behavior: 'Basisverb · Hilfsverb: haben (+ Akk.)', exEs: 'ES: Hoy compro un libro nuevo.' },
            einkaufen: { meaning: 'Lebensmittel / Bedarf besorgen (ES: hacer la compra)', behavior: 'Trennbar · Hilfsverb: haben', exEs: 'ES: Hacemos la compra los sábados.' },
            verkaufen: { meaning: 'gegen Geld abgeben (ES: vender)', behavior: 'Untrennbar (ohne ge-) · Hilfsverb: haben', exEs: 'ES: Él vende su coche viejo.' }
          }
        },
        stehen: {
          meaning: 'Position / Haltung',
          summary: 'Von der Körperhaltung über aufstehen bis zum geistigen „Verstehen“.',
          items: {
            stehen: { meaning: 'aufrecht sein / geschrieben sein (ES: estar de pie)', behavior: 'Basisverb · Hilfsverb: haben (+ Dat. Ort)', exEs: 'ES: La silla está delante de la ventana.' },
            aufstehen: { meaning: 'aus dem Bett / Stuhl hochkommen (ES: levantarse)', behavior: 'Trennbar · Hilfsverb: sein', exEs: 'ES: Me levanto a las siete.' },
            verstehen: { meaning: 'begreifen (ES: entender)', behavior: 'Untrennbar (ohne ge-) · Hilfsverb: haben', exEs: 'ES: Entiendo la nueva regla.' }
          }
        },
        suchen: {
          meaning: 'Suche / Auswahl',
          summary: 'Je nach Präfix: allgemein suchen, gezielt auswählen oder jemanden besuchen.',
          items: {
            suchen: { meaning: 'nach etwas forschen (ES: buscar)', behavior: 'Basisverb · Hilfsverb: haben (+ Akk.)', exEs: 'ES: Busco un apartamento nuevo.' },
            aussuchen: { meaning: 'auswählen (ES: elegir)', behavior: 'Trennbar · Hilfsverb: haben', exEs: 'ES: Ella elige un vestido.' },
            besuchen: { meaning: 'zu Gast sein (ES: visitar)', behavior: 'Untrennbar (ohne ge-) · Hilfsverb: haben', exEs: 'ES: El domingo visito a mis padres.' }
          }
        }
      }
    }
  };

  function resolveCountryFromTimezone() {
    try {
      const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || '';
      if (/^Europe\/(Berlin|Busingen)$/i.test(tz)) return 'DE';
      if (/^Europe\/Vienna$/i.test(tz)) return 'AT';
      if (/^Europe\/(Zurich|Vaduz)$/i.test(tz)) return 'CH';
      if (/^Europe\/Madrid|Atlantic\/Canary$/i.test(tz)) return 'ES';
      if (/^America\/Lima$/i.test(tz)) return 'PE';
      if (/^America\/Mexico_City|America\/Monterrey|America\/Cancun$/i.test(tz)) return 'MX';
      if (/^America\/(Bogota|Argentina|Buenos_Aires|Santiago|Caracas|Guayaquil|La_Paz|Asuncion|Montevideo|Costa_Rica|Panama|Guatemala|Tegucigalpa|El_Salvador|Managua|Santo_Domingo|Havana)/i.test(tz)) {
        return 'LATAM';
      }
      if (/^America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Toronto|Vancouver)|Europe\/(London|Dublin)|Australia\//i.test(tz)) {
        return 'INTL';
      }
    } catch (_) {}
    return '';
  }

  function pickLanguageFromRegion(countryCode, browserLang) {
    const code = String(countryCode || '').toUpperCase();
    if (DACH_COUNTRIES.has(code)) return 'de';
    if (HISPANIC_COUNTRIES.has(code) || code === 'LATAM') return 'es';
    if (code) return 'en';

    const nav = String(browserLang || '').toLowerCase();
    if (nav.startsWith('de')) return 'de';
    if (nav.startsWith('es')) return 'es';
    if (nav.startsWith('en')) return 'en';
    return 'es';
  }

  function getSavedLang() {
    try {
      const stored = localStorage.getItem(LANG_KEY);
      return SUPPORTED.has(stored) ? stored : null;
    } catch (_) {
      return null;
    }
  }

  function saveLang(lang) {
    try {
      if (SUPPORTED.has(lang)) localStorage.setItem(LANG_KEY, lang);
    } catch (_) {}
  }

  function getQueryLang() {
    try {
      const params = new URLSearchParams(window.location.search);
      const q = (params.get('lang') || '').toLowerCase();
      return SUPPORTED.has(q) ? q : null;
    } catch (_) {
      return null;
    }
  }

  function getNested(obj, path) {
    return path.split('.').reduce((acc, part) => (acc && acc[part] !== undefined ? acc[part] : undefined), obj);
  }

  const browserLang = (typeof navigator !== 'undefined' && ((navigator.languages && navigator.languages[0]) || navigator.language)) || '';
  const initialTzCountry = resolveCountryFromTimezone();

  const state = {
    lang: getQueryLang() || getSavedLang() || pickLanguageFromRegion(initialTzCountry, browserLang),
    region: initialTzCountry || '',
    source: getQueryLang() || getSavedLang() ? 'manual' : 'auto'
  };

  function t(path, vars) {
    const primary = getNested(UI[state.lang], path);
    const fallback = getNested(UI.es, path);
    let val = primary !== undefined ? primary : fallback;
    if (typeof val !== 'string') return val;
    if (vars && typeof vars === 'object') {
      Object.entries(vars).forEach(([k, v]) => {
        val = val.replaceAll(`{${k}}`, String(v));
      });
    }
    return val;
  }

  function applyDomTranslations() {
    document.documentElement.lang = state.lang;
    const metaTitle = t('meta.title');
    if (metaTitle) document.title = metaTitle;
    const metaDesc = document.querySelector('meta[name="description"]');
    const descVal = t('meta.description');
    if (metaDesc && descVal) metaDesc.setAttribute('content', descVal);

    document.querySelectorAll('[data-i18n]').forEach((node) => {
      const key = node.getAttribute('data-i18n');
      const txt = t(key);
      if (typeof txt === 'string') node.textContent = txt;
    });

    document.querySelectorAll('[data-i18n-placeholder]').forEach((node) => {
      const key = node.getAttribute('data-i18n-placeholder');
      const txt = t(key);
      if (typeof txt === 'string') node.setAttribute('placeholder', txt);
    });

    document.querySelectorAll('[data-i18n-aria]').forEach((node) => {
      const key = node.getAttribute('data-i18n-aria');
      const txt = t(key);
      if (typeof txt === 'string') node.setAttribute('aria-label', txt);
    });

    const switcher = document.getElementById('langSwitcher');
    if (switcher) {
      switcher.querySelectorAll('.lang-btn').forEach((btn) => {
        const active = btn.dataset.lang === state.lang;
        btn.classList.toggle('is-active', active);
        btn.setAttribute('aria-pressed', String(active));
      });
      const regionTag = document.getElementById('langRegionBadge');
      if (regionTag) {
        if (state.region && /^[A-Z]{2}$/.test(state.region)) {
          regionTag.textContent = state.region;
          regionTag.hidden = false;
          regionTag.title = `${t('nav.regionDetected')}: ${state.region} (${state.source === 'manual' ? t('nav.regionManual') : t('nav.regionAuto')})`;
        } else {
          regionTag.hidden = true;
        }
      }
    }
  }

  async function detectEdgeRegion(onUpdated) {
    if (typeof window === 'undefined' || !window.fetch) return;
    if (/^(localhost|127\.0\.0\.1)$/i.test(window.location.hostname)) return;

    const controller = typeof AbortController !== 'undefined' ? new AbortController() : null;
    const timer = controller ? setTimeout(() => controller.abort(), 1800) : null;

    try {
      const res = await fetch('/cdn-cgi/trace', {
        credentials: 'same-origin',
        cache: 'no-store',
        signal: controller ? controller.signal : undefined
      });
      if (!res.ok) return;
      const body = await res.text();
      const match = body.match(/^loc=([A-Z]{2})$/m);
      if (!match) return;

      state.region = match[1];
      if (state.source === 'auto' && !getSavedLang() && !getQueryLang()) {
        const detectedLang = pickLanguageFromRegion(state.region, browserLang);
        if (SUPPORTED.has(detectedLang) && detectedLang !== state.lang) {
          state.lang = detectedLang;
        }
      }
      if (typeof onUpdated === 'function') onUpdated();
    } catch (_) {
      // Fall back quietly to browser/timezone detection
    } finally {
      if (timer) clearTimeout(timer);
    }
  }

  window.ALEMAN_I18N = {
    getLang: () => state.lang,
    getRegion: () => state.region,
    setLanguage: (lang, persist) => {
      if (!SUPPORTED.has(lang)) return;
      state.lang = lang;
      state.source = 'manual';
      if (persist !== false) saveLang(lang);
      applyDomTranslations();
    },
    t,
    applyDomTranslations,
    detectEdgeRegion
  };
})();
