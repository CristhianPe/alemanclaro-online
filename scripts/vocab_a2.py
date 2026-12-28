"""Level A2 essentials (items 1-200): 60 full-format verbs and 140 nouns, adjectives, and connectors."""

VERIFIED_VERBS_A2 = {
    "ändern": {
        "es": "cambiar / modificar",
        "lvl": "A2",
        "aux": "haben",
        "base": "änder-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Wir *ändern* ^den Termin^.", "Cambiamos la cita."],
        "prs": ["ändere", "änderst", "ändert", "ändern", "ändert", "ändern"],
        "prt": ["änderte", "ändertest", "änderte", "änderten", "ändertet", "änderten"],
        "p2": "geändert",
        "ex": {
            "prs": ["Ich *ändere* mein Passwort regelmäßig.", "Cambio mi contraseña con regularidad."],
            "prt": ["Sie *änderte* ihren Plan am Freitag.", "Ella cambió su plan el viernes."],
            "prf": ["Der Chef *hat* die Regel geändert.", "El jefe ha cambiado la regla."]
        }
    },
    "ausfüllen": {
        "es": "rellenar (un formulario)",
        "lvl": "A2",
        "aux": "haben",
        "sep": "aus",
        "base": "füllen",
        "baseEs": "llenar",
        "case": "Akkusativ",
        "caseEx": ["Bitte *füllen* Sie ^das Formular^ ^aus^.", "Por favor, rellene el formulario."],
        "prs": ["fülle aus", "füllst aus", "füllt aus", "füllen aus", "füllt aus", "füllen aus"],
        "prt": ["füllte aus", "fülltest aus", "füllte aus", "füllten aus", "fülltet aus", "füllten aus"],
        "p2": "ausgefüllt",
        "ex": {
            "prs": ["Ich *fülle* den Antrag sofort ^aus^.", "Relleno la solicitud de inmediato."],
            "prt": ["Er *füllte* das Dokument sorgfältig ^aus^.", "Él rellenó el documento con cuidado."],
            "prf": ["*Haben* Sie das Formular schon ^aus^gefüllt?", "¿Ya ha rellenado usted el formulario?"]
        }
    },
    "ausgeben": {
        "es": "gastar (dinero)",
        "lvl": "A2",
        "aux": "haben",
        "sep": "aus",
        "base": "geben",
        "baseEs": "dar (e → i)",
        "case": "Akkusativ (für + Akk.)",
        "caseEx": ["Er *gibt* ^viel Geld^ ^aus^.", "Él gasta mucho dinero."],
        "prs": ["gebe aus", "gibst aus", "gibt aus", "geben aus", "gebt aus", "geben aus"],
        "prt": ["gab aus", "gabst aus", "gab aus", "gaben aus", "gabt aus", "gaben aus"],
        "p2": "ausgegeben",
        "ex": {
            "prs": ["Sie *gibt* wenig Geld für Kleidung ^aus^.", "Ella gasta poco dinero en ropa."],
            "prt": ["Im Urlaub *gaben* wir mehr ^aus^ als geplant.", "En vacaciones gastamos más de lo planeado."],
            "prf": ["Wie viel *hast* du heute ^aus^gegeben?", "¿Cuánto has gastado hoy?"]
        }
    },
    "ausgehen": {
        "es": "salir (a divertirse / cenar)",
        "lvl": "A2",
        "aux": "sein",
        "sep": "aus",
        "base": "gehen",
        "baseEs": "ir a pie",
        "case": "mit + Dativ",
        "caseEx": ["Wir *gehen* ~mit Freunden~ ^aus^.", "Salimos con amigos."],
        "prs": ["gehe aus", "gehst aus", "geht aus", "gehen aus", "geht aus", "gehen aus"],
        "prt": ["ging aus", "gingst aus", "ging aus", "gingen aus", "gingt aus", "gingen aus"],
        "p2": "ausgegangen",
        "ex": {
            "prs": ["Am Samstag *gehen* wir zusammen ^aus^.", "El sábado salimos juntos."],
            "prt": ["Früher *ging* er jedes Wochenende ^aus^.", "Antes él salía cada fin de semana."],
            "prf": ["Sie *ist* gestern mit Kollegen ^aus^gegangen.", "Ella salió ayer con colegas."]
        }
    },
    "auspacken": {
        "es": "desempaquetar / deshacer la maleta",
        "lvl": "A2",
        "aux": "haben",
        "sep": "aus",
        "base": "packen",
        "baseEs": "empacar",
        "case": "Akkusativ",
        "caseEx": ["Ich *packe* ^den Koffer^ ^aus^.", "Deshago la maleta."],
        "prs": ["packe aus", "packst aus", "packt aus", "packen aus", "packt aus", "packen aus"],
        "prt": ["packte aus", "packtest aus", "packte aus", "packten aus", "packtet aus", "packten aus"],
        "p2": "ausgepackt",
        "ex": {
            "prs": ["Zuerst *packe* ich meine Tasche ^aus^.", "Primero deshago mi bolsa."],
            "prt": ["Sie *packte* die Geschenke sofort ^aus^.", "Ella abrió los regalos enseguida."],
            "prf": ["*Habt* ihr schon alle Kartons ^aus^gepackt?", "¿Ya habéis desempaquetado todas las cajas?"]
        }
    },
    "aussuchen": {
        "es": "elegir / seleccionar",
        "lvl": "A2",
        "aux": "haben",
        "sep": "aus",
        "base": "suchen",
        "baseEs": "buscar",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Sie *sucht* ~sich~ ^ein Kleid^ ^aus^.", "Ella elige un vestido."],
        "prs": ["suche aus", "suchst aus", "sucht aus", "suchen aus", "sucht aus", "suchen aus"],
        "prt": ["suchte aus", "suchtest aus", "suchte aus", "suchten aus", "suchtet aus", "suchten aus"],
        "p2": "ausgesucht",
        "ex": {
            "prs": ["Ich *suche* mir ein ruhiges Zimmer ^aus^.", "Elijo una habitación tranquila."],
            "prt": ["Er *suchte* ein gutes Restaurant ^aus^.", "Él eligió un buen restaurante."],
            "prf": ["Welchen Kurs *hast* du ^aus^gesucht?", "¿Qué curso has elegido?"]
        }
    },
    "beantworten": {
        "es": "responder / contestar (algo)",
        "lvl": "A2",
        "aux": "haben",
        "insep": "be",
        "base": "antworten",
        "baseEs": "responder (sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Er *beantwortet* ^die Frage^.", "Él responde la pregunta."],
        "prs": ["beantworte", "beantwortest", "beantwortet", "beantworten", "beantwortet", "beantworten"],
        "prt": ["beantwortete", "beantwortetest", "beantwortete", "beantworteten", "beantwortetet", "beantworteten"],
        "p2": "beantwortet",
        "ex": {
            "prs": ["Ich *beantworte* morgens alle Nachrichten.", "Por la mañana respondo todos los mensajes."],
            "prt": ["Sie *beantwortete* die E-Mail innerhalb einer Stunde.", "Ella respondió el correo en una hora."],
            "prf": ["*Haben* Sie meine Frage schon beantwortet?", "¿Ya ha respondido usted mi pregunta?"]
        }
    },
    "bedienen": {
        "es": "atender / servir / manejar",
        "lvl": "A2",
        "aux": "haben",
        "insep": "be",
        "base": "dienen",
        "baseEs": "servir (sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Der Kellner *bedient* ^die Gäste^.", "El camarero atiende a los huéspedes."],
        "prs": ["bediene", "bedienst", "bedient", "bedienen", "bedient", "bedienen"],
        "prt": ["bediente", "bedientest", "bediente", "bedienten", "bedientet", "bedienten"],
        "p2": "bedient",
        "ex": {
            "prs": ["Sie *bedient* die Kunden sehr freundlich.", "Ella atiende a los clientes con mucha amabilidad."],
            "prt": ["Er *bediente* die neue Maschine ohne Probleme.", "Él manejó la máquina nueva sin problemas."],
            "prf": ["Man *hat* uns dort schnell bedient.", "Nos han atendido rápido allí."]
        }
    },
    "beschweren": {
        "es": "quejarse (sich beschweren)",
        "lvl": "A2",
        "aux": "haben",
        "insep": "be",
        "base": "schwer-",
        "baseEs": "pesado / queja (sin ge-)",
        "case": "über + Akkusativ",
        "caseEx": ["Der Kunde *beschwert* sich ^über den Preis^.", "El cliente se queja del precio."],
        "prs": ["beschwere", "beschwerst", "beschwert", "beschweren", "beschwert", "beschweren"],
        "prt": ["beschwerte", "beschwertest", "beschwerte", "beschwerten", "beschwertet", "beschwerten"],
        "p2": "beschwert",
        "ex": {
            "prs": ["Ich *beschwere* mich über die Verspätung.", "Me quejo del retraso."],
            "prt": ["Der Nachbar *beschwerte* sich über den Lärm.", "El vecino se quejó del ruido."],
            "prf": ["Viele Fahrgäste *haben* sich beschwert.", "Muchos pasajeros se han quejado."]
        }
    },
    "bestätigen": {
        "es": "confirmar",
        "lvl": "A2",
        "aux": "haben",
        "insep": "be",
        "base": "stätig-",
        "baseEs": "firme (sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Bitte *bestätigen* Sie ^den Termin^.", "Por favor, confirme la cita."],
        "prs": ["bestätige", "bestätigst", "bestätigt", "bestätigen", "bestätigt", "bestätigen"],
        "prt": ["bestätigte", "bestätigtest", "bestätigte", "bestätigten", "bestätigtet", "bestätigten"],
        "p2": "bestätigt",
        "ex": {
            "prs": ["Die Firma *bestätigt* die Reservierung per E-Mail.", "La empresa confirma la reserva por correo."],
            "prt": ["Er *bestätigte* mir unsere Verabredung.", "Él me confirmó nuestro encuentro."],
            "prf": ["Das Hotel *hat* die Buchung schon bestätigt.", "El hotel ya ha confirmado la reserva."]
        }
    },
    "bewerben": {
        "es": "postularse / solicitar empleo (sich)",
        "lvl": "A2",
        "aux": "haben",
        "insep": "be",
        "base": "werben",
        "baseEs": "promocionar (e → i, sin ge-)",
        "case": "um + Akkusativ",
        "caseEx": ["Ich *bewerbe* mich ^um die Stelle^.", "Me postulo para el puesto."],
        "prs": ["bewerbe", "bewirbst", "bewirbt", "bewerben", "bewerbt", "bewerben"],
        "prt": ["bewarb", "bewarbst", "bewarb", "bewarben", "bewarbt", "bewarben"],
        "p2": "beworben",
        "ex": {
            "prs": ["Sie *bewirbt* sich bei einer großen Firma.", "Ella se postula en una gran empresa."],
            "prt": ["Nach der Ausbildung *bewarb* er sich sofort.", "Después de la formación él se postuló enseguida."],
            "prf": ["*Hast* du dich um den Job beworben?", "¿Te has postulado para el trabajo?"]
        }
    },
    "beweisen": {
        "es": "demostrar / probar",
        "lvl": "A2",
        "aux": "haben",
        "insep": "be",
        "base": "weisen",
        "baseEs": "mostrar (ei → ie, sin ge-)",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Die Quittung *beweist* ^die Bezahlung^.", "El recibo demuestra el pago."],
        "prs": ["beweise", "beweist", "beweist", "beweisen", "beweist", "beweisen"],
        "prt": ["bewies", "bewiesest", "bewies", "bewiesen", "bewiest", "bewiesen"],
        "p2": "bewiesen",
        "ex": {
            "prs": ["Dieses Zeugnis *beweist* seine Erfahrung.", "Este certificado demuestra su experiencia."],
            "prt": ["Sie *bewies* viel Mut in dieser Situation.", "Ella demostró mucho valor en esa situación."],
            "prf": ["Er *hat* seine Idee erfolgreich bewiesen.", "Él ha demostrado con éxito su idea."]
        }
    },
    "bilden": {
        "es": "formar / educar / construir",
        "lvl": "A2",
        "aux": "haben",
        "base": "bild-",
        "baseEs": "raíz en -d (+e de apoyo)",
        "case": "Akkusativ",
        "caseEx": ["Wir *bilden* ^einen einfachen Satz^.", "Formamos una frase sencilla."],
        "prs": ["bilde", "bildest", "bildet", "bilden", "bildet", "bilden"],
        "prt": ["bildete", "bildetest", "bildete", "bildeten", "bildetet", "bildeten"],
        "p2": "gebildet",
        "ex": {
            "prs": ["*Bilden* Sie bitte drei Beispiele im Perfekt.", "Por favor, forme tres ejemplos en Perfekt."],
            "prt": ["Die Kollegen *bildeten* ein starkes Team.", "Los colegas formaron un equipo fuerte."],
            "prf": ["Diese Schule *hat* viele Fachleute gebildet.", "Esta escuela ha formado a muchos profesionales."]
        }
    },
    "dauern": {
        "es": "durar / tardar",
        "lvl": "A2",
        "aux": "haben",
        "base": "dauer-",
        "baseEs": "verbo regular",
        "case": "Akkusativ (duración)",
        "caseEx": ["Die Fahrt *dauert* ^eine Stunde^.", "El viaje dura una hora."],
        "prs": ["dauere", "dauerst", "dauert", "dauern", "dauert", "dauern"],
        "prt": ["dauerte", "dauertest", "dauerte", "dauerten", "dauertet", "dauerten"],
        "p2": "gedauert",
        "ex": {
            "prs": ["Wie lange *dauert* die Prüfung?", "¿Cuánto dura el examen?"],
            "prt": ["Die Reparatur *dauerte* nur zwei Tage.", "La reparación duró solo dos días."],
            "prf": ["Der Umzug *hat* das ganze Wochenende gedauert.", "La mudanza ha durado todo el fin de semana."]
        }
    },
    "diskutieren": {
        "es": "discutir / debatir",
        "lvl": "A2",
        "aux": "haben",
        "base": "diskutier-",
        "baseEs": "terminado en -ieren (sin ge-)",
        "case": "über + Akkusativ",
        "caseEx": ["Wir *diskutieren* ^über das Gesetz^.", "Debatimos sobre la ley."],
        "prs": ["diskutiere", "diskutierst", "diskutiert", "diskutieren", "diskutiert", "diskutieren"],
        "prt": ["diskutierte", "diskutiertest", "diskutierte", "diskutierten", "diskutiertet", "diskutierten"],
        "p2": "diskutiert",
        "ex": {
            "prs": ["Im Kurs *diskutieren* wir oft aktuelle Themen.", "En clase debatimos a menudo temas actuales."],
            "prt": ["Die Nachbarn *diskutierten* über die Nebenkosten.", "Los vecinos debatieron sobre los gastos adicionales."],
            "prf": ["*Habt* ihr schon über die Lösung diskutiert?", "¿Ya habéis debatido sobre la solución?"]
        }
    },
    "einpacken": {
        "es": "empaquetar / hacer la maleta",
        "lvl": "A2",
        "aux": "haben",
        "sep": "ein",
        "base": "packen",
        "baseEs": "empacar",
        "case": "Akkusativ",
        "caseEx": ["Ich *packe* ^meinen Ausweis^ ^ein^.", "Empaco mi documento de identidad."],
        "prs": ["packe ein", "packst ein", "packt ein", "packen ein", "packt ein", "packen ein"],
        "prt": ["packte ein", "packtest ein", "packte ein", "packten ein", "packtet ein", "packten ein"],
        "p2": "eingepackt",
        "ex": {
            "prs": ["*Pack* bitte einen warmen Pullover ^ein^.", "Por favor, mete un suéter abrigado."],
            "prt": ["Sie *packte* alle Dokumente in den Koffer ^ein^.", "Ella metió todos los documentos en la maleta."],
            "prf": ["*Hast* du schon den Pass ^ein^gepackt?", "¿Ya has empacado el pasaporte?"]
        }
    },
    "empfehlen": {
        "es": "recomendar",
        "lvl": "A2",
        "aux": "haben",
        "insep": "emp",
        "base": "fehlen",
        "baseEs": "cambio e → ie (sin ge-)",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Ich *empfehle* ~dir~ (Dat.) ^dieses Wörterbuch^ (Akk.).", "Te recomiendo este diccionario."],
        "prs": ["empfehle", "empfiehlst", "empfiehlt", "empfehlen", "empfehlt", "empfehlen"],
        "prt": ["empfahl", "empfahlst", "empfahl", "empfahlen", "empfahlt", "empfahlen"],
        "p2": "empfohlen",
        "ex": {
            "prs": ["Welches Hotel *empfehlen* Sie uns?", "¿Qué hotel nos recomienda usted?"],
            "prt": ["Der Arzt *empfahl* mir viel Ruhe.", "El médico me recomendó mucho reposo."],
            "prf": ["Ein Kollege *hat* mir diese Firma empfohlen.", "Un colega me ha recomendado esta empresa."]
        }
    },
    "entscheiden": {
        "es": "decidir / decidirse (sich)",
        "lvl": "A2",
        "aux": "haben",
        "insep": "ent",
        "base": "scheiden",
        "baseEs": "separar (ei → ie, sin ge-)",
        "case": "für + Akkusativ",
        "caseEx": ["Ich *entscheide* mich ^für diese Wohnung^.", "Me decido por este apartamento."],
        "prs": ["entscheide", "entscheidest", "entscheidet", "entscheiden", "entscheidet", "entscheiden"],
        "prt": ["entschied", "entschiedest", "entschied", "entschieden", "entschiedet", "entschieden"],
        "p2": "entschieden",
        "ex": {
            "prs": ["Wir *entscheiden* heute über den Termin.", "Hoy decidimos sobre la cita."],
            "prt": ["Sie *entschied* sich schnell für das Angebot.", "Ella se decidió rápido por la oferta."],
            "prf": ["*Hast* du dich schon entschieden?", "¿Ya te has decidido?"]
        }
    },
    "entschuldigen": {
        "es": "disculpar / disculparse (sich)",
        "lvl": "A2",
        "aux": "haben",
        "insep": "ent",
        "base": "schuld-",
        "baseEs": "culpa (sin ge-)",
        "case": "für + Akkusativ / bei + Dativ",
        "caseEx": ["Er *entschuldigt* sich ~bei mir~ ^für den Fehler^.", "Él se disculpa conmigo por el error."],
        "prs": ["entschuldige", "entschuldigst", "entschuldigt", "entschuldigen", "entschuldigt", "entschuldigen"],
        "prt": ["entschuldigte", "entschuldigtest", "entschuldigte", "entschuldigten", "entschuldigtet", "entschuldigten"],
        "p2": "entschuldigt",
        "ex": {
            "prs": ["Ich *entschuldige* mich für die späte Antwort.", "Me disculpo por la respuesta tardía."],
            "prt": ["Sie *entschuldigte* sich höflich bei dem Gast.", "Ella se disculpó amablemente con el huésped."],
            "prf": ["Er *hat* sich sofort dafür entschuldigt.", "Él se ha disculpado de inmediato por eso."]
        }
    },
    "entwickeln": {
        "es": "desarrollar",
        "lvl": "A2",
        "aux": "haben",
        "insep": "ent",
        "base": "wickel-",
        "baseEs": "envolver (sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Die Firma *entwickelt* ^eine neue Maschine^.", "La empresa desarrolla una máquina nueva."],
        "prs": ["entwickle", "entwickelst", "entwickelt", "entwickeln", "entwickelt", "entwickeln"],
        "prt": ["entwickelte", "entwickeltest", "entwickelte", "entwickelten", "entwickeltet", "entwickelten"],
        "p2": "entwickelt",
        "ex": {
            "prs": ["Das Team *entwickelt* praktische Lösungen.", "El equipo desarrolla soluciones prácticas."],
            "prt": ["Er *entwickelte* eine gute Lernmethode.", "Él desarrolló un buen método de estudio."],
            "prf": ["Wir *haben* ein neues Konzept entwickelt.", "Hemos desarrollado un nuevo concepto."]
        }
    },
    "erreichen": {
        "es": "alcanzar / lograr / llegar a",
        "lvl": "A2",
        "aux": "haben",
        "insep": "er",
        "base": "reich-",
        "baseEs": "alcanzar (sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Wir *erreichen* ^unser Ziel^.", "Alcanzamos nuestra meta."],
        "prs": ["erreiche", "erreichst", "erreicht", "erreichen", "erreicht", "erreichen"],
        "prt": ["erreichte", "erreichtest", "erreichte", "erreichten", "erreichtet", "erreichten"],
        "p2": "erreicht",
        "ex": {
            "prs": ["Wann *erreichst* du den Anschlusszug?", "¿Cuándo alcanzas el tren de conexión?"],
            "prt": ["Leider *erreichte* ich ihn telefonisch nicht.", "Lamentablemente no pude localizarlo por teléfono."],
            "prf": ["Sie *hat* alle ihre Ziele erreicht.", "Ella ha alcanzado todas sus metas."]
        }
    },
    "fallen": {
        "es": "caer / caerse",
        "lvl": "A2",
        "aux": "sein",
        "base": "fall-",
        "baseEs": "cambio a → ä (fiel / gefallen)",
        "case": "Sin objeto (aux: sein)",
        "caseEx": ["Der Schnee *fällt* ^auf die Straße^.", "La nieve cae sobre la calle."],
        "prs": ["falle", "fällst", "fällt", "fallen", "fallt", "fallen"],
        "prt": ["fiel", "fielst", "fiel", "fielen", "fielt", "fielen"],
        "p2": "gefallen",
        "ex": {
            "prs": ["Im Herbst *fallen* die Blätter von den Bäumen.", "En otoño caen las hojas de los árboles."],
            "prt": ["Das Glas *fiel* plötzlich vom Tisch.", "El vaso se cayó de repente de la mesa."],
            "prf": ["Er *ist* auf der Treppe gefallen.", "Él se ha caído en las escaleras."]
        }
    },
    "freuen": {
        "es": "alegrar / alegrarse (sich)",
        "lvl": "A2",
        "aux": "haben",
        "base": "freu-",
        "baseEs": "verbo regular",
        "case": "auf + Akk. (futuro) / über + Akk. (presente)",
        "caseEx": ["Ich *freue* mich ^auf den Urlaub^.", "Me alegro por (las próximas) vacaciones."],
        "prs": ["freue", "freust", "freut", "freuen", "freut", "freuen"],
        "prt": ["freute", "freutest", "freute", "freuten", "freutet", "freuten"],
        "p2": "gefreut",
        "ex": {
            "prs": ["Wir *freuen* uns sehr auf deinen Besuch.", "Nos alegramos mucho por tu visita."],
            "prt": ["Sie *freute* sich über die gute Nachricht.", "Ella se alegró por la buena noticia."],
            "prf": ["Ich *habe* mich riesig über das Geschenk gefreut.", "Me he alegrado muchísimo por el regalo."]
        }
    },
    "funktionieren": {
        "es": "funcionar",
        "lvl": "A2",
        "aux": "haben",
        "base": "funktionier-",
        "baseEs": "terminado en -ieren (sin ge-)",
        "case": "Sin objeto",
        "caseEx": ["Die Heizung *funktioniert* wieder.", "La calefacción vuelve a funcionar."],
        "prs": ["funktioniere", "funktionierst", "funktioniert", "funktionieren", "funktioniert", "funktionieren"],
        "prt": ["funktionierte", "funktioniertest", "funktionierte", "funktionierten", "funktioniertet", "funktionierten"],
        "p2": "funktioniert",
        "ex": {
            "prs": ["Der Aufzug *funktioniert* heute leider nicht.", "El ascensor lamentablemente hoy no funciona."],
            "prt": ["Mein Handy *funktionierte* gestern nicht richtig.", "Mi móvil ayer no funcionaba bien."],
            "prf": ["Alles *hat* perfekt funktioniert.", "Todo ha funcionado perfectamente."]
        }
    },
    "gewinnen": {
        "es": "ganar (premio / partido)",
        "lvl": "A2",
        "aux": "haben",
        "insep": "ge",
        "base": "winn-",
        "baseEs": "raíz fuerte (a → o, sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Unser Verein *gewinnt* ^das Spiel^.", "Nuestro club gana el partido."],
        "prs": ["gewinne", "gewinnst", "gewinnt", "gewinnen", "gewinnt", "gewinnen"],
        "prt": ["gewann", "gewannst", "gewann", "gewannen", "gewannt", "gewannen"],
        "p2": "gewonnen",
        "ex": {
            "prs": ["Wer *gewinnt* heute das Turnier?", "¿Quién gana hoy el torneo?"],
            "prt": ["Sie *gewann* den ersten Preis.", "Ella ganó el primer premio."],
            "prf": ["Durch den Kurs *habe* ich Sicherheit gewonnen.", "Con el curso he ganado seguridad."]
        }
    },
    "hoffen": {
        "es": "esperar (tener esperanza)",
        "lvl": "A2",
        "aux": "haben",
        "base": "hoff-",
        "baseEs": "verbo regular",
        "case": "auf + Akkusativ",
        "caseEx": ["Wir *hoffen* ^auf gutes Wetter^.", "Esperamos que haga buen tiempo."],
        "prs": ["hoffe", "hoffst", "hofft", "hoffen", "hofft", "hoffen"],
        "prt": ["hoffte", "hofftest", "hoffte", "hofften", "hofftet", "hofften"],
        "p2": "gehofft",
        "ex": {
            "prs": ["Ich *hoffe*, dass du bald gesund wirst.", "Espero que te recuperes pronto."],
            "prt": ["Alle *hofften* auf eine schnelle Lösung.", "Todos esperaban una solución rápida."],
            "prf": ["Darauf *haben* wir lange gehofft.", "Eso lo hemos esperado durante mucho tiempo."]
        }
    },
    "informieren": {
        "es": "informar / informarse (sich)",
        "lvl": "A2",
        "aux": "haben",
        "base": "informier-",
        "baseEs": "terminado en -ieren (sin ge-)",
        "case": "über + Akkusativ",
        "caseEx": ["Ich *informiere* mich ^über die Ausbildung^.", "Me informo sobre la formación profesional."],
        "prs": ["informiere", "informierst", "informiert", "informieren", "informiert", "informieren"],
        "prt": ["informierte", "informiertest", "informierte", "informierten", "informiertet", "informierten"],
        "p2": "informiert",
        "ex": {
            "prs": ["Der Chef *informiert* uns über die neue Regel.", "El jefe nos informa sobre la nueva regla."],
            "prt": ["Er *informierte* sich im Internet über die Miete.", "Él se informó en internet sobre el alquiler."],
            "prf": ["*Haben* Sie schon die Polizei informiert?", "¿Ya ha informado usted a la policía?"]
        }
    },
    "interessieren": {
        "es": "interesar / interesarse (sich)",
        "lvl": "A2",
        "aux": "haben",
        "base": "interessier-",
        "baseEs": "terminado en -ieren (sin ge-)",
        "case": "für + Akkusativ",
        "caseEx": ["Sie *interessiert* sich ^für Sprachen^.", "Ella se interesa por los idiomas."],
        "prs": ["interessiere", "interessierst", "interessiert", "interessieren", "interessiert", "interessieren"],
        "prt": ["interessierte", "interessiertest", "interessierte", "interessierten", "interessiertet", "interessierten"],
        "p2": "interessiert",
        "ex": {
            "prs": ["Ich *interessiere* mich sehr für Technik.", "Me intereso mucho por la tecnología."],
            "prt": ["Dieses Buch *interessierte* meinen Bruder.", "Este libro le interesó a mi hermano."],
            "prf": ["Er *hat* sich immer für Musik interessiert.", "Él siempre se ha interesado por la música."]
        }
    },
    "kümmern": {
        "es": "ocuparse de / cuidar (sich)",
        "lvl": "A2",
        "aux": "haben",
        "base": "kümmer-",
        "baseEs": "verbo regular",
        "case": "um + Akkusativ",
        "caseEx": ["Ich *kümmere* mich ^um den Vertrag^.", "Me ocupo del contrato."],
        "prs": ["kümmere", "kümmerst", "kümmert", "kümmern", "kümmert", "kümmern"],
        "prt": ["kümmerte", "kümmertest", "kümmerte", "kümmerten", "kümmertet", "kümmerten"],
        "p2": "gekümmert",
        "ex": {
            "prs": ["Wer *kümmert* sich am Wochenende um den Hund?", "¿Quién cuida del perro el fin de semana?"],
            "prt": ["Sie *kümmerte* sich um alle Dokumente.", "Ella se ocupó de todos los documentos."],
            "prf": ["Er *hat* sich sofort darum gekümmert.", "Él se ha ocupado de ello de inmediato."]
        }
    },
    "leihen": {
        "es": "prestar / pedir prestado",
        "lvl": "A2",
        "aux": "haben",
        "base": "leih-",
        "baseEs": "raíz fuerte (lieh / geliehen)",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Kannst du ~mir~ (Dat.) ^deinen Stift^ (Akk.) *leihen*?", "¿Me puedes prestar tu bolígrafo?"],
        "prs": ["leihe", "leihst", "leiht", "leihen", "leiht", "leihen"],
        "prt": ["lieh", "liehst", "lieh", "liehen", "lieht", "liehen"],
        "p2": "geliehen",
        "ex": {
            "prs": ["Ich *leihe* mir ein Buch aus der Bibliothek.", "Saco prestado un libro de la biblioteca."],
            "prt": ["Er *lieh* seinem Freund hundert Euro.", "Él le prestó cien euros a su amigo."],
            "prf": ["Sie *hat* mir ihren Regenschirm geliehen.", "Ella me ha prestado su paraguas."]
        }
    },
    "liefern": {
        "es": "entregar / suministrar",
        "lvl": "A2",
        "aux": "haben",
        "base": "liefer-",
        "baseEs": "verbo regular",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Die Firma *liefert* ^die Waschmaschine^.", "La empresa entrega la lavadora."],
        "prs": ["liefere", "lieferst", "liefert", "liefern", "liefert", "liefern"],
        "prt": ["lieferte", "liefertest", "lieferte", "lieferten", "liefertet", "lieferten"],
        "p2": "geliefert",
        "ex": {
            "prs": ["Wir *liefern* innerhalb von drei Tagen.", "Entregamos en un plazo de tres días."],
            "prt": ["Das Geschäft *lieferte* den Kühlschrank am Montag.", "La tienda entregó la nevera el lunes."],
            "prf": ["Der Fahrer *hat* das Paket schon geliefert.", "El repartidor ya ha entregado el paquete."]
        }
    },
    "lösen": {
        "es": "resolver / solucionar",
        "lvl": "A2",
        "aux": "haben",
        "base": "lös-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Gemeinsam *lösen* wir ^das Problem^.", "Juntos resolvemos el problema."],
        "prs": ["löse", "löst", "löst", "lösen", "löst", "lösen"],
        "prt": ["löste", "löstest", "löste", "lösten", "löstet", "lösten"],
        "p2": "gelöst",
        "ex": {
            "prs": ["Wie *löst* man diese Aufgabe am besten?", "¿Cómo se resuelve mejor este ejercicio?"],
            "prt": ["Er *löste* das Problem in zehn Minuten.", "Él resolvió el problema en diez minutos."],
            "prf": ["Wir *haben* den Fehler endlich gelöst.", "Por fin hemos resuelto el fallo."]
        }
    },
    "melden": {
        "es": "avisar / ponerse en contacto / inscribirse",
        "lvl": "A2",
        "aux": "haben",
        "base": "meld-",
        "baseEs": "raíz en -d (+e de apoyo)",
        "case": "bei + Dativ / Akkusativ",
        "caseEx": ["Ich *melde* mich ~bei dir~.", "Me pongo en contacto contigo."],
        "prs": ["melde", "meldest", "meldet", "melden", "meldet", "melden"],
        "prt": ["meldete", "meldetest", "meldete", "meldeten", "meldetet", "meldeten"],
        "p2": "gemeldet",
        "ex": {
            "prs": ["Ich *melde* mich morgen telefonisch bei Ihnen.", "Mañana me pongo en contacto con usted por teléfono."],
            "prt": ["Sie *meldete* den Unfall sofort der Polizei.", "Ella notificó el accidente enseguida a la policía."],
            "prf": ["*Hast* du dich schon für den Kurs angemeldet?", "¿Ya te has inscrito en el curso?"]
        }
    },
    "mieten": {
        "es": "alquilar (tomar en alquiler)",
        "lvl": "A2",
        "aux": "haben",
        "base": "miet-",
        "baseEs": "raíz en -t (+e de apoyo)",
        "case": "Akkusativ",
        "caseEx": ["Wir *mieten* ^eine kleine Wohnung^.", "Alquilamos un apartamento pequeño."],
        "prs": ["miete", "mietest", "mietet", "mieten", "mietet", "mieten"],
        "prt": ["mietete", "mietetest", "mietete", "mieteten", "mietetet", "mieteten"],
        "p2": "gemietet",
        "ex": {
            "prs": ["Im Urlaub *mieten* wir oft ein Auto.", "En vacaciones alquilamos a menudo un coche."],
            "prt": ["Sie *mietete* ein Zimmer mit Balkon.", "Ella alquiló una habitación con balcón."],
            "prf": ["*Habt* ihr schon eine Unterkunft gemietet?", "¿Ya habéis alquilado un alojamiento?"]
        }
    },
    "organisieren": {
        "es": "organizar",
        "lvl": "A2",
        "aux": "haben",
        "base": "organisier-",
        "baseEs": "terminado en -ieren (sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Sie *organisiert* ^den Umzug^.", "Ella organiza la mudanza."],
        "prs": ["organisiere", "organisierst", "organisiert", "organisieren", "organisiert", "organisieren"],
        "prt": ["organisierte", "organisiertest", "organisierte", "organisierten", "organisiertet", "organisierten"],
        "p2": "organisiert",
        "ex": {
            "prs": ["Wer *organisiert* die Feier am Freitag?", "¿Quién organiza la fiesta el viernes?"],
            "prt": ["Wir *organisierten* die ganze Reise selbst.", "Organizamos todo el viaje nosotros mismos."],
            "prf": ["Er *hat* das Treffen perfekt organisiert.", "Él ha organizado la reunión perfectamente."]
        }
    },
    "planen": {
        "es": "planear / planificar",
        "lvl": "A2",
        "aux": "haben",
        "base": "plan-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Wir *planen* ^unseren Sommerurlaub^.", "Planeamos nuestras vacaciones de verano."],
        "prs": ["plane", "planst", "plant", "planen", "plant", "planen"],
        "prt": ["plante", "plantest", "plante", "planten", "plantet", "planten"],
        "p2": "geplant",
        "ex": {
            "prs": ["Ich *plane* meine Woche am Sonntagabend.", "Planifico mi semana el domingo por la noche."],
            "prt": ["Die Firma *plante* ein neues Büro.", "La empresa planeó una oficina nueva."],
            "prf": ["Was *habt* ihr für morgen geplant?", "¿Qué habéis planeado para mañana?"]
        }
    },
    "prüfen": {
        "es": "comprobar / revisar / examinar",
        "lvl": "A2",
        "aux": "haben",
        "base": "prüf-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Der Arzt *prüft* ^meine Gesundheit^.", "El médico revisa mi salud."],
        "prs": ["prüfe", "prüfst", "prüft", "prüfen", "prüft", "prüfen"],
        "prt": ["prüfte", "prüftest", "prüfte", "prüften", "prüftet", "prüften"],
        "p2": "geprüft",
        "ex": {
            "prs": ["Bitte *prüfen* Sie noch einmal den Preis.", "Por favor, compruebe una vez más el precio."],
            "prt": ["Sie *prüfte* alle Zahlen auf der Rechnung.", "Ella revisó todos los números en la factura."],
            "prf": ["Ich *habe* den Text dreimal geprüft.", "He revisado el texto tres veces."]
        }
    },
    "reagieren": {
        "es": "reaccionar",
        "lvl": "A2",
        "aux": "haben",
        "base": "reagier-",
        "baseEs": "terminado en -ieren (sin ge-)",
        "case": "auf + Akkusativ",
        "caseEx": ["Er *reagiert* ruhig ^auf die Kritik^.", "Él reacciona tranquilo ante la crítica."],
        "prs": ["reagiere", "reagierst", "reagiert", "reagieren", "reagiert", "reagieren"],
        "prt": ["reagierte", "reagiertest", "reagierte", "reagierten", "reagiertet", "reagierten"],
        "p2": "reagiert",
        "ex": {
            "prs": ["Wie *reagiert* der Kunde auf das Angebot?", "¿Cómo reacciona el cliente ante la oferta?"],
            "prt": ["Sie *reagierte* sofort auf meine Nachricht.", "Ella reaccionó enseguida a mi mensaje."],
            "prf": ["Niemand *hat* auf den Tipp reagiert.", "Nadie ha reaccionado al consejo."]
        }
    },
    "reparieren": {
        "es": "reparar / arreglar",
        "lvl": "A2",
        "aux": "haben",
        "base": "reparier-",
        "baseEs": "terminado en -ieren (sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Der Techniker *repariert* ^den Aufzug^.", "El técnico repara el ascensor."],
        "prs": ["repariere", "reparierst", "repariert", "reparieren", "repariert", "reparieren"],
        "prt": ["reparierte", "repariertest", "reparierte", "reparierten", "repariertet", "reparierten"],
        "p2": "repariert",
        "ex": {
            "prs": ["Kann man dieses Handy noch *reparieren*?", "¿Se puede reparar todavía este móvil?"],
            "prt": ["Mein Vater *reparierte* das Fahrrad selbst.", "Mi padre arregló la bicicleta él mismo."],
            "prf": ["Man *hat* die Heizung gestern repariert.", "Han reparado la calefacción ayer."]
        }
    },
    "schicken": {
        "es": "enviar / mandar",
        "lvl": "A2",
        "aux": "haben",
        "base": "schick-",
        "baseEs": "verbo regular",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Ich *schicke* ~Ihnen~ (Dat.) ^den Lebenslauf^ (Akk.).", "Le envío a usted el currículum."],
        "prs": ["schicke", "schickst", "schickt", "schicken", "schickt", "schicken"],
        "prt": ["schickte", "schicktest", "schickte", "schickten", "schicktet", "schickten"],
        "p2": "geschickt",
        "ex": {
            "prs": ["*Schick* mir bitte die Quittung als Foto.", "Por favor, envíame el recibo en foto."],
            "prt": ["Sie *schickte* die Bewerbung per E-Mail.", "Ella envió la solicitud por correo."],
            "prf": ["Ich *habe* dir schon die Adresse geschickt.", "Ya te he enviado la dirección."]
        }
    },
    "sparen": {
        "es": "ahorrar",
        "lvl": "A2",
        "aux": "haben",
        "base": "spar-",
        "baseEs": "verbo regular",
        "case": "Akkusativ (für + Akk.)",
        "caseEx": ["Wir *sparen* ^Zeit und Geld^.", "Ahorramos tiempo y dinero."],
        "prs": ["spare", "sparst", "spart", "sparen", "spart", "sparen"],
        "prt": ["sparte", "spartest", "sparte", "sparten", "spartet", "sparten"],
        "p2": "gespart",
        "ex": {
            "prs": ["Er *spart* jeden Monat für eine Reise.", "Él ahorra cada mes para un viaje."],
            "prt": ["Durch die Monatskarte *sparten* wir viel Geld.", "Con el abono mensual ahorramos mucho dinero."],
            "prf": ["Sie *hat* genug für ein eigenes Auto gespart.", "Ella ha ahorrado suficiente para un coche propio."]
        }
    },
    "streiten": {
        "es": "discutir / pelearse (sich)",
        "lvl": "A2",
        "aux": "haben",
        "base": "streit-",
        "baseEs": "raíz fuerte (stritt / gestritten)",
        "case": "mit + Dativ / über + Akk.",
        "caseEx": ["Sie *streiten* sich ~mit dem Nachbarn~.", "Ellos discuten con el vecino."],
        "prs": ["streite", "streitest", "streitet", "streiten", "streitet", "streiten"],
        "prt": ["stritt", "strittst", "stritt", "stritten", "strittet", "stritten"],
        "p2": "gestritten",
        "ex": {
            "prs": ["Die Geschwister *streiten* selten miteinander.", "Los hermanos discuten rara vez entre sí."],
            "prt": ["Gestern *stritten* sie über die Miete.", "Ayer discutieron sobre el alquiler."],
            "prf": ["*Habt* ihr euch wegen des Geldes gestritten?", "¿Habéis discutido por el dinero?"]
        }
    },
    "teilnehmen": {
        "es": "participar",
        "lvl": "A2",
        "aux": "haben",
        "sep": "teil",
        "base": "nehmen",
        "baseEs": "tomar (e → i + mm)",
        "case": "an + Dativ",
        "caseEx": ["Ich *nehme* ~an dem Kurs~ ^teil^.", "Participo en el curso."],
        "prs": ["nehme teil", "nimmst teil", "nimmt teil", "nehmen teil", "nehmt teil", "nehmen teil"],
        "prt": ["nahm teil", "nahmst teil", "nahm teil", "nahmen teil", "nahmt teil", "nahmen teil"],
        "p2": "teilgenommen",
        "ex": {
            "prs": ["Alle Studenten *nehmen* an der Prüfung ^teil^.", "Todos los estudiantes participan en el examen."],
            "prt": ["Er *nahm* freiwillig an dem Projekt ^teil^.", "Él participó voluntariamente en el proyecto."],
            "prf": ["*Hast* du schon am Unterricht ^teil^genommen?", "¿Ya has participado en la clase?"]
        }
    },
    "telefonieren": {
        "es": "hablar por teléfono",
        "lvl": "A2",
        "aux": "haben",
        "base": "telefonier-",
        "baseEs": "terminado en -ieren (sin ge-)",
        "case": "mit + Dativ",
        "caseEx": ["Sie *telefoniert* ~mit ihrer Kundin~.", "Ella habla por teléfono con su clienta."],
        "prs": ["telefoniere", "telefonierst", "telefoniert", "telefonieren", "telefoniert", "telefonieren"],
        "prt": ["telefonierte", "telefoniertest", "telefonierte", "telefonierten", "telefoniertet", "telefonierten"],
        "p2": "telefoniert",
        "ex": {
            "prs": ["Ich *telefoniere* jeden Sonntag mit meiner Mutter.", "Hablo por teléfono con mi madre cada domingo."],
            "prt": ["Wir *telefonierten* eine halbe Stunde lang.", "Hablamos por teléfono durante media hora."],
            "prf": ["Er *hat* heute Morgen mit dem Chef telefoniert.", "Él ha hablado esta mañana con el jefe."]
        }
    },
    "träumen": {
        "es": "soñar",
        "lvl": "A2",
        "aux": "haben",
        "base": "träum-",
        "baseEs": "verbo regular",
        "case": "von + Dativ",
        "caseEx": ["Ich *träume* ~von einem Haus am Meer~.", "Sueño con una casa junto al mar."],
        "prs": ["träume", "träumst", "träumt", "träumen", "träumt", "träumen"],
        "prt": ["träumte", "träumtest", "träumte", "träumten", "träumtet", "träumten"],
        "p2": "geträumt",
        "ex": {
            "prs": ["Viele *träumen* von einer langen Reise.", "Muchos sueñan con un viaje largo."],
            "prt": ["Heute Nacht *träumte* ich von meiner Schule.", "Esta noche soñé con mi escuela."],
            "prf": ["Davon *habe* ich schon als Kind geträumt.", "Con eso he soñado ya desde niño."]
        }
    },
    "übernachten": {
        "es": "pasar la noche / alojarse",
        "lvl": "A2",
        "aux": "haben",
        "insep": "über",
        "base": "nacht-",
        "baseEs": "noche (sin ge-)",
        "case": "in / bei + Dativ",
        "caseEx": ["Wir *übernachten* ~in einem kleinen Hotel~.", "Nos alojamos en un hotel pequeño."],
        "prs": ["übernachte", "übernachtest", "übernachtet", "übernachten", "übernachtet", "übernachten"],
        "prt": ["übernachtete", "übernachtetest", "übernachtete", "übernachteten", "übernachtetet", "übernachteten"],
        "p2": "übernachtet",
        "ex": {
            "prs": ["Auf der Reise *übernachten* wir bei Freunden.", "En el viaje pasamos la noche en casa de amigos."],
            "prt": ["Er *übernachtete* direkt am Flughafen.", "Él pasó la noche justo en el aeropuerto."],
            "prf": ["Wo *habt* ihr in Wien übernachtet?", "¿Dónde os alojasteis en Viena?"]
        }
    },
    "übersetzen": {
        "es": "traducir",
        "lvl": "A2",
        "aux": "haben",
        "insep": "über",
        "base": "setzen",
        "baseEs": "poner (sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Sie *übersetzt* ^den Vertrag^ ins Spanische.", "Ella traduce el contrato al español."],
        "prs": ["übersetze", "übersetzt", "übersetzt", "übersetzen", "übersetzt", "übersetzen"],
        "prt": ["übersetzte", "übersetztest", "übersetzte", "übersetzten", "übersetztet", "übersetzten"],
        "p2": "übersetzt",
        "ex": {
            "prs": ["Dieses Programm *übersetzt* kurze Sätze genau.", "Este programa traduce frases cortas con exactitud."],
            "prt": ["Er *übersetzte* das Dokument für den Kunden.", "Él tradujo el documento para el cliente."],
            "prf": ["Ich *habe* den Artikel schon übersetzt.", "Ya he traducido el artículo."]
        }
    },
    "überweisen": {
        "es": "transferir (dinero)",
        "lvl": "A2",
        "aux": "haben",
        "insep": "über",
        "base": "weisen",
        "baseEs": "indicar (ei → ie, sin ge-)",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Ich *überweise* ~dem Vermieter~ (Dat.) ^die Miete^ (Akk.).", "Le transfiero el alquiler al casero."],
        "prs": ["überweise", "überweist", "überweist", "überweisen", "überweist", "überweisen"],
        "prt": ["überwies", "überwiesest", "überwies", "überwiesen", "überwiest", "überwiesen"],
        "p2": "überwiesen",
        "ex": {
            "prs": ["Wir *überweisen* die Rechnung immer pünktlich.", "Transferimos el pago de la factura siempre puntual."],
            "prt": ["Sie *überwies* das Gehalt am Monatsende.", "Ella transfirió el sueldo a fin de mes."],
            "prf": ["*Haben* Sie das Geld schon überwiesen?", "¿Ya ha transferido usted el dinero?"]
        }
    },
    "umziehen": {
        "es": "mudarse (de vivienda)",
        "lvl": "A2",
        "aux": "sein",
        "sep": "um",
        "base": "ziehen",
        "baseEs": "trasladarse (zog / gezogen)",
        "case": "in + Akkusativ / nach + Dativ",
        "caseEx": ["Wir *ziehen* ^in eine größere Wohnung^ ^um^.", "Nos mudamos a un apartamento más grande."],
        "prs": ["ziehe um", "ziehst um", "zieht um", "ziehen um", "zieht um", "ziehen um"],
        "prt": ["zog um", "zogst um", "zog um", "zogen um", "zogt um", "zogen um"],
        "p2": "umgezogen",
        "ex": {
            "prs": ["Nächsten Monat *ziehen* wir nach Köln ^um^.", "El próximo mes nos mudamos a Colonia."],
            "prt": ["Vor zwei Jahren *zog* er in den dritten Stock ^um^.", "Hace dos años él se mudó al tercer piso."],
            "prf": ["Sie *sind* gestern ^um^gezogen.", "Ellos se han mudado ayer."]
        }
    },
    "unterhalten": {
        "es": "conversar / entretenerse (sich)",
        "lvl": "A2",
        "aux": "haben",
        "insep": "unter",
        "base": "halten",
        "baseEs": "mantener (a → ä, sin ge-)",
        "case": "mit + Dativ / über + Akk.",
        "caseEx": ["Wir *unterhalten* uns ~mit den Nachbarn~.", "Conversamos con los vecinos."],
        "prs": ["unterhalte", "unterhältst", "unterhält", "unterhalten", "unterhaltet", "unterhalten"],
        "prt": ["unterhielt", "unterhieltst", "unterhielt", "unterhielten", "unterhieltet", "unterhielten"],
        "p2": "unterhalten",
        "ex": {
            "prs": ["Nach der Arbeit *unterhalten* wir uns im Café.", "Después del trabajo conversamos en la cafetería."],
            "prt": ["Er *unterhielt* sich lange mit der Chefin.", "Él conversó mucho rato con la jefa."],
            "prf": ["Wir *haben* uns sehr gut unterhalten.", "Hemos conversado / pasado muy buen rato."]
        }
    },
    "unterschreiben": {
        "es": "firmar",
        "lvl": "A2",
        "aux": "haben",
        "insep": "unter",
        "base": "schreiben",
        "baseEs": "escribir (ei → ie, sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Bitte *unterschreiben* Sie ^den Vertrag^.", "Por favor, firme el contrato."],
        "prs": ["unterschreibe", "unterschreibst", "unterschreibt", "unterschreiben", "unterschreibt", "unterschreiben"],
        "prt": ["unterschrieb", "unterschriebst", "unterschrieb", "unterschrieben", "unterschriebt", "unterschrieben"],
        "p2": "unterschrieben",
        "ex": {
            "prs": ["Ich *unterschreibe* die Erlaubnis gleich.", "Firmo el permiso ahora mismo."],
            "prt": ["Sie *unterschrieb* das Dokument mit einem blauen Stift.", "Ella firmó el documento con un bolígrafo azul."],
            "prf": ["*Hast* du die Quittung schon unterschrieben?", "¿Ya has firmado el recibo?"]
        }
    },
    "verbessern": {
        "es": "mejorar / corregir",
        "lvl": "A2",
        "aux": "haben",
        "insep": "ver",
        "base": "besser",
        "baseEs": "mejor (sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Ich *verbessere* ^meinen Wortschatz^.", "Mejoro mi vocabulario."],
        "prs": ["verbessere", "verbesserst", "verbessert", "verbessern", "verbessert", "verbessern"],
        "prt": ["verbesserte", "verbessertest", "verbesserte", "verbesserten", "verbessertet", "verbesserten"],
        "p2": "verbessert",
        "ex": {
            "prs": ["Durch Übung *verbesserst* du deine Aussprache.", "Con práctica mejoras tu pronunciación."],
            "prt": ["Der Lehrer *verbesserte* alle Fehler im Text.", "El profesor corrigió todos los errores del texto."],
            "prf": ["Sie *hat* ihr Deutsch deutlich verbessert.", "Ella ha mejorado notablemente su alemán."]
        }
    },
    "vereinbaren": {
        "es": "acordar / concertar (una cita)",
        "lvl": "A2",
        "aux": "haben",
        "insep": "ver",
        "base": "einbar-",
        "baseEs": "acuerdo (sin ge-)",
        "case": "Akkusativ (+ mit + Dativ)",
        "caseEx": ["Ich *vereinbare* ^einen Termin^ ~mit dem Arzt~.", "Concierto una cita con el médico."],
        "prs": ["vereinbare", "vereinbarst", "vereinbart", "vereinbaren", "vereinbart", "vereinbaren"],
        "prt": ["vereinbarte", "vereinbartest", "vereinbarte", "vereinbarten", "vereinbartet", "vereinbarten"],
        "p2": "vereinbart",
        "ex": {
            "prs": ["Wollen wir für Dienstag ein Treffen *vereinbaren*?", "¿Acordamos una reunión para el martes?"],
            "prt": ["Die Firma *vereinbarte* ein Gespräch mit mir.", "La empresa concertó una entrevista conmigo."],
            "prf": ["Wir *haben* schon einen Preis vereinbart.", "Ya hemos acordado un precio."]
        }
    },
    "vergleichen": {
        "es": "comparar",
        "lvl": "A2",
        "aux": "haben",
        "insep": "ver",
        "base": "gleich-",
        "baseEs": "igual (ei → i, sin ge-)",
        "case": "Akkusativ + mit + Dativ",
        "caseEx": ["Ich *vergleiche* ^die Preise^ ~mit dem Angebot~.", "Comparo los precios con la oferta."],
        "prs": ["vergleiche", "vergleichst", "vergleicht", "vergleichen", "vergleicht", "vergleichen"],
        "prt": ["verglich", "verglichst", "verglich", "verglichen", "verglicht", "verglichen"],
        "p2": "verglichen",
        "ex": {
            "prs": ["Vor dem Kauf *vergleicht* er verschiedene Modelle.", "Antes de comprar él compara distintos modelos."],
            "prt": ["Sie *verglich* die beiden Städte miteinander.", "Ella comparó ambas ciudades entre sí."],
            "prf": ["*Hast* du die Antworten schon verglichen?", "¿Ya has comparado las respuestas?"]
        }
    },
    "vermieten": {
        "es": "alquilar (dar en alquiler)",
        "lvl": "A2",
        "aux": "haben",
        "insep": "ver",
        "base": "mieten",
        "baseEs": "alquilar (sin ge-)",
        "case": "Akkusativ (+ an + Akk.)",
        "caseEx": ["Mein Nachbar *vermietet* ^eine Wohnung^.", "Mi vecino alquila un apartamento."],
        "prs": ["vermiete", "vermietest", "vermietet", "vermieten", "vermietet", "vermieten"],
        "prt": ["vermietete", "vermietetest", "vermietete", "vermieteten", "vermietetet", "vermieteten"],
        "p2": "vermietet",
        "ex": {
            "prs": ["Sie *vermietet* ein Zimmer an Studenten.", "Ella alquila una habitación a estudiantes."],
            "prt": ["Die Familie *vermietete* ihr altes Haus.", "La familia alquiló su casa antigua."],
            "prf": ["Er *hat* die Wohnung schon vermietet.", "Él ya ha alquilado el apartamento."]
        }
    },
    "versprechen": {
        "es": "prometer",
        "lvl": "A2",
        "aux": "haben",
        "insep": "ver",
        "base": "sprechen",
        "baseEs": "hablar (e → i, sin ge-)",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Ich *verspreche* ~dir~ (Dat.) ^eine Antwort^ (Akk.).", "Te prometo una respuesta."],
        "prs": ["verspreche", "versprichst", "verspricht", "versprechen", "versprecht", "versprechen"],
        "prt": ["versprach", "versprachst", "versprach", "versprachen", "verspracht", "versprachen"],
        "p2": "versprochen",
        "ex": {
            "prs": ["Er *verspricht* mir, pünktlich zu sein.", "Él me promete llegar puntual."],
            "prt": ["Sie *versprach* uns ihre Unterstützung.", "Ella nos prometió su apoyo."],
            "prf": ["Das *habe* ich fest versprochen.", "Eso lo he prometido firmemente."]
        }
    },
    "vorbereiten": {
        "es": "preparar / prepararse (sich)",
        "lvl": "A2",
        "aux": "haben",
        "sep": "vor",
        "base": "bereiten",
        "baseEs": "disponer (sin ge-)",
        "case": "Akkusativ / auf + Akk.",
        "caseEx": ["Ich *bereite* mich ^auf die Prüfung^ ^vor^.", "Me preparo para el examen."],
        "prs": ["bereite vor", "bereitest vor", "bereitet vor", "bereiten vor", "bereitet vor", "bereiten vor"],
        "prt": ["bereitete vor", "bereitetest vor", "bereitete vor", "bereiteten vor", "bereitetet vor", "bereiteten vor"],
        "p2": "vorbereitet",
        "ex": {
            "prs": ["Wir *bereiten* die Präsentation gemeinsam ^vor^.", "Preparamos la presentación juntos."],
            "prt": ["Er *bereitete* sich intensiv auf das Gespräch ^vor^.", "Él se preparó intensamente para la entrevista."],
            "prf": ["*Hast* du alles für die Reise ^vor^bereitet?", "¿Ya has preparado todo para el viaje?"]
        }
    },
    "vorschlagen": {
        "es": "proponer / sugerir",
        "lvl": "A2",
        "aux": "haben",
        "sep": "vor",
        "base": "schlagen",
        "baseEs": "golpear / proponer (a → ä)",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Ich *schlage* ~dir~ (Dat.) ^eine Pause^ (Akk.) ^vor^.", "Te sugiero una pausa."],
        "prs": ["schlage vor", "schlägst vor", "schlägt vor", "schlagen vor", "schlagt vor", "schlagen vor"],
        "prt": ["schlug vor", "schlugst vor", "schlug vor", "schlugen vor", "schlugt vor", "schlugen vor"],
        "p2": "vorgeschlagen",
        "ex": {
            "prs": ["Was *schlägst* du für heute Abend ^vor^?", "¿Qué propones para esta noche?"],
            "prt": ["Meine Kollegin *schlug* eine bessere Lösung ^vor^.", "Mi colega propuso una solución mejor."],
            "prf": ["Er *hat* uns einen neuen Termin ^vor^geschlagen.", "Él nos ha propuesto una nueva fecha."]
        }
    },
    "wechseln": {
        "es": "cambiar (dinero, ropa, tren)",
        "lvl": "A2",
        "aux": "haben",
        "base": "wechsel-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Ich *wechsle* ^das Geld^ in der Bank.", "Cambio el dinero en el banco."],
        "prs": ["wechsle", "wechselst", "wechselt", "wechseln", "wechselt", "wechseln"],
        "prt": ["wechselte", "wechseltest", "wechselte", "wechselten", "wechseltet", "wechselten"],
        "p2": "gewechselt",
        "ex": {
            "prs": ["Im nächsten Jahr *wechselt* er den Beruf.", "El año que viene él cambia de profesión."],
            "prt": ["Wir *wechselten* am Flughafen zwanzig Euro.", "Cambiamos veinte euros en el aeropuerto."],
            "prf": ["Sie *hat* vor Kurzem die Firma gewechselt.", "Ella ha cambiado hace poco de empresa."]
        }
    },
    "wünschen": {
        "es": "desear",
        "lvl": "A2",
        "aux": "haben",
        "base": "wünsch-",
        "baseEs": "verbo regular",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Ich *wünsche* ~dir~ (Dat.) ^viel Erfolg^ (Akk.).", "Te deseo mucho éxito."],
        "prs": ["wünsche", "wünschst", "wünscht", "wünschen", "wünscht", "wünschen"],
        "prt": ["wünschte", "wünschtest", "wünschte", "wünschten", "wünschtet", "wünschten"],
        "p2": "gewünscht",
        "ex": {
            "prs": ["Wir *wünschen* Ihnen einen schönen Urlaub.", "Le deseamos unas felices vacaciones."],
            "prt": ["Das Kind *wünschte* sich einen kleinen Hund.", "El niño deseaba un perrito."],
            "prf": ["*Hast* du dir etwas Besonderes gewünscht?", "¿Has pedido/deseado algo especial?"]
        }
    },
}

A2_ESSENTIALS = [
    # 2. Trabajo, educación y sociedad (35)
    {"w": "Ausbildung", "p": "NOUN", "g": "die", "pl": "die Ausbildungen", "es": "formación profesional"},
    {"w": "Bewerbung", "p": "NOUN", "g": "die", "pl": "die Bewerbungen", "es": "solicitud de empleo"},
    {"w": "Lebenslauf", "p": "NOUN", "g": "der", "pl": "die Lebensläufe", "es": "currículum vítae (CV)"},
    {"w": "Gehalt", "p": "NOUN", "g": "das", "pl": "die Gehälter", "es": "salario / sueldo"},
    {"w": "Erfahrung", "p": "NOUN", "g": "die", "pl": "die Erfahrungen", "es": "experiencia"},
    {"w": "Firma", "p": "NOUN", "g": "die", "pl": "die Firmen", "es": "empresa"},
    {"w": "Kunde", "p": "NOUN", "g": "der", "pl": "die Kunden", "es": "cliente (f.: die Kundin)"},
    {"w": "Kundin", "p": "NOUN", "g": "die", "pl": "die Kundinnen", "es": "clienta (m.: der Kunde)"},
    {"w": "Pause", "p": "NOUN", "g": "die", "pl": "die Pausen", "es": "pausa / descanso"},
    {"w": "Prüfung", "p": "NOUN", "g": "die", "pl": "die Prüfungen", "es": "examen / prueba"},
    {"w": "Zeugnis", "p": "NOUN", "g": "das", "pl": "die Zeugnisse", "es": "certificado / boletín de notas"},
    {"w": "Unterricht", "p": "NOUN", "g": "der", "pl": "solo Sg.", "es": "clase / enseñanza"},
    {"w": "Sprache", "p": "NOUN", "g": "die", "pl": "die Sprachen", "es": "idioma / lengua"},
    {"w": "Wörterbuch", "p": "NOUN", "g": "das", "pl": "die Wörterbücher", "es": "diccionario"},
    {"w": "Aufgabe", "p": "NOUN", "g": "die", "pl": "die Aufgaben", "es": "tarea / ejercicio"},
    {"w": "Fehler", "p": "NOUN", "g": "der", "pl": "die Fehler", "es": "error / fallo"},
    {"w": "Regel", "p": "NOUN", "g": "die", "pl": "die Regeln", "es": "regla / norma"},
    {"w": "Vertrag", "p": "NOUN", "g": "der", "pl": "die Verträge", "es": "contrato"},
    {"w": "Dokument", "p": "NOUN", "g": "das", "pl": "die Dokumente", "es": "documento"},
    {"w": "Ausweis", "p": "NOUN", "g": "der", "pl": "die Ausweise", "es": "documento de identidad"},
    {"w": "Unterschrift", "p": "NOUN", "g": "die", "pl": "die Unterschriften", "es": "firma"},
    {"w": "Erlaubnis", "p": "NOUN", "g": "die", "pl": "die Erlaubnisse", "es": "permiso"},
    {"w": "Gesetz", "p": "NOUN", "g": "das", "pl": "die Gesetze", "es": "ley"},
    {"w": "Verein", "p": "NOUN", "g": "der", "pl": "die Vereine", "es": "club / asociación"},
    {"w": "Nachricht", "p": "NOUN", "g": "die", "pl": "die Nachrichten", "es": "noticia / mensaje"},
    {"w": "Zeitung", "p": "NOUN", "g": "die", "pl": "die Zeitungen", "es": "periódico"},
    {"w": "Zeitschrift", "p": "NOUN", "g": "die", "pl": "die Zeitschriften", "es": "revista"},
    {"w": "Werbung", "p": "NOUN", "g": "die", "pl": "die Werbungen", "es": "publicidad / anuncio"},
    {"w": "Erfolg", "p": "NOUN", "g": "der", "pl": "die Erfolge", "es": "éxito"},
    {"w": "Ziel", "p": "NOUN", "g": "das", "pl": "die Ziele", "es": "meta / objetivo / destino"},
    {"w": "Meinung", "p": "NOUN", "g": "die", "pl": "die Meinungen", "es": "opinión"},
    {"w": "Idee", "p": "NOUN", "g": "die", "pl": "die Ideen", "es": "idea"},
    {"w": "Tipp", "p": "NOUN", "g": "der", "pl": "die Tipps", "es": "consejo / pista"},
    {"w": "Streit", "p": "NOUN", "g": "der", "pl": "die Streite", "es": "discusión / pelea"},
    {"w": "Nachbar", "p": "NOUN", "g": "der", "pl": "die Nachbarn", "es": "vecino (f.: die Nachbarin)"},
    {"w": "Nachbarin", "p": "NOUN", "g": "die", "pl": "die Nachbarinnen", "es": "vecina (m.: der Nachbar)"},
    {"w": "Gast", "p": "NOUN", "g": "der", "pl": "die Gäste", "es": "invitado / huésped"},
    # 3. Vida diaria, vivienda y transporte (35)
    {"w": "Miete", "p": "NOUN", "g": "die", "pl": "die Mieten", "es": "alquiler (renta mensual)"},
    {"w": "Nebenkosten", "p": "NOUN", "g": "die", "pl": "die Nebenkosten (solo Pl.)", "es": "gastos adicionales (luz, agua)"},
    {"w": "Heizung", "p": "NOUN", "g": "die", "pl": "die Heizungen", "es": "calefacción"},
    {"w": "Strom", "p": "NOUN", "g": "der", "pl": "solo Sg.", "es": "electricidad / corriente"},
    {"w": "Müll", "p": "NOUN", "g": "der", "pl": "solo Sg.", "es": "basura"},
    {"w": "Aufzug", "p": "NOUN", "g": "der", "pl": "die Aufzüge", "es": "ascensor (der Fahrstuhl)"},
    {"w": "Fahrstuhl", "p": "NOUN", "g": "der", "pl": "die Fahrstühle", "es": "ascensor (der Aufzug)"},
    {"w": "Treppe", "p": "NOUN", "g": "die", "pl": "die Treppen", "es": "escalera"},
    {"w": "Stock", "p": "NOUN", "g": "der", "pl": "die Stockwerke", "es": "piso / planta (de edificio)"},
    {"w": "Balkon", "p": "NOUN", "g": "der", "pl": "die Balkone", "es": "balcón"},
    {"w": "Keller", "p": "NOUN", "g": "der", "pl": "die Keller", "es": "sótano"},
    {"w": "Umzug", "p": "NOUN", "g": "der", "pl": "die Umzüge", "es": "mudanza"},
    {"w": "Maschine", "p": "NOUN", "g": "die", "pl": "die Maschinen", "es": "máquina"},
    {"w": "Waschmaschine", "p": "NOUN", "g": "die", "pl": "die Waschmaschinen", "es": "lavadora"},
    {"w": "Kühlschrank", "p": "NOUN", "g": "der", "pl": "die Kühlschränke", "es": "nevera / refrigerador"},
    {"w": "Herd", "p": "NOUN", "g": "der", "pl": "die Herde", "es": "cocina (estufa)"},
    {"w": "Geschirr", "p": "NOUN", "g": "das", "pl": "solo Sg.", "es": "vajilla / platos"},
    {"w": "Besteck", "p": "NOUN", "g": "das", "pl": "solo Sg.", "es": "cubiertos"},
    {"w": "Quittung", "p": "NOUN", "g": "die", "pl": "die Quittungen", "es": "recibo / ticket de compra"},
    {"w": "Konto", "p": "NOUN", "g": "das", "pl": "die Konten", "es": "cuenta bancaria"},
    {"w": "Karte", "p": "NOUN", "g": "die", "pl": "die Karten", "es": "tarjeta / mapa / menú"},
    {"w": "Barzahlung", "p": "NOUN", "g": "die", "pl": "die Barzahlungen", "es": "pago en efectivo"},
    {"w": "Verkehr", "p": "NOUN", "g": "der", "pl": "solo Sg.", "es": "tráfico / tránsito"},
    {"w": "Stau", "p": "NOUN", "g": "der", "pl": "die Staus", "es": "atasco / embotellamiento"},
    {"w": "Ampel", "p": "NOUN", "g": "die", "pl": "die Ampeln", "es": "semáforo"},
    {"w": "Kreuzung", "p": "NOUN", "g": "die", "pl": "die Kreuzungen", "es": "cruce / intersección"},
    {"w": "Brücke", "p": "NOUN", "g": "die", "pl": "die Brücken", "es": "puente"},
    {"w": "Führerschein", "p": "NOUN", "g": "der", "pl": "die Führerscheine", "es": "carnet / licencia de conducir"},
    {"w": "Unfall", "p": "NOUN", "g": "der", "pl": "die Unfälle", "es": "accidente"},
    {"w": "Polizei", "p": "NOUN", "g": "die", "pl": "solo Sg.", "es": "policía"},
    {"w": "Richtung", "p": "NOUN", "g": "die", "pl": "die Richtungen", "es": "dirección / sentido"},
    {"w": "Entfernung", "p": "NOUN", "g": "die", "pl": "die Entfernungen", "es": "distancia"},
    {"w": "Verspätung", "p": "NOUN", "g": "die", "pl": "die Verspätungen", "es": "retraso"},
    {"w": "Anschluss", "p": "NOUN", "g": "der", "pl": "die Anschlüsse", "es": "conexión (transporte/internet)"},
    {"w": "Unterkunft", "p": "NOUN", "g": "die", "pl": "die Unterkünfte", "es": "alojamiento"},
    {"w": "Sehenswürdigkeit", "p": "NOUN", "g": "die", "pl": "die Sehenswürdigkeiten", "es": "atracción turística"},
    # 4. Adjetivos nivel A2 (40)
    {"w": "aktuell", "p": "ADJ", "es": "actual"},
    {"w": "ähnlich", "p": "ADJ", "es": "similar / parecido (contrario: unterschiedlich)"},
    {"w": "angenehm", "p": "ADJ", "es": "agradable (contrario: unangenehm)"},
    {"w": "anstrengend", "p": "ADJ", "es": "agotador / extenuante"},
    {"w": "arbeitslos", "p": "ADJ", "es": "desempleado"},
    {"w": "aufgeregt", "p": "ADJ", "es": "nervioso / emocionado"},
    {"w": "bekannt", "p": "ADJ", "es": "conocido / famoso (contrario: unbekannt)"},
    {"w": "bequem", "p": "ADJ", "es": "cómodo (contrario: unbequem)"},
    {"w": "berühmt", "p": "ADJ", "es": "famoso / célebre"},
    {"w": "bestimmt", "p": "ADJ", "es": "determinado / seguro"},
    {"w": "deutlich", "p": "ADJ", "es": "claro / nítido (contrario: undeutlich)"},
    {"w": "direkt", "p": "ADJ", "es": "directo"},
    {"w": "ehrlich", "p": "ADJ", "es": "honesto / sincero (contrario: unehrlich)"},
    {"w": "eigen", "p": "ADJ", "es": "propio"},
    {"w": "eng", "p": "ADJ", "es": "estrecho / apretado (contrario: weit)"},
    {"w": "erfolgreich", "p": "ADJ", "es": "exitoso"},
    {"w": "ernst", "p": "ADJ", "es": "serio (contrario: lustig)"},
    {"w": "fleißig", "p": "ADJ", "es": "trabajador / aplicado (contrario: faul)"},
    {"w": "faul", "p": "ADJ", "es": "perezoso / vago (contrario: fleißig)"},
    {"w": "freiwillig", "p": "ADJ", "es": "voluntario"},
    {"w": "froh", "p": "ADJ", "es": "contento / alegre (contrario: traurig)"},
    {"w": "gefährlich", "p": "ADJ", "es": "peligroso (contrario: ungefährlich / sicher)"},
    {"w": "gemütlich", "p": "ADJ", "es": "acogedor (contrario: ungemütlich)"},
    {"w": "genau", "p": "ADJ", "es": "exacto / preciso (contrario: ungenau)"},
    {"w": "gemeinsam", "p": "ADJ", "es": "junto / en común"},
    {"w": "glücklich", "p": "ADJ", "es": "feliz (contrario: unglücklich)"},
    {"w": "hässlich", "p": "ADJ", "es": "feo (contrario: hübsch / schön)"},
    {"w": "hilfreich", "p": "ADJ", "es": "útil / servicial"},
    {"w": "höflich", "p": "ADJ", "es": "educado / cortés (contrario: unhöflich)"},
    {"w": "kaputt", "p": "ADJ", "es": "roto / estropeado (contrario: ganz / heil)"},
    {"w": "klug", "p": "ADJ", "es": "inteligente / listo (contrario: dumm)"},
    {"w": "kompliziert", "p": "ADJ", "es": "complicado (contrario: einfach)"},
    {"w": "lustig", "p": "ADJ", "es": "divertido / gracioso (contrario: langweilig / ernst)"},
    {"w": "mutig", "p": "ADJ", "es": "valiente (contrario: ängstlich)"},
    {"w": "neugierig", "p": "ADJ", "es": "curioso"},
    {"w": "normal", "p": "ADJ", "es": "normal"},
    {"w": "nützlich", "p": "ADJ", "es": "útil (contrario: nutzlos)"},
    {"w": "ordentlich", "p": "ADJ", "es": "ordenado (contrario: unordentlich)"},
    {"w": "praktisch", "p": "ADJ", "es": "práctico (contrario: unpraktisch)"},
    {"w": "zufrieden", "p": "ADJ", "es": "satisfecho / contento (contrario: unzufrieden)"},
    # 5. Conectores, preposiciones y adverbios A2 (30)
    {"w": "dass", "p": "WORD", "es": "que [Konj. Nebensatz, verbo al final]"},
    {"w": "wenn", "p": "WORD", "es": "si (condicional) / cuando [Konj. Nebensatz]"},
    {"w": "als", "p": "WORD", "es": "cuando (en el pasado puntual) [Konj. Nebensatz]"},
    {"w": "ob", "p": "WORD", "es": "si (duda / pregunta indirecta) [Konj. Nebensatz]"},
    {"w": "deshalb", "p": "WORD", "es": "por eso / por lo tanto [Konj.-Adv. Pos. 1 + Verbo]"},
    {"w": "trotzdem", "p": "WORD", "es": "sin embargo / a pesar de ello [Konj.-Adv. Pos. 1 + Verbo]"},
    {"w": "sonst", "p": "WORD", "es": "si no / de lo contrario [Konj.-Adv. Pos. 1 + Verbo]"},
    {"w": "denn", "p": "WORD", "es": "porque / ya que [Konj. Pos. 0]"},
    {"w": "sondern", "p": "WORD", "es": "sino (tras negación) [Konj. Pos. 0]"},
    {"w": "obwohl", "p": "WORD", "es": "aunque [Konj. Nebensatz, verbo al final]"},
    {"w": "gegenüber", "p": "WORD", "es": "enfrente de [+ Dat.]"},
    {"w": "außer", "p": "WORD", "es": "excepto / aparte de [+ Dat.]"},
    {"w": "innerhalb", "p": "WORD", "es": "dentro de (tiempo/espacio) [+ Gen. / Dat.]"},
    {"w": "außerhalb", "p": "WORD", "es": "fuera de [+ Gen. / Dat.]"},
    {"w": "statt", "p": "WORD", "es": "en lugar de (o anstatt) [+ Gen. / Dat.]"},
    {"w": "anstatt", "p": "WORD", "es": "en lugar de (o statt) [+ Gen. / Dat.]"},
    {"w": "trotz", "p": "WORD", "es": "a pesar de [+ Gen. / Dat.]"},
    {"w": "während", "p": "WORD", "es": "durante / mientras [+ Gen. / Dat. / Konj.]"},
    {"w": "wegen", "p": "WORD", "es": "a causa de / debido a [+ Gen. / Dat.]"},
    {"w": "überall", "p": "WORD", "es": "en todas partes (contrario: nirgends) [Adv.]"},
    {"w": "nirgends", "p": "WORD", "es": "en ninguna parte (contrario: überall) [Adv.]"},
    {"w": "meistens", "p": "WORD", "es": "la mayoría de las veces [Adv.]"},
    {"w": "mindestens", "p": "WORD", "es": "por lo menos / al menos (contrario: höchstens) [Adv.]"},
    {"w": "höchstens", "p": "WORD", "es": "como máximo (contrario: mindestens) [Adv.]"},
    {"w": "ungefähr", "p": "WORD", "es": "aproximadamente [Adv.]"},
    {"w": "besonders", "p": "WORD", "es": "especialmente [Adv.]"},
    {"w": "eigentlich", "p": "WORD", "es": "en realidad / de hecho [Adv.]"},
    {"w": "plötzlich", "p": "WORD", "es": "de repente [Adv.]"},
    {"w": "sofort", "p": "WORD", "es": "inmediatamente / enseguida [Adv.]"},
    {"w": "endlich", "p": "WORD", "es": "por fin / finalmente [Adv.]"},
    {"w": "wahrscheinlich", "p": "WORD", "es": "probablemente [Adv.]"},
]
