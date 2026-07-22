"""
Données de référence pour l'enrichissement des documents Snowden.

- PROGRAMS  : noms de code des programmes NSA/GCHQ/Five Eyes, avec agence,
              pays et description courte. Sert au tagging automatique.
- OUTLETS   : normalisation des médias (slug -> nom propre, pays).
- TOPICS    : mots-clés thématiques détectés dans les titres/slugs.

Tout est en clair et documenté pour pouvoir être étendu facilement.
"""

# ---------------------------------------------------------------------------
# Noms de code des programmes révélés (détectés dans titres et noms de fichier)
# clé = forme canonique MAJUSCULE ; "aliases" = variantes à matcher (insensible
# à la casse, avec ou sans espaces/underscores).
# ---------------------------------------------------------------------------
PROGRAMS = {
    "PRISM": {
        "agency": "NSA", "country": "US",
        "aliases": ["prism"],
        "desc": "Collecte de données directement auprès des géants du web (Google, Facebook, Apple, Microsoft…).",
    },
    "XKEYSCORE": {
        "agency": "NSA", "country": "US",
        "aliases": ["xkeyscore", "x-keyscore", "xks"],
        "desc": "Moteur permettant de fouiller quasiment toute l'activité internet d'un individu.",
    },
    "TEMPORA": {
        "agency": "GCHQ", "country": "UK",
        "aliases": ["tempora"],
        "desc": "Interception massive du trafic des câbles fibre optique par le GCHQ britannique.",
    },
    "BOUNDLESS INFORMANT": {
        "agency": "NSA", "country": "US",
        "aliases": ["boundless informant", "boundless_informant", "boundlessinformant"],
        "desc": "Outil de cartographie du volume de données collectées par la NSA dans le monde.",
    },
    "BULLRUN": {
        "agency": "NSA", "country": "US",
        "aliases": ["bullrun", "sigint_enabling", "sigint enabling"],
        "desc": "Programme d'affaiblissement/contournement du chiffrement grand public.",
    },
    "EDGEHILL": {
        "agency": "GCHQ", "country": "UK",
        "aliases": ["edgehill"],
        "desc": "Équivalent britannique de BULLRUN (attaque du chiffrement).",
    },
    "MUSCULAR": {
        "agency": "NSA/GCHQ", "country": "US/UK",
        "aliases": ["muscular"],
        "desc": "Interception des liaisons internes entre datacenters Google et Yahoo.",
    },
    "UPSTREAM": {
        "agency": "NSA", "country": "US",
        "aliases": ["upstream"],
        "desc": "Collecte directement sur les dorsales de télécommunication (câbles, routeurs).",
    },
    "FAIRVIEW": {
        "agency": "NSA", "country": "US",
        "aliases": ["fairview"],
        "desc": "Partenariat avec un opérateur US pour accéder au trafic international.",
    },
    "STORMBREW": {
        "agency": "NSA", "country": "US",
        "aliases": ["stormbrew", "stormbew"],
        "desc": "Programme d'accès aux 'choke points' du réseau via partenaires télécom.",
    },
    "BLARNEY": {
        "agency": "NSA", "country": "US",
        "aliases": ["blarney"],
        "desc": "Collecte via accès aux infrastructures de partenaires télécom.",
    },
    "DISHFIRE": {
        "agency": "NSA", "country": "US",
        "aliases": ["dishfire"],
        "desc": "Collecte et analyse massive de SMS à l'échelle mondiale.",
    },
    "MYSTIC": {
        "agency": "NSA", "country": "US",
        "aliases": ["mystic", "somalget", "retro"],
        "desc": "Enregistrement du contenu de toutes les communications téléphoniques de pays entiers.",
    },
    "OPTIC NERVE": {
        "agency": "GCHQ", "country": "UK",
        "aliases": ["optic nerve", "optic_nerve"],
        "desc": "Capture d'images des webcams Yahoo de millions d'utilisateurs.",
    },
    "QUANTUM": {
        "agency": "NSA", "country": "US",
        "aliases": ["quantum", "quantumtheory", "quantuminsert"],
        "desc": "Injection de paquets pour rediriger/piéger les cibles (attaques 'man-on-the-side').",
    },
    "FOXACID": {
        "agency": "NSA", "country": "US",
        "aliases": ["foxacid", "fox acid"],
        "desc": "Serveurs d'exploitation servant des implants aux cibles.",
    },
    "EGOTISTICAL GIRAFFE": {
        "agency": "NSA", "country": "US",
        "aliases": ["egotistical giraffe", "egotistical_giraffe"],
        "desc": "Attaque contre les utilisateurs du réseau Tor via des failles navigateur.",
    },
    "TREASURE MAP": {
        "agency": "NSA", "country": "US",
        "aliases": ["treasure map", "treasure_map", "treasuremap"],
        "desc": "Cartographie en quasi temps réel de l'ensemble du réseau internet mondial.",
    },
    "STELLARWIND": {
        "agency": "NSA", "country": "US",
        "aliases": ["stellarwind", "stellar wind"],
        "desc": "Programme de surveillance sans mandat lancé après le 11-Septembre.",
    },
    "DROPMIRE": {
        "agency": "NSA", "country": "US",
        "aliases": ["dropmire"],
        "desc": "Espionnage de missions diplomatiques (dont l'UE à Washington).",
    },
    "ROYAL CONCIERGE": {
        "agency": "GCHQ", "country": "UK",
        "aliases": ["royal concierge", "royal_concierge"],
        "desc": "Surveillance des réservations d'hôtel de diplomates.",
    },
    "TURBINE": {
        "agency": "NSA", "country": "US",
        "aliases": ["turbine", "turmoil"],
        "desc": "Automatisation du déploiement d'implants (malwares) à grande échelle.",
    },
    "CO-TRAVELER": {
        "agency": "NSA", "country": "US",
        "aliases": ["co-traveler", "cotraveler", "co_traveler"],
        "desc": "Suivi et corrélation des déplacements via la géolocalisation des téléphones.",
    },
    "OAKSTAR": {
        "agency": "NSA", "country": "US",
        "aliases": ["oakstar"],
        "desc": "Programme SSO de collecte via partenariats avec des opérateurs télécom.",
    },
    "RAMPART-A": {
        "agency": "NSA", "country": "US",
        "aliases": ["rampart-a", "rampart_a", "rampart a"],
        "desc": "Accès aux câbles internationaux via des partenaires de renseignement tiers.",
    },
    "MARINA": {
        "agency": "NSA", "country": "US",
        "aliases": ["marina"],
        "desc": "Base de données conservant les métadonnées internet des cibles sur un an.",
    },
    "MAINWAY": {
        "agency": "NSA", "country": "US",
        "aliases": ["mainway"],
        "desc": "Base de données des métadonnées téléphoniques (analyse des réseaux d'appels).",
    },
    "NUCLEON": {
        "agency": "NSA", "country": "US",
        "aliases": ["nucleon"],
        "desc": "Base de données du contenu vocal des communications interceptées.",
    },
    "PINWALE": {
        "agency": "NSA", "country": "US",
        "aliases": ["pinwale"],
        "desc": "Base de données stockant le contenu (emails, documents) collecté.",
    },
    "LEVITATION": {
        "agency": "CSE", "country": "CA",
        "aliases": ["levitation"],
        "desc": "Surveillance de masse des téléchargements sur les sites d'hébergement de fichiers.",
    },
    "OLYMPIA": {
        "agency": "CSE", "country": "CA",
        "aliases": ["olympia"],
        "desc": "Outil canadien d'exploitation réseau (ex. ministère brésilien des Mines).",
    },
    "SKYNET": {
        "agency": "NSA", "country": "US",
        "aliases": ["skynet"],
        "desc": "Apprentissage automatique sur métadonnées mobiles pour identifier des cibles.",
    },
    "GILGAMESH": {
        "agency": "NSA", "country": "US",
        "aliases": ["gilgamesh"],
        "desc": "Géolocalisation de téléphones pour le ciblage de frappes de drones.",
    },
    "SHENANIGANS": {
        "agency": "NSA", "country": "US",
        "aliases": ["shenanigans"],
        "desc": "Collecte aéroportée de données Wi-Fi et de géolocalisation.",
    },
    "WELLSPRING": {
        "agency": "NSA", "country": "US",
        "aliases": ["wellspring"],
        "desc": "Extraction et reconnaissance d'images de visages dans les communications.",
    },
}

# ---------------------------------------------------------------------------
# Médias : slug (nom de fichier ou backtick README) -> (nom propre, pays)
# ---------------------------------------------------------------------------
OUTLETS = {
    "theguardian": ("The Guardian", "UK"),
    "the guardian": ("The Guardian", "UK"),
    "thewashingtonpost": ("The Washington Post", "US"),
    "the washington post": ("The Washington Post", "US"),
    "thenewyorktimes": ("The New York Times", "US"),
    "the new york times": ("The New York Times", "US"),
    "derspiegel": ("Der Spiegel", "DE"),
    "der spiegel": ("Der Spiegel", "DE"),
    "derspeigel": ("Der Spiegel", "DE"),  # typo présente dans le dépôt
    "lemonde": ("Le Monde", "FR"),
    "le monde": ("Le Monde", "FR"),
    "elmundo": ("El Mundo", "ES"),
    "el mundo": ("El Mundo", "ES"),
    "oglobo": ("O Globo", "BR"),
    "o globo fantastico": ("O Globo (Fantástico)", "BR"),
    "dagbladet": ("Dagbladet", "NO"),
    "nrchandelsblad": ("NRC Handelsblad", "NL"),
    "nrc handelsblad": ("NRC Handelsblad", "NL"),
    "thehuffingtonpost": ("The Huffington Post", "US"),
    "the huffington post": ("The Huffington Post", "US"),
    "theglobeandmail": ("The Globe and Mail", "CA"),
    "cbc": ("CBC", "CA"),
    "espresso": ("L'Espresso", "IT"),
    "l'espresso": ("L'Espresso", "IT"),
    "svt": ("SVT", "SE"),
    "nbc": ("NBC", "US"),
    "informationdk": ("Information (DK)", "DK"),
    "information dk": ("Information (DK)", "DK"),
    "theintercept": ("The Intercept", "US"),
    "epicfoia": ("EPIC (FOIA)", "US"),
    "glenngreenwald": ("Glenn Greenwald", "US"),
    "glenn greenwald": ("Glenn Greenwald", "US"),
    "heiseonline": ("Heise Online", "DE"),
    "heise online": ("Heise Online", "DE"),
    "suddeutschezeitung": ("Süddeutsche Zeitung", "DE"),
    "suddeutsche zeitung": ("Süddeutsche Zeitung", "DE"),
    "boingboing": ("Boing Boing", "US"),
    "cryptome": ("Cryptome", "US"),
    "odni": ("Office of the Director of National Intelligence", "US"),
    "office of the director of national intelligence": ("Office of the Director of National Intelligence", "US"),
    "gov1.info": ("gov1.info", "US"),
    "jacobappelbaum": ("Jacob Appelbaum", "US"),
    "stuff": ("Stuff", "NZ"),
    "nz herald": ("NZ Herald", "NZ"),
    "australian broadcasting corporation": ("ABC (Australia)", "AU"),
}

# ---------------------------------------------------------------------------
# Thèmes : mot-clé -> tag thématique (détecté dans titre + slug)
# ---------------------------------------------------------------------------
TOPICS = {
    "metadata": "Métadonnées",
    "verizon": "Métadonnées téléphoniques",
    "phone": "Téléphonie",
    "call": "Téléphonie",
    "email": "Email",
    "encryption": "Chiffrement",
    "crypto": "Chiffrement",
    "tor": "Anonymat / Tor",
    "merkel": "Espionnage de dirigeants",
    "world leaders": "Espionnage de dirigeants",
    "president": "Espionnage de dirigeants",
    "embassy": "Diplomatie",
    "diplomat": "Diplomatie",
    "gchq": "GCHQ / Five Eyes",
    "five eyes": "Five Eyes",
    "belgacom": "Opérateurs télécom",
    "google": "Géants du web",
    "yahoo": "Géants du web",
    "financial": "Surveillance financière",
    "bank": "Surveillance financière",
    "credit card": "Surveillance financière",
    "webcam": "Webcams / images",
    "malware": "Cyberoffensive",
    "implant": "Cyberoffensive",
    "hack": "Cyberoffensive",
    "drone": "Opérations militaires",
    "location": "Géolocalisation",
    "social": "Réseaux sociaux / graphes",
    "budget": "Budget du renseignement",
    "bitcoin": "Cryptomonnaies",
    "drone": "Frappes ciblées / drones",
    "satellite": "Satellite",
    "cable": "Câbles sous-marins",
    "undersea": "Câbles sous-marins",
    "facial": "Reconnaissance faciale",
    "face": "Reconnaissance faciale",
    "sms": "SMS",
    "text message": "SMS",
    "vpn": "Chiffrement",
    "roaming": "Téléphonie",
}

# Pays d'agences Five Eyes / partenaires (pour affichage)
FIVE_EYES = {"US", "UK", "CA", "AU", "NZ"}
