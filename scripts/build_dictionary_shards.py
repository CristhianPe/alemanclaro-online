"""Build compact per-letter JSON dictionary shards + global search index for alemanclaro-web."""

import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path

from vocab_a2 import A2_ESSENTIALS, VERIFIED_VERBS_A2
from vocab_enrichments import AUTO_FAMILIES, RICH_DETAILS, WORD_TOPICS
from vocab_part2 import A1_ESSENTIALS_PART2, VERIFIED_VERBS_PART2
from vocab_verbs_b1 import VERIFIED_VERBS_BATCH3

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "frontend" / "assets" / "dictionary_db.json"
OUT_DIR = ROOT / "alemanclaro-web" / "data"

BUCKET_MAP = {
    "ä": "ae",
    "ö": "oe",
    "ü": "ue",
}

VERIFIED_VERBS = {
    "anfangen": {
        "es": "empezar / comenzar",
        "lvl": "A1",
        "aux": "haben",
        "sep": "an",
        "base": "fangen",
        "baseEs": "atrapar / tomar",
        "case": "Akkusativ / mit + Dativ",
        "caseEx": ["Der Kurs *fängt* heute ^an^.", "El curso empieza hoy."],
        "prs": ["fange an", "fängst an", "fängt an", "fangen an", "fangt an", "fangen an"],
        "prt": ["fing an", "fingst an", "fing an", "fingen an", "fingt an", "fingen an"],
        "p2": "angefangen",
        "ex": {
            "prs": ["Der Unterricht *fängt* um neun Uhr ^an^.", "La clase empieza a las nueve."],
            "prt": ["Gestern *fing* ich mit dem Kurs ^an^.", "Ayer empecé con el curso."],
            "prf": ["Wir *haben* schon mit der Arbeit ^an^gefangen.", "Ya hemos empezado con el trabajo."]
        }
    },
    "anrufen": {
        "es": "llamar por teléfono",
        "lvl": "A1",
        "aux": "haben",
        "sep": "an",
        "base": "rufen",
        "baseEs": "llamar / gritar",
        "case": "Akkusativ",
        "caseEx": ["Ich *rufe* ^meinen Freund^ ^an^.", "Llamo a mi amigo."],
        "prs": ["rufe an", "rufst an", "ruft an", "rufen an", "ruft an", "rufen an"],
        "prt": ["rief an", "riefst an", "rief an", "riefen an", "rieft an", "riefen an"],
        "p2": "angerufen",
        "ex": {
            "prs": ["Ich *rufe* dich heute Abend ^an^.", "Te llamo esta noche."],
            "prt": ["Er *rief* gestern seinen Arzt ^an^.", "Él llamó ayer a su médico."],
            "prf": ["Wir *haben* meine Mutter schon ^an^gerufen.", "Ya hemos llamado a mi madre."]
        }
    },
    "arbeiten": {
        "es": "trabajar",
        "lvl": "A1",
        "aux": "haben",
        "base": "arbeit-",
        "baseEs": "raíz en -t (+e de apoyo)",
        "case": "Preposición + Dativ",
        "caseEx": ["Sie *arbeitet* ~in einem Büro~.", "Ella trabaja en una oficina."],
        "prs": ["arbeite", "arbeitest", "arbeitet", "arbeiten", "arbeitet", "arbeiten"],
        "prt": ["arbeitete", "arbeitetest", "arbeitete", "arbeiteten", "arbeitetet", "arbeiteten"],
        "p2": "gearbeitet",
        "ex": {
            "prs": ["Sie *arbeitet* von Montag bis Freitag.", "Ella trabaja de lunes a viernes."],
            "prt": ["Früher *arbeitete* ich in einer Bank.", "Antes yo trabajaba en un banco."],
            "prf": ["*Hast* du heute lange gearbeitet?", "¿Has trabajado mucho hoy?"]
        }
    },
    "aufstehen": {
        "es": "levantarse",
        "lvl": "A1",
        "aux": "sein",
        "sep": "auf",
        "base": "stehen",
        "baseEs": "estar de pie",
        "case": "Sin objeto (aux: sein)",
        "caseEx": ["Ich *stehe* um sieben Uhr ^auf^.", "Me levanto a las siete."],
        "prs": ["stehe auf", "stehst auf", "steht auf", "stehen auf", "steht auf", "stehen auf"],
        "prt": ["stand auf", "standst auf", "stand auf", "standen auf", "standet auf", "standen auf"],
        "p2": "aufgestanden",
        "ex": {
            "prs": ["Ich *stehe* jeden Tag um sieben Uhr ^auf^.", "Me levanto todos los días a las siete."],
            "prt": ["Am Sonntag *stand* er sehr spät ^auf^.", "El domingo él se levantó muy tarde."],
            "prf": ["Heute *bin* ich schon früh ^auf^gestanden.", "Hoy me he levantado temprano."]
        }
    },
    "bekommen": {
        "es": "recibir / obtener",
        "lvl": "A1",
        "aux": "haben",
        "insep": "be",
        "base": "kommen",
        "baseEs": "venir",
        "case": "Akkusativ",
        "caseEx": ["Ich *bekomme* ^einen Brief^.", "Recibo una carta."],
        "prs": ["bekomme", "bekommst", "bekommt", "bekommen", "bekommt", "bekommen"],
        "prt": ["bekam", "bekamst", "bekam", "bekamen", "bekamt", "bekamen"],
        "p2": "bekommen",
        "ex": {
            "prs": ["Du *bekommst* morgen eine Antwort.", "Mañana recibes una respuesta."],
            "prt": ["Er *bekam* ein Geschenk zum Geburtstag.", "Él recibió un regalo por su cumpleaños."],
            "prf": ["Wir *haben* heute gute Nachrichten bekommen.", "Hoy hemos recibido buenas noticias."]
        }
    },
    "bezahlen": {
        "es": "pagar",
        "lvl": "A1",
        "aux": "haben",
        "insep": "be",
        "base": "zahlen",
        "baseEs": "pagar",
        "case": "Akkusativ",
        "caseEx": ["Ich *bezahle* ^die Rechnung^.", "Pago la cuenta."],
        "prs": ["bezahle", "bezahlst", "bezahlt", "bezahlen", "bezahlt", "bezahlen"],
        "prt": ["bezahlte", "bezahltest", "bezahlte", "bezahlten", "bezahltet", "bezahlten"],
        "p2": "bezahlt",
        "ex": {
            "prs": ["Wir *bezahlen* die Rechnung zusammen.", "Pagamos la cuenta juntos."],
            "prt": ["Sie *bezahlte* den Kaffee mit Karte.", "Ella pagó el café con tarjeta."],
            "prf": ["*Haben* Sie schon alles bezahlt?", "¿Ya ha pagado usted todo?"]
        }
    },
    "bleiben": {
        "es": "quedarse / permanecer",
        "lvl": "A2",
        "aux": "sein",
        "base": "bleib-",
        "baseEs": "raíz fuerte (ei → ie)",
        "case": "Nominativ / Dativ de lugar",
        "caseEx": ["Wir *bleiben* ~in dieser Stadt~.", "Nos quedamos en esta ciudad."],
        "prs": ["bleibe", "bleibst", "bleibt", "bleiben", "bleibt", "bleiben"],
        "prt": ["blieb", "bliebst", "blieb", "blieben", "bliebt", "blieben"],
        "p2": "geblieben",
        "ex": {
            "prs": ["Heute *bleibe* ich zu Hause.", "Hoy me quedo en casa."],
            "prt": ["Wir *blieben* drei Tage in München.", "Nos quedamos tres días en Múnich."],
            "prf": ["Sie *ist* bis zum Ende geblieben.", "Ella se ha quedado hasta el final."]
        }
    },
    "brauchen": {
        "es": "necesitar",
        "lvl": "A1",
        "aux": "haben",
        "base": "brauch-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Ich *brauche* ^einen Stift^.", "Necesito un bolígrafo."],
        "prs": ["brauche", "brauchst", "braucht", "brauchen", "braucht", "brauchen"],
        "prt": ["brauchte", "brauchtest", "brauchte", "brauchten", "brauchtet", "brauchten"],
        "p2": "gebraucht",
        "ex": {
            "prs": ["Wir *brauchen* mehr Zeit für die Aufgabe.", "Necesitamos más tiempo para la tarea."],
            "prt": ["Gestern *brauchte* er meine Hilfe.", "Ayer él necesitó mi ayuda."],
            "prf": ["Ich *habe* das Wörterbuch oft gebraucht.", "He necesitado el diccionario muchas veces."]
        }
    },
    "bringen": {
        "es": "traer / llevar",
        "lvl": "A1",
        "aux": "haben",
        "base": "bring-",
        "baseEs": "verbo mixto (brachte)",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Ich *bringe* ~dir~ (Dat.) ^einen Kaffee^ (Akk.).", "Te traigo un café."],
        "prs": ["bringe", "bringst", "bringt", "bringen", "bringt", "bringen"],
        "prt": ["brachte", "brachtest", "brachte", "brachten", "brachtet", "brachten"],
        "p2": "gebracht",
        "ex": {
            "prs": ["Ich *bringe* dir gleich die Rechnung.", "Ahora mismo te traigo la cuenta."],
            "prt": ["Der Kellner *brachte* zwei Gläser Wasser.", "El camarero trajo dos vasos de agua."],
            "prf": ["Er *hat* Blumen für seine Mutter gebracht.", "Él ha traído flores para su madre."]
        }
    },
    "denken": {
        "es": "pensar",
        "lvl": "A1",
        "aux": "haben",
        "base": "denk-",
        "baseEs": "verbo mixto (dachte)",
        "case": "an + Akkusativ",
        "caseEx": ["Ich *denke* ^an den Termin^.", "Pienso en la cita."],
        "prs": ["denke", "denkst", "denkt", "denken", "denkt", "denken"],
        "prt": ["dachte", "dachtest", "dachte", "dachten", "dachtet", "dachten"],
        "p2": "gedacht",
        "ex": {
            "prs": ["Ich *denke*, dass die Idee gut ist.", "Pienso que la idea es buena."],
            "prt": ["Er *dachte* lange über die Frage nach.", "Él pensó mucho sobre la pregunta."],
            "prf": ["*Hast* du an den Schlüssel gedacht?", "¿Has pensado en la llave?"]
        }
    },
    "einkaufen": {
        "es": "hacer compras",
        "lvl": "A1",
        "aux": "haben",
        "sep": "ein",
        "base": "kaufen",
        "baseEs": "comprar",
        "case": "Akkusativ (opcional)",
        "caseEx": ["Sie *kauft* ^frisches Obst^ ^ein^.", "Ella compra fruta fresca."],
        "prs": ["kaufe ein", "kaufst ein", "kauft ein", "kaufen ein", "kauft ein", "kaufen ein"],
        "prt": ["kaufte ein", "kauftest ein", "kaufte ein", "kauften ein", "kauftet ein", "kauften ein"],
        "p2": "eingekauft",
        "ex": {
            "prs": ["Wir *kaufen* samstags im Supermarkt ^ein^.", "Compramos los sábados en el supermercado."],
            "prt": ["Gestern *kaufte* sie frisches Gemüse ^ein^.", "Ayer ella compró verduras frescas."],
            "prf": ["*Hast* du schon für das Abendessen ^ein^gekauft?", "¿Ya hiciste las compras para la cena?"]
        }
    },
    "erzählen": {
        "es": "contar (una historia) / narrar",
        "lvl": "A1",
        "aux": "haben",
        "insep": "er",
        "base": "zählen",
        "baseEs": "contar",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Sie *erzählt* ~mir~ (Dat.) ^eine Geschichte^ (Akk.).", "Ella me cuenta una historia."],
        "prs": ["erzähle", "erzählst", "erzählt", "erzählen", "erzählt", "erzählen"],
        "prt": ["erzählte", "erzähltest", "erzählte", "erzählten", "erzähltet", "erzählten"],
        "p2": "erzählt",
        "ex": {
            "prs": ["Mein Opa *erzählt* oft von früher.", "Mi abuelo cuenta a menudo historias de antes."],
            "prt": ["Sie *erzählte* uns alles über ihre Reise.", "Ella nos contó todo sobre su viaje."],
            "prf": ["Was *hat* er dir gestern erzählt?", "¿Qué te ha contado él ayer?"]
        }
    },
    "essen": {
        "es": "comer",
        "lvl": "A1",
        "aux": "haben",
        "base": "ess-",
        "baseEs": "cambio vocálico e → i",
        "case": "Akkusativ",
        "caseEx": ["Ich *esse* ^einen Apfel^.", "Me como una manzana."],
        "prs": ["esse", "isst", "isst", "essen", "esst", "essen"],
        "prt": ["aß", "aßest", "aß", "aßen", "aßt", "aßen"],
        "p2": "gegessen",
        "ex": {
            "prs": ["Er *isst* mittags warm in der Kantine.", "Él come caliente al mediodía en el comedor."],
            "prt": ["Gestern *aß* ich eine Suppe.", "Ayer comí una sopa."],
            "prf": ["*Habt* ihr heute schon zu Mittag gegessen?", "¿Ya habéis almorzado hoy?"]
        }
    },
    "fahren": {
        "es": "conducir / ir en vehículo",
        "lvl": "A1",
        "aux": "sein",
        "base": "fahr-",
        "baseEs": "cambio vocálico a → ä",
        "case": "Akkusativ / mit + Dativ",
        "caseEx": ["Er *fährt* ^den Wagen^ / ~mit dem Zug~.", "Él conduce el coche / va en tren."],
        "prs": ["fahre", "fährst", "fährt", "fahren", "fahrt", "fahren"],
        "prt": ["fuhr", "fuhrst", "fuhr", "fuhren", "fuhrt", "fuhren"],
        "p2": "gefahren",
        "ex": {
            "prs": ["Sie *fährt* jeden Morgen mit dem Fahrrad.", "Ella va en bicicleta todas las mañanas."],
            "prt": ["Letztes Jahr *fuhren* wir nach Österreich.", "El año pasado viajamos a Austria."],
            "prf": ["*Bist* du schon einmal mit dem ICE gefahren?", "¿Has viajado alguna vez en tren ICE?"]
        }
    },
    "finden": {
        "es": "encontrar / opinar",
        "lvl": "A1",
        "aux": "haben",
        "base": "find-",
        "baseEs": "raíz fuerte (i → a → u)",
        "case": "Akkusativ",
        "caseEx": ["Ich *finde* ^den Schlüssel^ nicht.", "No encuentro la llave."],
        "prs": ["finde", "findest", "findet", "finden", "findet", "finden"],
        "prt": ["fand", "fandest", "fand", "fanden", "fandet", "fanden"],
        "p2": "gefunden",
        "ex": {
            "prs": ["Ich *finde* die Erklärung sehr klar.", "Encuentro la explicación muy clara."],
            "prt": ["Er *fand* sofort eine gute Lösung.", "Él encontró enseguida una buena solución."],
            "prf": ["Wir *haben* den Bahnhof endlich gefunden.", "Por fin hemos encontrado la estación."]
        }
    },
    "geben": {
        "es": "dar / haber (es gibt)",
        "lvl": "A1",
        "aux": "haben",
        "base": "geb-",
        "baseEs": "cambio vocálico e → i",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Es *gibt* ^einen neuen Kurs^.", "Hay un curso nuevo."],
        "prs": ["gebe", "gibst", "gibt", "geben", "gebt", "geben"],
        "prt": ["gab", "gabst", "gab", "gaben", "gabt", "gaben"],
        "p2": "gegeben",
        "ex": {
            "prs": ["Es *gibt* heute einen neuen Kurs.", "Hoy hay un curso nuevo."],
            "prt": ["Sie *gab* mir ihre Telefonnummer.", "Ella me dio su número de teléfono."],
            "prf": ["Es *hat* gestern viel Regen gegeben.", "Ayer hubo mucha lluvia."]
        }
    },
    "gehen": {
        "es": "ir (a pie) / funcionar",
        "lvl": "A1",
        "aux": "sein",
        "base": "geh-",
        "baseEs": "raíz fuerte (ging / gegangen)",
        "case": "Dativ (en 'Wie geht es?')",
        "caseEx": ["Wie *geht* es ~dir~? — Es *geht* ~mir~ gut.", "¿Cómo te va? — Me va bien."],
        "prs": ["gehe", "gehst", "geht", "gehen", "geht", "gehen"],
        "prt": ["ging", "gingst", "ging", "gingen", "gingt", "gingen"],
        "p2": "gegangen",
        "ex": {
            "prs": ["Ich *gehe* jeden Tag zu Fuß zur Arbeit.", "Voy a pie al trabajo todos los días."],
            "prt": ["Gestern *ging* er früh ins Bett.", "Ayer él se fue temprano a la cama."],
            "prf": ["Wir *sind* zusammen in den Park gegangen.", "Hemos ido juntos al parque."]
        }
    },
    "glauben": {
        "es": "creer",
        "lvl": "A1",
        "aux": "haben",
        "base": "glaub-",
        "baseEs": "verbo regular",
        "case": "Dativ (persona) / Akkusativ (cosa)",
        "caseEx": ["Ich *glaube* ~dir~ (Dat.) ^das Wort^ (Akk.).", "Te creo esa palabra."],
        "prs": ["glaube", "glaubst", "glaubt", "glauben", "glaubt", "glauben"],
        "prt": ["glaubte", "glaubtest", "glaubte", "glaubten", "glaubtet", "glaubten"],
        "p2": "geglaubt",
        "ex": {
            "prs": ["Ich *glaube*, dass er heute kommt.", "Creo que él viene hoy."],
            "prt": ["Niemand *glaubte* diese Geschichte.", "Nadie creyó esa historia."],
            "prf": ["Das *habe* ich sofort geglaubt.", "Eso lo creí enseguida."]
        }
    },
    "haben": {
        "es": "tener / auxiliar de Perfekt",
        "lvl": "A1",
        "aux": "haben",
        "base": "hab-",
        "baseEs": "verbo auxiliar clave",
        "case": "Akkusativ",
        "caseEx": ["Ich *habe* ^einen Termin^.", "Tengo una cita."],
        "prs": ["habe", "hast", "hat", "haben", "habt", "haben"],
        "prt": ["hatte", "hattest", "hatte", "hatten", "hattet", "hatten"],
        "p2": "gehabt",
        "ex": {
            "prs": ["*Hast* du morgen Zeit für ein Treffen?", "¿Tienes tiempo mañana para una reunión?"],
            "prt": ["Letzte Woche *hatte* ich viel Arbeit.", "La semana pasada tuve mucho trabajo."],
            "prf": ["Wir *haben* gestern viel Glück gehabt.", "Ayer tuvimos mucha suerte."]
        }
    },
    "hassen": {
        "es": "odiar",
        "lvl": "A1",
        "aux": "haben",
        "base": "hass-",
        "baseEs": "verbo regular (-ss-)",
        "case": "Akkusativ",
        "caseEx": ["Ich *hasse* ^den Regen^ am Montag.", "Odio la lluvia los lunes."],
        "prs": ["hasse", "hasst", "hasst", "hassen", "hasst", "hassen"],
        "prt": ["hasste", "hasstest", "hasste", "hassten", "hasstet", "hassten"],
        "p2": "gehasst",
        "ex": {
            "prs": ["Er *hasst* es, früh aufzustehen.", "Él odia levantarse temprano."],
            "prt": ["Früher *hasste* ich lange Warteschlangen.", "Antes yo odiaba las filas largas."],
            "prf": ["Sie *hat* diesen Fehler immer gehasst.", "Ella siempre ha odiado ese error."]
        }
    },
    "helfen": {
        "es": "ayudar",
        "lvl": "A1",
        "aux": "haben",
        "base": "helf-",
        "baseEs": "cambio vocálico e → i",
        "case": "Dativ",
        "caseEx": ["Ich *helfe* ~dem Mann~ / ~dir~.", "Ayudo al señor / te ayudo."],
        "prs": ["helfe", "hilfst", "hilft", "helfen", "helft", "helfen"],
        "prt": ["half", "halfst", "half", "halfen", "halft", "halfen"],
        "p2": "geholfen",
        "ex": {
            "prs": ["*Kannst* du mir bitte kurz helfen?", "¿Puedes ayudarme un momento por favor?"],
            "prt": ["Er *half* der Nachbarin mit den Taschen.", "Él ayudó a la vecina con las bolsas."],
            "prf": ["Sie *hat* ihrem Bruder sehr geholfen.", "Ella ha ayudado mucho a su hermano."]
        }
    },
    "hören": {
        "es": "oír / escuchar",
        "lvl": "A1",
        "aux": "haben",
        "base": "hör-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Ich *höre* ^gute Musik^.", "Oigo buena música."],
        "prs": ["höre", "hörst", "hört", "hören", "hört", "hören"],
        "prt": ["hörte", "hörtest", "hörte", "hörten", "hörtet", "hörten"],
        "p2": "gehört",
        "ex": {
            "prs": ["*Hörst* du das Geräusch draußen?", "¿Oyes ese ruido afuera?"],
            "prt": ["Gestern *hörte* ich ein interessantes Lied.", "Ayer oí una canción interesante."],
            "prf": ["Ich *habe* die Nachricht im Radio gehört.", "He oído la noticia en la radio."]
        }
    },
    "kaufen": {
        "es": "comprar",
        "lvl": "A1",
        "aux": "haben",
        "base": "kauf-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Er *kauft* ^ein neues Buch^.", "Él compra un libro nuevo."],
        "prs": ["kaufe", "kaufst", "kauft", "kaufen", "kauft", "kaufen"],
        "prt": ["kaufte", "kauftest", "kaufte", "kauften", "kauftet", "kauften"],
        "p2": "gekauft",
        "ex": {
            "prs": ["Ich *kaufe* heute frisches Brot.", "Hoy compro pan fresco."],
            "prt": ["Sie *kaufte* gestern eine blaue Tasche.", "Ayer ella compró una bolsa azul."],
            "prf": ["*Hast* du schon ein Ticket gekauft?", "¿Ya has comprado un boleto?"]
        }
    },
    "kennen": {
        "es": "conocer (personas o lugares)",
        "lvl": "A1",
        "aux": "haben",
        "base": "kenn-",
        "baseEs": "verbo mixto (kannte)",
        "case": "Akkusativ",
        "caseEx": ["Ich *kenne* ^deinen Bruder^.", "Conozco a tu hermano."],
        "prs": ["kenne", "kennst", "kennt", "kennen", "kennt", "kennen"],
        "prt": ["kannte", "kanntest", "kannte", "kannten", "kanntet", "kannten"],
        "p2": "gekannt",
        "ex": {
            "prs": ["*Kennst* du ein gutes Restaurant hier?", "¿Conoces un buen restaurante por aquí?"],
            "prt": ["Er *kannte* niemanden in dieser Stadt.", "Él no conocía a nadie en esa ciudad."],
            "prf": ["Ich *habe* sie schon seit Jahren gekannt.", "La he conocido desde hace años."]
        }
    },
    "kochen": {
        "es": "cocinar",
        "lvl": "A1",
        "aux": "haben",
        "base": "koch-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Wir *kochen* ^eine Suppe^.", "Cocinamos una sopa."],
        "prs": ["koche", "kochst", "kocht", "kochen", "kocht", "kochen"],
        "prt": ["kochte", "kochtest", "kochte", "kochten", "kochtet", "kochten"],
        "p2": "gekocht",
        "ex": {
            "prs": ["Heute *koche* ich Nudeln mit Gemüse.", "Hoy cocino pasta con verduras."],
            "prt": ["Am Sonntag *kochte* mein Vater für alle.", "El domingo mi padre cocinó para todos."],
            "prf": ["*Hast* du heute Abend schon gekocht?", "¿Ya cocinaste esta noche?"]
        }
    },
    "kommen": {
        "es": "venir / llegar",
        "lvl": "A1",
        "aux": "sein",
        "base": "komm-",
        "baseEs": "raíz fuerte (kam / gekommen)",
        "case": "aus + Dativ / nach + Dativ",
        "caseEx": ["Ich *komme* ~aus Spanien~.", "Vengo de España."],
        "prs": ["komme", "kommst", "kommt", "kommen", "kommt", "kommen"],
        "prt": ["kam", "kamst", "kam", "kamen", "kamt", "kamen"],
        "p2": "gekommen",
        "ex": {
            "prs": ["Woher *kommst* du heute?", "¿De dónde vienes hoy?"],
            "prt": ["Der Zug *kam* fünf Minuten zu spät.", "El tren llegó cinco minutos tarde."],
            "prf": ["Sie *ist* pünktlich zum Unterricht gekommen.", "Ella ha llegado puntual a clase."]
        }
    },
    "können": {
        "es": "poder (habilidad / saber hacer)",
        "lvl": "A1",
        "aux": "haben",
        "base": "könn-",
        "baseEs": "verbo modal",
        "case": "Infinitivo al final / Akkusativ",
        "caseEx": ["Ich *kann* ^einen Satz^ schreiben.", "Puedo escribir una frase."],
        "prs": ["kann", "kannst", "kann", "können", "könnt", "können"],
        "prt": ["konnte", "konntest", "konnte", "konnten", "konntet", "konnten"],
        "p2": "gekonnt",
        "ex": {
            "prs": ["Ich *kann* heute leider nicht kommen.", "Hoy lamentablemente no puedo venir."],
            "prt": ["Gestern *konnte* er das Problem lösen.", "Ayer él pudo resolver el problema."],
            "prf": ["Das *habe* ich früher nicht gekonnt.", "Antes yo no sabía hacer eso."]
        }
    },
    "laufen": {
        "es": "correr / caminar",
        "lvl": "A1",
        "aux": "sein",
        "base": "lauf-",
        "baseEs": "cambio vocálico au → äu",
        "case": "Sin objeto (aux: sein)",
        "caseEx": ["Er *läuft* ~im Park~.", "Él corre en el parque."],
        "prs": ["laufe", "läufst", "läuft", "laufen", "lauft", "laufen"],
        "prt": ["lief", "liefst", "lief", "liefen", "lieft", "liefen"],
        "p2": "gelaufen",
        "ex": {
            "prs": ["Er *läuft* jeden Morgen fünf Kilometer.", "Él corre cinco kilómetros cada mañana."],
            "prt": ["Wir *liefen* schnell zum Bahnhof.", "Corrimos rápido hacia la estación."],
            "prf": ["Sie *ist* durch den ganzen Park gelaufen.", "Ella ha corrido por todo el parque."]
        }
    },
    "leben": {
        "es": "vivir (estar vivo / habitar)",
        "lvl": "A1",
        "aux": "haben",
        "base": "leb-",
        "baseEs": "verbo regular",
        "case": "in + Dativ",
        "caseEx": ["Meine Familie *lebt* ~in Lima~.", "Mi familia vive en Lima."],
        "prs": ["lebe", "lebst", "lebt", "leben", "lebt", "leben"],
        "prt": ["lebte", "lebtest", "lebte", "lebten", "lebtet", "lebten"],
        "p2": "gelebt",
        "ex": {
            "prs": ["Sie *lebt* seit drei Jahren in Hamburg.", "Ella vive desde hace tres años en Hamburgo."],
            "prt": ["Meine Großeltern *lebten* auf dem Land.", "Mis abuelos vivían en el campo."],
            "prf": ["Er *hat* lange im Ausland gelebt.", "Él ha vivido mucho tiempo en el extranjero."]
        }
    },
    "lernen": {
        "es": "aprender / estudiar",
        "lvl": "A1",
        "aux": "haben",
        "base": "lern-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Wir *lernen* ^die deutsche Sprache^.", "Aprendemos el idioma alemán."],
        "prs": ["lerne", "lernst", "lernt", "lernen", "lernt", "lernen"],
        "prt": ["lernte", "lerntest", "lernte", "lernten", "lerntet", "lernten"],
        "p2": "gelernt",
        "ex": {
            "prs": ["Ich *lerne* jeden Tag zehn neue Wörter.", "Aprendo diez palabras nuevas cada día."],
            "prt": ["Im Sommer *lernte* sie intensiv Deutsch.", "En verano ella estudió alemán intensivamente."],
            "prf": ["Wir *haben* heute viel Neues gelernt.", "Hoy hemos aprendido muchas cosas nuevas."]
        }
    },
    "lesen": {
        "es": "leer",
        "lvl": "A1",
        "aux": "haben",
        "base": "les-",
        "baseEs": "cambio vocálico e → ie",
        "case": "Akkusativ",
        "caseEx": ["Er *liest* ^einen Artikel^.", "Él lee un artículo."],
        "prs": ["lese", "liest", "liest", "lesen", "lest", "lesen"],
        "prt": ["las", "lasest", "las", "lasen", "last", "lasen"],
        "p2": "gelesen",
        "ex": {
            "prs": ["*Liest* du morgens die Nachrichten?", "¿Lees las noticias por la mañana?"],
            "prt": ["Er *las* den Brief zweimal.", "Él leyó la carta dos veces."],
            "prf": ["Ich *habe* diesen Roman schon gelesen.", "Ya he leído esta novela."]
        }
    },
    "lieben": {
        "es": "amar / encantar",
        "lvl": "A1",
        "aux": "haben",
        "base": "lieb-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Sie *liebt* ^ihren Beruf^.", "Ella ama su profesión."],
        "prs": ["liebe", "liebst", "liebt", "lieben", "liebt", "lieben"],
        "prt": ["liebte", "liebtest", "liebte", "liebten", "liebtet", "liebten"],
        "p2": "geliebt",
        "ex": {
            "prs": ["Ich *liebe* frischen Kaffee am Morgen.", "Me encanta el café fresco por la mañana."],
            "prt": ["Die Kinder *liebten* diese Geschichte.", "A los niños les encantaba esa historia."],
            "prf": ["Er *hat* seine Heimat immer geliebt.", "Él siempre ha amado su tierra."]
        }
    },
    "machen": {
        "es": "hacer",
        "lvl": "A1",
        "aux": "haben",
        "base": "mach-",
        "baseEs": "verbo regular modelo",
        "case": "Akkusativ",
        "caseEx": ["Wir *machen* ^einen Kurs^.", "Hacemos un curso."],
        "prs": ["mache", "machst", "macht", "machen", "macht", "machen"],
        "prt": ["machte", "machtest", "machte", "machten", "machtet", "machten"],
        "p2": "gemacht",
        "ex": {
            "prs": ["Was *machst* du heute Nachmittag?", "¿Qué haces hoy por la tarde?"],
            "prt": ["Sie *machte* eine kurze Pause.", "Ella hizo una pausa breve."],
            "prf": ["Wir *haben* alle Übungen gemacht.", "Hemos hecho todos los ejercicios."]
        }
    },
    "mitkommen": {
        "es": "acompañar / venir con",
        "lvl": "A1",
        "aux": "sein",
        "sep": "mit",
        "base": "kommen",
        "baseEs": "venir",
        "case": "Sin objeto directo (aux: sein)",
        "caseEx": ["*Kommst* du heute Abend ^mit^?", "¿Vienes con nosotros esta noche?"],
        "prs": ["komme mit", "kommst mit", "kommt mit", "kommen mit", "kommt mit", "kommen mit"],
        "prt": ["kam mit", "kamst mit", "kam mit", "kamen mit", "kamt mit", "kamen mit"],
        "p2": "mitgekommen",
        "ex": {
            "prs": ["*Kommst* du heute ins Kino ^mit^?", "¿Vienes al cine hoy?"],
            "prt": ["Mein Bruder *kam* gestern nicht ^mit^.", "Mi hermano no vino ayer."],
            "prf": ["Alle Freunde *sind* ^mit^gekommen.", "Todos los amigos han venido."]
        }
    },
    "möchten": {
        "es": "quisiera (deseo amable)",
        "lvl": "A1",
        "aux": "haben",
        "base": "mög-",
        "baseEs": "Konj. II de mögen",
        "case": "Akkusativ / Infinitivo",
        "caseEx": ["Ich *möchte* ^einen Tee^, bitte.", "Quisiera un té, por favor."],
        "prs": ["möchte", "möchtest", "möchte", "möchten", "möchtet", "möchten"],
        "prt": ["wollte", "wolltest", "wollte", "wollten", "wolltet", "wollten"],
        "p2": "gemocht",
        "ex": {
            "prs": ["Ich *möchte* ein Zimmer für zwei Nächte buchen.", "Quisiera reservar una habitación para dos noches."],
            "prt": ["Gestern *wollte* sie lieber zu Hause bleiben.", "Ayer ella prefirió quedarse en casa."],
            "prf": ["Das *habe* ich schon immer gemocht.", "Eso siempre me ha gustado."]
        }
    },
    "mögen": {
        "es": "gustar / agradar",
        "lvl": "A1",
        "aux": "haben",
        "base": "mög-",
        "baseEs": "verbo modal",
        "case": "Akkusativ",
        "caseEx": ["Er *mag* ^den Unterricht^.", "Le gusta la clase."],
        "prs": ["mag", "magst", "mag", "mögen", "mögt", "mögen"],
        "prt": ["mochte", "mochtest", "mochte", "mochten", "mochtet", "mochten"],
        "p2": "gemocht",
        "ex": {
            "prs": ["*Magst* du Fisch oder lieber Fleisch?", "¿Te gusta el pescado o prefieres carne?"],
            "prt": ["Als Kind *mochte* ich kein Gemüse.", "De niño no me gustaban las verduras."],
            "prf": ["Wir *haben* diese Stadt sofort gemocht.", "Esta ciudad nos gustó de inmediato."]
        }
    },
    "müssen": {
        "es": "tener que / deber",
        "lvl": "A1",
        "aux": "haben",
        "base": "müss-",
        "baseEs": "verbo modal",
        "case": "Infinitivo al final",
        "caseEx": ["Wir *müssen* ^das Dokument^ lesen.", "Tenemos que leer el documento."],
        "prs": ["muss", "musst", "muss", "müssen", "müsst", "müssen"],
        "prt": ["musste", "musstest", "musste", "mussten", "musstet", "mussten"],
        "p2": "gemusst",
        "ex": {
            "prs": ["Ich *muss* morgen früh aufstehen.", "Tengo que levantarme temprano mañana."],
            "prt": ["Wir *mussten* lange auf den Bus warten.", "Tuvimos que esperar mucho el autobús."],
            "prf": ["Das *habe* ich leider gemusst.", "Lamentablemente tuve que hacerlo."]
        }
    },
    "nehmen": {
        "es": "tomar / coger",
        "lvl": "A1",
        "aux": "haben",
        "base": "nehm-",
        "baseEs": "cambio e → i + doble m",
        "case": "Akkusativ",
        "caseEx": ["Ich *nehme* ^den Bus^.", "Tomo el autobús."],
        "prs": ["nehme", "nimmst", "nimmt", "nehmen", "nehmt", "nehmen"],
        "prt": ["nahm", "nahmst", "nahm", "nahmen", "nahmt", "nahmen"],
        "p2": "genommen",
        "ex": {
            "prs": ["*Nimmst* du den Zug oder das Auto?", "¿Tomas el tren o el coche?"],
            "prt": ["Sie *nahm* die Jacke und ging hinaus.", "Ella tomó la chaqueta y salió."],
            "prf": ["Ich *habe* heute die U-Bahn genommen.", "Hoy he tomado el metro."]
        }
    },
    "öffnen": {
        "es": "abrir",
        "lvl": "A1",
        "aux": "haben",
        "base": "öffn-",
        "baseEs": "raíz en -n (+e de apoyo)",
        "case": "Akkusativ",
        "caseEx": ["Bitte *öffnen* Sie ^das Fenster^.", "Por favor, abra la ventana."],
        "prs": ["öffne", "öffnest", "öffnet", "öffnen", "öffnet", "öffnen"],
        "prt": ["öffnete", "öffnetest", "öffnete", "öffneten", "öffnetet", "öffneten"],
        "p2": "geöffnet",
        "ex": {
            "prs": ["Der Supermarkt *öffnet* um acht Uhr.", "El supermercado abre a las ocho."],
            "prt": ["Er *öffnete* leise die Tür.", "Él abrió suavemente la puerta."],
            "prf": ["*Hast* du den Brief schon geöffnet?", "¿Ya has abierto la carta?"]
        }
    },
    "reden": {
        "es": "conversar / hablar",
        "lvl": "A1",
        "aux": "haben",
        "base": "red-",
        "baseEs": "raíz en -d (+e de apoyo)",
        "case": "mit + Dativ",
        "caseEx": ["Ich *rede* ~mit meinem Kollegen~.", "Converso con mi colega."],
        "prs": ["rede", "redest", "redet", "reden", "redet", "reden"],
        "prt": ["redete", "redetest", "redete", "redeten", "redetet", "redeten"],
        "p2": "geredet",
        "ex": {
            "prs": ["Wir *reden* oft über unsere Pläne.", "A menudo conversamos sobre nuestros planes."],
            "prt": ["Sie *redete* eine Stunde lang mit ihrer Freundin.", "Ella conversó durante una hora con su amiga."],
            "prf": ["*Habt* ihr schon miteinander geredet?", "¿Ya habéis hablado entre vosotros?"]
        }
    },
    "sagen": {
        "es": "decir",
        "lvl": "A1",
        "aux": "haben",
        "base": "sag-",
        "baseEs": "verbo regular",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Ich *sage* ~dir~ (Dat.) ^die Wahrheit^ (Akk.).", "Te digo la verdad."],
        "prs": ["sage", "sagst", "sagt", "sagen", "sagt", "sagen"],
        "prt": ["sagte", "sagtest", "sagte", "sagten", "sagtet", "sagten"],
        "p2": "gesagt",
        "ex": {
            "prs": ["Was *sagt* der Arzt zu dem Ergebnis?", "¿Qué dice el médico sobre el resultado?"],
            "prt": ["Er *sagte* kein einziges Wort.", "Él no dijo ni una sola palabra."],
            "prf": ["Das *habe* ich dir schon gestern gesagt.", "Eso ya te lo dije ayer."]
        }
    },
    "schauen": {
        "es": "mirar / observar",
        "lvl": "A1",
        "aux": "haben",
        "base": "schau-",
        "baseEs": "verbo regular",
        "case": "auf + Akkusativ",
        "caseEx": ["Er *schaut* ^auf die Uhr^.", "Él mira el reloj."],
        "prs": ["schaue", "schaust", "schaut", "schauen", "schaut", "schauen"],
        "prt": ["schaute", "schautest", "schaute", "schauten", "schautet", "schauten"],
        "p2": "geschaut",
        "ex": {
            "prs": ["Sie *schaut* aus dem Fenster.", "Ella mira por la ventana."],
            "prt": ["Wir *schauten* gemeinsam einen Film.", "Vimos una película juntos."],
            "prf": ["*Hast* du schon in deine Tasche geschaut?", "¿Ya has mirado dentro de tu bolsa?"]
        }
    },
    "schlafen": {
        "es": "dormir",
        "lvl": "A1",
        "aux": "haben",
        "base": "schlaf-",
        "baseEs": "cambio vocálico a → ä",
        "case": "Sin objeto (lugar en Dativ)",
        "caseEx": ["Das Kind *schläft* ~im Bett~.", "El niño duerme en la cama."],
        "prs": ["schlafe", "schläfst", "schläft", "schlafen", "schlaft", "schlafen"],
        "prt": ["schlief", "schliefst", "schlief", "schliefen", "schlieft", "schliefen"],
        "p2": "geschlafen",
        "ex": {
            "prs": ["Er *schläft* acht Stunden pro Nacht.", "Él duerme ocho horas por noche."],
            "prt": ["Gestern *schlief* ich bis zehn Uhr.", "Ayer dormí hasta las diez."],
            "prf": ["*Hast* du heute Nacht gut geschlafen?", "¿Has dormido bien esta noche?"]
        }
    },
    "schließen": {
        "es": "cerrar",
        "lvl": "A1",
        "aux": "haben",
        "base": "schließ-",
        "baseEs": "raíz fuerte (ie → o)",
        "case": "Akkusativ",
        "caseEx": ["Ich *schließe* ^die Tür^.", "Cierro la puerta."],
        "prs": ["schließe", "schließt", "schließt", "schließen", "schließt", "schließen"],
        "prt": ["schloss", "schlossest", "schloss", "schlossen", "schlosst", "schlossen"],
        "p2": "geschlossen",
        "ex": {
            "prs": ["Die Bank *schließt* freitags um sechzehn Uhr.", "El banco cierra los viernes a las cuatro."],
            "prt": ["Sie *schloss* das Büro und ging heim.", "Ella cerró la oficina y se fue a casa."],
            "prf": ["*Hast* du alle Fenster geschlossen?", "¿Has cerrado todas las ventanas?"]
        }
    },
    "schreiben": {
        "es": "escribir",
        "lvl": "A1",
        "aux": "haben",
        "base": "schreib-",
        "baseEs": "raíz fuerte (ei → ie)",
        "case": "Akkusativ (+ Dativ)",
        "caseEx": ["Ich *schreibe* ~dem Chef~ (Dat.) ^einen Brief^ (Akk.).", "Le escribo una carta al jefe."],
        "prs": ["schreibe", "schreibst", "schreibt", "schreiben", "schreibt", "schreiben"],
        "prt": ["schrieb", "schriebst", "schrieb", "schrieben", "schriebt", "schrieben"],
        "p2": "geschrieben",
        "ex": {
            "prs": ["Ich *schreibe* meinem Kollegen eine Nachricht.", "Le escribo un mensaje a mi colega."],
            "prt": ["Der Autor *schrieb* das Buch in einem Jahr.", "El autor escribió el libro en un año."],
            "prf": ["*Hast* du die Bewerbung schon geschrieben?", "¿Ya has escrito la solicitud?"]
        }
    },
    "sehen": {
        "es": "ver / mirar",
        "lvl": "A1",
        "aux": "haben",
        "base": "seh-",
        "baseEs": "cambio vocálico e → ie",
        "case": "Akkusativ",
        "caseEx": ["Ich *sehe* ^den Lehrer^.", "Veo al profesor."],
        "prs": ["sehe", "siehst", "sieht", "sehen", "seht", "sehen"],
        "prt": ["sah", "sahst", "sah", "sahen", "saht", "sahen"],
        "p2": "gesehen",
        "ex": {
            "prs": ["*Siehst* du den Fehler in diesem Satz?", "¿Ves el error en esta frase?"],
            "prt": ["Gestern *sahen* wir einen spannenden Film.", "Ayer vimos una película emocionante."],
            "prf": ["Ich *habe* meine Brille noch nicht gesehen.", "Todavía no he visto mis gafas."]
        }
    },
    "sein": {
        "es": "ser / estar",
        "lvl": "A1",
        "aux": "sein",
        "base": "sein",
        "baseEs": "verbo supletivo",
        "case": "Nominativ",
        "caseEx": ["Das *ist* ^ein guter Tisch^.", "Esa es una buena mesa."],
        "prs": ["bin", "bist", "ist", "sind", "seid", "sind"],
        "prt": ["war", "warst", "war", "waren", "wart", "waren"],
        "p2": "gewesen",
        "ex": {
            "prs": ["Ich *bin* heute im Büro und habe Zeit.", "Hoy estoy en la oficina y tengo tiempo."],
            "prt": ["Gestern *war* das Wetter sehr kalt.", "Ayer el clima estuvo muy frío."],
            "prf": ["*Bist* du schon einmal in Wien gewesen?", "¿Has estado alguna vez en Viena?"]
        }
    },
    "spielen": {
        "es": "jugar / tocar (instrumento)",
        "lvl": "A1",
        "aux": "haben",
        "base": "spiel-",
        "baseEs": "verbo regular",
        "case": "Akkusativ",
        "caseEx": ["Die Kinder *spielen* ^ein Spiel^.", "Los niños juegan un juego."],
        "prs": ["spiele", "spielst", "spielt", "spielen", "spielt", "spielen"],
        "prt": ["spielte", "spieltest", "spielte", "spielten", "spieltet", "spielten"],
        "p2": "gespielt",
        "ex": {
            "prs": ["Er *spielt* am Wochenende Fußball.", "Él juega al fútbol los fines de semana."],
            "prt": ["Früher *spielte* sie jeden Tag Klavier.", "Antes ella tocaba el piano todos los días."],
            "prf": ["Wir *haben* lange im Park gespielt.", "Hemos jugado mucho tiempo en el parque."]
        }
    },
    "sprechen": {
        "es": "hablar",
        "lvl": "A1",
        "aux": "haben",
        "base": "sprech-",
        "baseEs": "cambio vocálico e → i",
        "case": "Akkusativ / mit + Dativ",
        "caseEx": ["Ich *spreche* ~mit dem Lehrer~.", "Hablo con el profesor."],
        "prs": ["spreche", "sprichst", "spricht", "sprechen", "sprecht", "sprechen"],
        "prt": ["sprach", "sprachst", "sprach", "sprachen", "spracht", "sprachen"],
        "p2": "gesprochen",
        "ex": {
            "prs": ["Sie *spricht* fließend Spanisch und Deutsch.", "Ella habla español y alemán con fluidez."],
            "prt": ["Der Arzt *sprach* ruhig mit dem Patienten.", "El médico habló con calma con el paciente."],
            "prf": ["Wir *haben* lange über das Projekt gesprochen.", "Hemos hablado mucho sobre el proyecto."]
        }
    },
    "studieren": {
        "es": "estudiar (en la universidad)",
        "lvl": "A1",
        "aux": "haben",
        "base": "studier-",
        "baseEs": "terminado en -ieren (sin ge-)",
        "case": "Akkusativ",
        "caseEx": ["Sie *studiert* ^Informatik^ in Berlin.", "Ella estudia informática en Berlín."],
        "prs": ["studiere", "studierst", "studiert", "studieren", "studiert", "studieren"],
        "prt": ["studierte", "studiertest", "studierte", "studierten", "studiertet", "studierten"],
        "p2": "studiert",
        "ex": {
            "prs": ["Mein Bruder *studiert* Medizin.", "Mi hermano estudia medicina."],
            "prt": ["Er *studierte* vier Jahre in München.", "Él estudió cuatro años en Múnich."],
            "prf": ["Wo *hast* du früher studiert?", "¿Dónde estudiaste antes?"]
        }
    },
    "trinken": {
        "es": "beber / tomar",
        "lvl": "A1",
        "aux": "haben",
        "base": "trink-",
        "baseEs": "raíz fuerte (i → a → u)",
        "case": "Akkusativ",
        "caseEx": ["Ich *trinke* ^einen Kaffee^.", "Tomo un café."],
        "prs": ["trinke", "trinkst", "trinkt", "trinken", "trinkt", "trinken"],
        "prt": ["trank", "trankst", "trank", "tranken", "trankt", "tranken"],
        "p2": "getrunken",
        "ex": {
            "prs": ["Morgens *trinke* ich immer schwarzen Kaffee.", "Por la mañana siempre tomo café solo."],
            "prt": ["Er *trank* ein Glas kaltes Wasser.", "Él bebió un vaso de agua fría."],
            "prf": ["*Hast* du heute schon genug Wasser getrunken?", "¿Has bebido ya suficiente agua hoy?"]
        }
    },
    "verstehen": {
        "es": "entender / comprender",
        "lvl": "A1",
        "aux": "haben",
        "insep": "ver",
        "base": "stehen",
        "baseEs": "estar de pie",
        "case": "Akkusativ",
        "caseEx": ["Ich *verstehe* ^den Satz^.", "Entiendo la frase."],
        "prs": ["verstehe", "verstehst", "versteht", "verstehen", "versteht", "verstehen"],
        "prt": ["verstand", "verstandst", "verstand", "verstanden", "verstandet", "verstanden"],
        "p2": "verstanden",
        "ex": {
            "prs": ["*Verstehst* du die neue Regel jetzt besser?", "¿Entiendes mejor ahora la nueva regla?"],
            "prt": ["Er *verstand* den Witz erst viel später.", "Él entendió el chiste mucho después."],
            "prf": ["Ich *habe* jedes Wort verstanden.", "He entendido cada palabra."]
        }
    },
    "werden": {
        "es": "llegar a ser / volverse / auxiliar",
        "lvl": "A1",
        "aux": "sein",
        "base": "werd-",
        "baseEs": "cambio vocálico e → i",
        "case": "Nominativ",
        "caseEx": ["Er *wird* ^ein guter Arzt^.", "Él llega a ser un buen médico."],
        "prs": ["werde", "wirst", "wird", "werden", "werdet", "werden"],
        "prt": ["wurde", "wurdest", "wurde", "wurden", "wurdet", "wurden"],
        "p2": "geworden",
        "ex": {
            "prs": ["Im Herbst *wird* es schon früh dunkel.", "En otoño oscurece pronto."],
            "prt": ["Nach dem Kurs *wurde* sie Ärztin.", "Después del curso se convirtió en médica."],
            "prf": ["Mein Deutsch *ist* viel besser geworden.", "Mi alemán se ha vuelto mucho mejor."]
        }
    },
    "wissen": {
        "es": "saber (hechos / datos)",
        "lvl": "A1",
        "aux": "haben",
        "base": "wiss-",
        "baseEs": "irregular (weiß / wusste)",
        "case": "Akkusativ",
        "caseEx": ["Ich *weiß* ^die Antwort^.", "Sé la respuesta."],
        "prs": ["weiß", "weißt", "weiß", "wissen", "wisst", "wissen"],
        "prt": ["wusste", "wusstest", "wusste", "wussten", "wusstet", "wussten"],
        "p2": "gewusst",
        "ex": {
            "prs": ["*Weißt* du, wann der Zug abfährt?", "¿Sabes cuándo sale el tren?"],
            "prt": ["Gestern *wusste* ich die Lösung noch.", "Ayer todavía sabía la solución."],
            "prf": ["Das *habe* ich wirklich nicht gewusst.", "Eso de verdad no lo sabía."]
        }
    },
    "wohnen": {
        "es": "vivir (residir)",
        "lvl": "A1",
        "aux": "haben",
        "base": "wohn-",
        "baseEs": "verbo regular",
        "case": "in + Dativ",
        "caseEx": ["Ich *wohne* ~in einer Wohnung~.", "Vivo en un apartamento."],
        "prs": ["wohne", "wohnst", "wohnt", "wohnen", "wohnt", "wohnen"],
        "prt": ["wohnte", "wohntest", "wohnte", "wohnten", "wohntet", "wohnten"],
        "p2": "gewohnt",
        "ex": {
            "prs": ["Wo *wohnst* du jetzt?", "¿Dónde vives ahora?"],
            "prt": ["Letztes Jahr *wohnte* ich bei meinen Eltern.", "El año pasado vivía con mis padres."],
            "prf": ["Wir *haben* lange in dieser Straße gewohnt.", "Hemos vivido mucho tiempo en esta calle."]
        }
    },
    "wollen": {
        "es": "querer (tener intención)",
        "lvl": "A1",
        "aux": "haben",
        "base": "woll-",
        "baseEs": "verbo modal",
        "case": "Akkusativ / Infinitivo",
        "caseEx": ["Ich *will* ^einen Termin^.", "Quiero una cita."],
        "prs": ["will", "willst", "will", "wollen", "wollt", "wollen"],
        "prt": ["wollte", "wolltest", "wollte", "wollten", "wolltet", "wollten"],
        "p2": "gewollt",
        "ex": {
            "prs": ["Wir *wollen* dieses Jahr nach Deutschland reisen.", "Queremos viajar este año a Alemania."],
            "prt": ["Als Kind *wollte* ich Pilot werden.", "De niño yo quería ser piloto."],
            "prf": ["Das *habe* ich so nicht gewollt.", "Yo no he querido que fuera así."]
        }
    },
    "zuhören": {
        "es": "escuchar con atención",
        "lvl": "A1",
        "aux": "haben",
        "sep": "zu",
        "base": "hören",
        "baseEs": "oír",
        "case": "Dativ",
        "caseEx": ["Ich *höre* ~dem Lehrer~ ^zu^.", "Escucho al profesor."],
        "prs": ["höre zu", "hörst zu", "hört zu", "hören zu", "hört zu", "hören zu"],
        "prt": ["hörte zu", "hörtest zu", "hörte zu", "hörten zu", "hörtet zu", "hörten zu"],
        "p2": "zugehört",
        "ex": {
            "prs": ["Bitte *hören* Sie mir kurz ^zu^.", "Por favor, escúcheme un momento."],
            "prt": ["Die Studenten *hörten* aufmerksam ^zu^.", "Los estudiantes escucharon con atención."],
            "prf": ["Er *hat* der Erklärung genau ^zu^gehört.", "Él ha escuchado la explicación con atención."]
        }
    },
}

A1_ESSENTIAL_EXTRAS = [
    {"w": "ich", "p": "WORD", "es": "yo [Pron. Nom.]"},
    {"w": "du", "p": "WORD", "es": "tú [Pron. Nom.]"},
    {"w": "er", "p": "WORD", "es": "él [Pron. Nom. m.]"},
    {"w": "sie", "p": "WORD", "es": "ella / ellos / usted (Sie) [Pron. Nom.]"},
    {"w": "es", "p": "WORD", "es": "eso / ello [Pron. Nom. n.]"},
    {"w": "wir", "p": "WORD", "es": "nosotros / nosotras [Pron. Nom.]"},
    {"w": "ihr", "p": "WORD", "es": "vosotros / su (de ella) [Pron.]"},
    {"w": "mein", "p": "WORD", "es": "mi (m./n.; f./Pl.: meine) [Pron. pos.]"},
    {"w": "dein", "p": "WORD", "es": "tu (m./n.; f./Pl.: deine) [Pron. pos.]"},
    {"w": "unser", "p": "WORD", "es": "nuestro / nuestra (unsere) [Pron. pos.]"},
    {"w": "euer", "p": "WORD", "es": "vuestro / vuestra (eure) [Pron. pos.]"},
    {"w": "dies", "p": "WORD", "es": "este / esto [Pron. dem.]"},
    {"w": "was", "p": "WORD", "es": "qué [Interr.-Pron.]"},
    {"w": "wer", "p": "WORD", "es": "quién (Akk.: wen / Dat.: wem) [Interr.-Pron.]"},
    {"w": "wo", "p": "WORD", "es": "dónde (ubicación) [Interr.-Adv.]"},
    {"w": "wann", "p": "WORD", "es": "cuándo [Interr.-Adv.]"},
    {"w": "warum", "p": "WORD", "es": "por qué [Interr.-Adv.]"},
    {"w": "wie", "p": "WORD", "es": "cómo [Interr.-Adv.]"},
    {"w": "welcher", "p": "WORD", "es": "cuál (m./f./n.: welcher / welche / welches)"},
    {"w": "Familie", "p": "NOUN", "g": "die", "pl": "die Familien", "es": "familia"},
    {"w": "Mutter", "p": "NOUN", "g": "die", "pl": "die Mütter", "es": "madre"},
    {"w": "Vater", "p": "NOUN", "g": "der", "pl": "die Väter", "es": "padre"},
    {"w": "Eltern", "p": "NOUN", "g": "die", "pl": "die Eltern (solo Pl.)", "es": "padres"},
    {"w": "Bruder", "p": "NOUN", "g": "der", "pl": "die Brüder", "es": "hermano"},
    {"w": "Schwester", "p": "NOUN", "g": "die", "pl": "die Schwestern", "es": "hermana"},
    {"w": "Sohn", "p": "NOUN", "g": "der", "pl": "die Söhne", "es": "hijo"},
    {"w": "Tochter", "p": "NOUN", "g": "die", "pl": "die Töchter", "es": "hija"},
    {"w": "Kind", "p": "NOUN", "g": "das", "pl": "die Kinder", "es": "niño / hijo"},
    {"w": "Ehemann", "p": "NOUN", "g": "der", "pl": "die Ehemänner", "es": "esposo"},
    {"w": "Ehefrau", "p": "NOUN", "g": "die", "pl": "die Ehefrauen", "es": "esposa"},
    {"w": "Großvater", "p": "NOUN", "g": "der", "pl": "die Großväter", "es": "abuelo (Opa)"},
    {"w": "Großmutter", "p": "NOUN", "g": "die", "pl": "die Großmütter", "es": "abuela (Oma)"},
    {"w": "Freund", "p": "NOUN", "g": "der", "pl": "die Freunde", "es": "amigo (f.: die Freundin)"},
    {"w": "Freundin", "p": "NOUN", "g": "die", "pl": "die Freundinnen", "es": "amiga / novia"},
    {"w": "Mann", "p": "NOUN", "g": "der", "pl": "die Männer", "es": "hombre / marido"},
    {"w": "Frau", "p": "NOUN", "g": "die", "pl": "die Frauen", "es": "mujer / señora"},
    {"w": "Junge", "p": "NOUN", "g": "der", "pl": "die Jungen", "es": "niño / chico"},
    {"w": "Mädchen", "p": "NOUN", "g": "das", "pl": "die Mädchen", "es": "niña / chica"},
    {"w": "Zeit", "p": "NOUN", "g": "die", "pl": "die Zeiten", "es": "tiempo"},
    {"w": "Tag", "p": "NOUN", "g": "der", "pl": "die Tage", "es": "día"},
    {"w": "Woche", "p": "NOUN", "g": "die", "pl": "die Wochen", "es": "semana"},
    {"w": "Monat", "p": "NOUN", "g": "der", "pl": "die Monate", "es": "mes"},
    {"w": "Jahr", "p": "NOUN", "g": "das", "pl": "die Jahre", "es": "año"},
    {"w": "heute", "p": "WORD", "es": "hoy [Adv.]"},
    {"w": "morgen", "p": "WORD", "es": "mañana [Adv.]"},
    {"w": "gestern", "p": "WORD", "es": "ayer [Adv.]"},
    {"w": "jetzt", "p": "WORD", "es": "ahora [Adv.]"},
    {"w": "immer", "p": "WORD", "es": "siempre (contrario: nie) [Adv.]"},
    {"w": "manchmal", "p": "WORD", "es": "a veces [Adv.]"},
    {"w": "nie", "p": "WORD", "es": "nunca (contrario: immer) [Adv.]"},
    {"w": "Morgen", "p": "NOUN", "g": "der", "pl": "die Morgen", "es": "la mañana"},
    {"w": "Nachmittag", "p": "NOUN", "g": "der", "pl": "die Nachmittage", "es": "la tarde"},
    {"w": "Abend", "p": "NOUN", "g": "der", "pl": "die Abende", "es": "la tarde-noche"},
    {"w": "Nacht", "p": "NOUN", "g": "die", "pl": "die Nächte", "es": "la noche"},
    {"w": "Stunde", "p": "NOUN", "g": "die", "pl": "die Stunden", "es": "hora (duración)"},
    {"w": "Minute", "p": "NOUN", "g": "die", "pl": "die Minuten", "es": "minuto"},
    {"w": "Montag", "p": "NOUN", "g": "der", "pl": "die Montage", "es": "lunes"},
    {"w": "Dienstag", "p": "NOUN", "g": "der", "pl": "die Dienstage", "es": "martes"},
    {"w": "Mittwoch", "p": "NOUN", "g": "der", "pl": "die Mittwoche", "es": "miércoles"},
    {"w": "Donnerstag", "p": "NOUN", "g": "der", "pl": "die Donnerstage", "es": "jueves"},
    {"w": "Freitag", "p": "NOUN", "g": "der", "pl": "die Freitage", "es": "viernes"},
    {"w": "Samstag", "p": "NOUN", "g": "der", "pl": "die Samstage", "es": "sábado"},
    {"w": "Sonntag", "p": "NOUN", "g": "der", "pl": "die Sonntage", "es": "domingo"},
    {"w": "Haus", "p": "NOUN", "g": "das", "pl": "die Häuser", "es": "casa"},
    {"w": "Wohnung", "p": "NOUN", "g": "die", "pl": "die Wohnungen", "es": "apartamento / piso"},
    {"w": "Zimmer", "p": "NOUN", "g": "das", "pl": "die Zimmer", "es": "habitación"},
    {"w": "Schlafzimmer", "p": "NOUN", "g": "das", "pl": "die Schlafzimmer", "es": "dormitorio"},
    {"w": "Küche", "p": "NOUN", "g": "die", "pl": "die Küchen", "es": "cocina"},
    {"w": "Badezimmer", "p": "NOUN", "g": "das", "pl": "die Badezimmer", "es": "baño (das Bad / die Bäder)"},
    {"w": "Tisch", "p": "NOUN", "g": "der", "pl": "die Tische", "es": "mesa"},
    {"w": "Stuhl", "p": "NOUN", "g": "der", "pl": "die Stühle", "es": "silla"},
    {"w": "Bett", "p": "NOUN", "g": "das", "pl": "die Betten", "es": "cama"},
    {"w": "Tür", "p": "NOUN", "g": "die", "pl": "die Türen", "es": "puerta"},
    {"w": "Fenster", "p": "NOUN", "g": "das", "pl": "die Fenster", "es": "ventana"},
    {"w": "Handy", "p": "NOUN", "g": "das", "pl": "die Handys", "es": "teléfono móvil"},
    {"w": "Computer", "p": "NOUN", "g": "der", "pl": "die Computer", "es": "computadora / ordenador"},
    {"w": "Buch", "p": "NOUN", "g": "das", "pl": "die Bücher", "es": "libro"},
    {"w": "Stift", "p": "NOUN", "g": "der", "pl": "die Stifte", "es": "bolígrafo / lápiz"},
    {"w": "Tasche", "p": "NOUN", "g": "die", "pl": "die Taschen", "es": "bolsa / mochila"},
    {"w": "Schlüssel", "p": "NOUN", "g": "der", "pl": "die Schlüssel", "es": "llave"},
    {"w": "Geld", "p": "NOUN", "g": "das", "pl": "solo Sg.", "es": "dinero"},
    {"w": "Kleidung", "p": "NOUN", "g": "die", "pl": "solo Sg.", "es": "ropa"},
    {"w": "Auto", "p": "NOUN", "g": "das", "pl": "die Autos", "es": "coche / carro"},
    {"w": "Essen", "p": "NOUN", "g": "das", "pl": "die Essen", "es": "comida"},
    {"w": "Wasser", "p": "NOUN", "g": "das", "pl": "solo Sg.", "es": "agua"},
    {"w": "Kaffee", "p": "NOUN", "g": "der", "pl": "die Kaffees", "es": "café"},
    {"w": "Tee", "p": "NOUN", "g": "der", "pl": "die Tees", "es": "té"},
    {"w": "Milch", "p": "NOUN", "g": "die", "pl": "solo Sg.", "es": "leche"},
    {"w": "Brot", "p": "NOUN", "g": "das", "pl": "die Brote", "es": "pan"},
    {"w": "Fleisch", "p": "NOUN", "g": "das", "pl": "solo Sg.", "es": "carne"},
    {"w": "Fisch", "p": "NOUN", "g": "der", "pl": "die Fische", "es": "pescado"},
    {"w": "Hähnchen", "p": "NOUN", "g": "das", "pl": "die Hähnchen", "es": "pollo"},
    {"w": "Obst", "p": "NOUN", "g": "das", "pl": "solo Sg.", "es": "fruta"},
    {"w": "Gemüse", "p": "NOUN", "g": "das", "pl": "solo Sg.", "es": "verdura"},
    {"w": "Frühstück", "p": "NOUN", "g": "das", "pl": "die Frühstücke", "es": "desayuno"},
    {"w": "Mittagessen", "p": "NOUN", "g": "das", "pl": "die Mittagessen", "es": "almuerzo"},
    {"w": "Abendessen", "p": "NOUN", "g": "das", "pl": "die Abendessen", "es": "cena"},
    {"w": "Restaurant", "p": "NOUN", "g": "das", "pl": "die Restaurants", "es": "restaurante"},
    {"w": "Stadt", "p": "NOUN", "g": "die", "pl": "die Städte", "es": "ciudad"},
    {"w": "Straße", "p": "NOUN", "g": "die", "pl": "die Straßen", "es": "calle"},
    {"w": "Schule", "p": "NOUN", "g": "die", "pl": "die Schulen", "es": "escuela"},
    {"w": "Büro", "p": "NOUN", "g": "das", "pl": "die Büros", "es": "oficina"},
    {"w": "Geschäft", "p": "NOUN", "g": "das", "pl": "die Geschäfte", "es": "tienda / negocio (der Laden)"},
    {"w": "Supermarkt", "p": "NOUN", "g": "der", "pl": "die Supermärkte", "es": "supermercado"},
    {"w": "Krankenhaus", "p": "NOUN", "g": "das", "pl": "die Krankenhäuser", "es": "hospital"},
    {"w": "Bank", "p": "NOUN", "g": "die", "pl": "die Banken", "es": "banco"},
    {"w": "Park", "p": "NOUN", "g": "der", "pl": "die Parks", "es": "parque"},
    {"w": "Flughafen", "p": "NOUN", "g": "der", "pl": "die Flughäfen", "es": "aeropuerto"},
    {"w": "Bahnhof", "p": "NOUN", "g": "der", "pl": "die Bahnhöfe", "es": "estación de tren"},
    {"w": "Bus", "p": "NOUN", "g": "der", "pl": "die Busse", "es": "autobús"},
    {"w": "Zug", "p": "NOUN", "g": "der", "pl": "die Züge", "es": "tren"},
    {"w": "Hotel", "p": "NOUN", "g": "das", "pl": "die Hotels", "es": "hotel"},
    {"w": "Land", "p": "NOUN", "g": "das", "pl": "die Länder", "es": "país"},
    {"w": "gut", "p": "ADJ", "es": "bueno (Komp.: besser · contrario: schlecht)"},
    {"w": "schlecht", "p": "ADJ", "es": "malo (contrario: gut)"},
    {"w": "groß", "p": "ADJ", "es": "grande (contrario: klein)"},
    {"w": "klein", "p": "ADJ", "es": "pequeño (contrario: groß)"},
    {"w": "neu", "p": "ADJ", "es": "nuevo (contrario: alt)"},
    {"w": "alt", "p": "ADJ", "es": "viejo (contrario: neu / jung)"},
    {"w": "jung", "p": "ADJ", "es": "joven (contrario: alt)"},
    {"w": "heiß", "p": "ADJ", "es": "caliente (contrario: kalt)"},
    {"w": "kalt", "p": "ADJ", "es": "frío (contrario: heiß)"},
    {"w": "glücklich", "p": "ADJ", "es": "feliz (contrario: traurig)"},
    {"w": "traurig", "p": "ADJ", "es": "triste (contrario: glücklich)"},
    {"w": "einfach", "p": "ADJ", "es": "fácil / sencillo (contrario: schwer)"},
    {"w": "schwer", "p": "ADJ", "es": "difícil / pesado (contrario: einfach / leicht)"},
    {"w": "schnell", "p": "ADJ", "es": "rápido (contrario: langsam)"},
    {"w": "langsam", "p": "ADJ", "es": "lento (contrario: schnell)"},
    {"w": "billig", "p": "ADJ", "es": "barato (contrario: teuer)"},
    {"w": "teuer", "p": "ADJ", "es": "caro (contrario: billig)"},
    {"w": "richtig", "p": "ADJ", "es": "correcto (contrario: falsch)"},
    {"w": "falsch", "p": "ADJ", "es": "falso / incorrecto (contrario: richtig)"},
    {"w": "gleich", "p": "ADJ", "es": "mismo / igual (contrario: anders)"},
    {"w": "in", "p": "WORD", "es": "en (dentro) [+ Dat. / Akk.]"},
    {"w": "auf", "p": "WORD", "es": "en / sobre (superficie) [+ Dat. / Akk.]"},
    {"w": "an", "p": "WORD", "es": "en / junto a [+ Dat. / Akk.]"},
    {"w": "nach", "p": "WORD", "es": "a / hacia (ciudades/países) [+ Dat.]"},
    {"w": "aus", "p": "WORD", "es": "de / desde (origen) [+ Dat.]"},
    {"w": "mit", "p": "WORD", "es": "con [+ Dat.]"},
    {"w": "ohne", "p": "WORD", "es": "sin [+ Akk.]"},
    {"w": "für", "p": "WORD", "es": "para / por [+ Akk.]"},
    {"w": "und", "p": "WORD", "es": "y [Konj. Pos. 0]"},
    {"w": "aber", "p": "WORD", "es": "pero [Konj. Pos. 0]"},
    {"w": "weil", "p": "WORD", "es": "porque [Konj. Nebensatz, verbo al final]"},
    {"w": "oder", "p": "WORD", "es": "o [Konj. Pos. 0]"},
    {"w": "ja", "p": "WORD", "es": "sí [Partikel]"},
    {"w": "nein", "p": "WORD", "es": "no [Partikel]"},
    {"w": "bitte", "p": "WORD", "es": "por favor / de nada [Interj.]"},
    {"w": "danke", "p": "WORD", "es": "gracias [Interj.]"},
]


def shard_key(lemma: str) -> str:
    if not lemma:
        return "misc"
    first = lemma[0].lower()
    if first in BUCKET_MAP:
        return BUCKET_MAP[first]
    if "a" <= first <= "z":
        return first
    return "misc"


def norm_search(text: str) -> str:
    s = (text or "").strip().lower()
    s = s.replace("ä", "a").replace("ö", "o").replace("ü", "u").replace("ß", "ss")
    nfd = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")


def split_senses(raw_es: str) -> tuple[str, list[str], str | None]:
    txt = (raw_es or "").strip()
    ant = None
    m_ant = re.search(r"contrario:\s*([^)\]]+)", txt, flags=re.IGNORECASE)
    if m_ant:
        ant = m_ant.group(1).strip()
    # Separar acepciones principales por "/" si no son solo etiquetas entre corchetes
    clean_head = re.sub(r"\s*[\[(][^)\]]*(?:contrario|Komp\.|Color|Pron\.|Adv\.|Konj\.|Interr\.|Partikel|Interj\.|Pos\.|Nebensatz|\+ Dat\.|\+ Akk\.)[^)\]]*[\])]", "", txt).strip()
    parts = [p.strip() for p in clean_head.split("/") if p.strip()]
    senses = parts if len(parts) > 1 else []
    return txt, senses, ant


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with SRC.open("r", encoding="utf-8") as fh:
        raw = json.load(fh)

    entries_by_lemma: dict[tuple[str, str], dict] = {}
    for form, info in raw.get("inflections", {}).items():
        lemma = (info.get("lemma") or form).strip()
        pos = info.get("pos") or "WORD"
        # Corregir anomalía heredada de Salzwüste
        if lemma.lower() == "salzwüste":
            pos = "NOUN"
        elif pos == "VERB" and lemma[:1].isupper() and not info.get("verb_info"):
            pos = "WORD"

        key = (lemma.lower(), pos)
        if key not in entries_by_lemma:
            entries_by_lemma[key] = {
                "w": lemma,
                "p": pos,
                "g": "die" if lemma.lower() == "salzwüste" else info.get("gender"),
                "pl": "die Salzwüsten" if lemma.lower() == "salzwüste" else info.get("plural"),
                "es": info.get("translation_es") or "",
                "forms": set(),
            }

        entry = entries_by_lemma[key]
        if "Grundform" in (info.get("morpho") or "") or form.lower() == lemma.lower():
            if info.get("translation_es"):
                entry["es"] = info["translation_es"]
            if info.get("gender"):
                entry["g"] = info["gender"]
        if info.get("plural") and not entry["pl"]:
            entry["pl"] = info["plural"]
        if form.lower() != lemma.lower():
            entry["forms"].add(form.lower())

    all_verbs = {**VERIFIED_VERBS_BATCH3, **VERIFIED_VERBS, **VERIFIED_VERBS_PART2, **VERIFIED_VERBS_A2}
    for inf, vdata in all_verbs.items():
        key = (inf.lower(), "VERB")
        word_key = (inf.lower(), "WORD")
        if key not in entries_by_lemma:
            entries_by_lemma[key] = {
                "w": inf,
                "p": "VERB",
                "g": None,
                "pl": None,
                "es": vdata["es"],
                "forms": set(),
            }
        entry = entries_by_lemma[key]
        if word_key in entries_by_lemma and not entries_by_lemma[word_key]["w"][:1].isupper():
            entry["forms"].update(entries_by_lemma[word_key]["forms"])
            del entries_by_lemma[word_key]
        entry["es"] = vdata["es"]
        entry["lvl"] = vdata["lvl"]
        entry["v"] = {
            "lvl": vdata["lvl"],
            "aux": vdata["aux"],
            "base": vdata["base"],
            "baseEs": vdata["baseEs"],
            "case": vdata["case"],
            "caseEx": vdata["caseEx"],
            "prs": vdata["prs"],
            "prt": vdata["prt"],
            "p2": vdata["p2"],
            "ex": vdata["ex"],
        }
        if "sep" in vdata:
            entry["v"]["sep"] = vdata["sep"]
        if "insep" in vdata:
            entry["v"]["insep"] = vdata["insep"]

    for item in A1_ESSENTIAL_EXTRAS + A1_ESSENTIALS_PART2:
        key = (item["w"].lower(), item["p"])
        if key not in entries_by_lemma:
            entries_by_lemma[key] = {
                "w": item["w"],
                "p": item["p"],
                "g": item.get("g"),
                "pl": item.get("pl"),
                "es": item["es"],
                "forms": set(),
            }
        entry = entries_by_lemma[key]
        entry["lvl"] = "A1"
        if item.get("g"):
            entry["g"] = item["g"]
        if item.get("pl"):
            entry["pl"] = item["pl"]
        if item.get("es"):
            entry["es"] = item["es"]

    for item in A2_ESSENTIALS:
        key = (item["w"].lower(), item["p"])
        if key not in entries_by_lemma:
            entries_by_lemma[key] = {
                "w": item["w"],
                "p": item["p"],
                "g": item.get("g"),
                "pl": item.get("pl"),
                "es": item["es"],
                "forms": set(),
            }
        entry = entries_by_lemma[key]
        if entry.get("lvl") != "A1":
            entry["lvl"] = "A2"
        if item.get("g"):
            entry["g"] = item["g"]
        if item.get("pl"):
            entry["pl"] = item["pl"]
        if item.get("es"):
            entry["es"] = item["es"]

    shards: dict[str, list[dict]] = defaultdict(list)
    essentials: list[dict] = []
    search_rows: list[list] = []

    for entry in entries_by_lemma.values():
        w_low = entry["w"].lower()
        es_clean, senses, ant = split_senses(entry["es"])
        compact = {
            "w": entry["w"],
            "p": entry["p"],
            "es": es_clean,
        }
        if senses:
            compact["senses"] = senses
        if ant:
            compact["ant"] = ant
        if entry.get("lvl"):
            compact["lvl"] = entry["lvl"]
        if entry["g"]:
            compact["g"] = entry["g"]
        if entry["pl"]:
            compact["pl"] = entry["pl"]
        if entry["forms"]:
            compact["f"] = sorted(entry["forms"])
        if "v" in entry:
            compact["v"] = entry["v"]

        # Tema y registro para esenciales (y defaults limpios para A1/A2)
        if w_low in WORD_TOPICS:
            compact["topic"], compact["reg"] = WORD_TOPICS[w_low]
        elif compact.get("lvl"):
            compact["topic"] = "Vida diaria"
            compact["reg"] = "Estándar"

        # Enriquecimiento didáctico (IPA, colocaciones, familia léxica, nota, ejemplo)
        rich = RICH_DETAILS.get((w_low, entry["p"]))
        if rich:
            if rich.get("ipa"):
                compact["ipa"] = rich["ipa"]
            if rich.get("col"):
                compact["col"] = rich["col"]
            if rich.get("fam"):
                compact["fam"] = rich["fam"]
            if rich.get("note"):
                compact["note"] = rich["note"]
            if rich.get("ex"):
                compact["ex"] = rich["ex"]
        elif w_low in AUTO_FAMILIES:
            compact["fam"] = AUTO_FAMILIES[w_low]

        bucket = shard_key(entry["w"])
        shards[bucket].append(compact)
        if compact.get("lvl") in ("A1", "A2", "B1", "B2", "C1"):
            essentials.append(compact)

        # Fila ligera para índice global bajo demanda: [bucket, w, p, g, es, lvl, nw, nes]
        search_rows.append([
            bucket,
            entry["w"],
            entry["p"],
            entry["g"] or "",
            es_clean,
            compact.get("lvl") or "",
            norm_search(entry["w"]),
            norm_search(es_clean),
        ])

    meta = {}
    for bucket, items in sorted(shards.items()):
        items.sort(key=lambda x: x["w"].lower())
        target = OUT_DIR / f"{bucket}.json"
        target.write_text(
            json.dumps(items, ensure_ascii=False, separators=(",", ":")),
            encoding="utf-8",
        )
        meta[bucket] = len(items)

    essentials.sort(key=lambda x: x["w"].lower())
    (OUT_DIR / "essentials.json").write_text(
        json.dumps(essentials, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    search_rows.sort(key=lambda x: x[6])
    (OUT_DIR / "search_index.json").write_text(
        json.dumps(search_rows, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    (OUT_DIR / "index.json").write_text(
        json.dumps({"shards": meta, "total": sum(meta.values()), "essentials": len(essentials)}, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Generated {len(meta)} shards ({sum(meta.values())} lemmas, {len(essentials)} A1/A2 essentials) in {OUT_DIR}")


if __name__ == "__main__":
    main()
