from pathlib import Path

ROOT=Path('/mnt/data/portfolio_v10')
logo='https://manoncayetano.github.io/portfolio/media/perroquet.svg'

HEADER=f'''<header class="nav-wrap"><nav class="nav"><a class="logo" href="index.html" aria-label="Manon Cayetano"><img src="{logo}" alt="Manon Cayetano"></a><div class="nav-links"><a href="index.html#about">À propos</a><a href="index.html#services">Services</a><a href="index.html#work">Projets</a><a href="index.html#experience">Parcours</a><a href="index.html#contact">Contact</a></div><a class="nav-cta" href="index.html#contact">Me contacter <b>↗</b></a></nav></header>'''


def shell(title,kicker,lead,accent,summary,index_items,body,next_label='← Retour au portfolio'):
    idx=''.join(f'<a href="#{i[0]}">{i[1]}</a>' for i in index_items)
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Manon Cayetano</title><link rel="icon" type="image/svg+xml" href="{logo}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="style.css"></head>
<body>{HEADER}<main class="case-page">
<section class="case-intro-page"><a class="back" href="index.html#work">← Retour aux projets</a>
<div class="case-kicker">{kicker}</div><h1>{title}</h1><p class="case-lead">{lead}</p>
<div class="case-hero-image project-color" style="--case-accent:{accent}"><div class="project-hero-placeholder"><span>{title}</span><small>Visuel principal à intégrer ici : écran, planche, recherche ou résultat final.</small></div></div>
<div class="case-summary">{summary}</div></section>
<nav class="case-index" aria-label="Sommaire du projet"><div class="case-index-inner"><span class="case-index-title">Le projet</span>{idx}</div></nav>
{body}
<section class="next"><a href="index.html#work">{next_label}</a></section>
</main><script src="script.js"></script></body></html>'''

def summary(role,fmt,tools,duration):
    return ''.join(f'<div><span>{k}</span><strong>{v}</strong></div>' for k,v in [('Rôle',role),('Format',fmt),('Outils',tools),('Projet',duration)])

def block(id,label,title,text,tags=None,dark=False):
    cls='case-block'+(' dark' if dark else '')
    taghtml=''.join(f'<span>{t}</span>' for t in (tags or []))
    return f'''<section id="{id}" class="{cls}"><div class="case-label">{label}</div><div><h2>{title}</h2><p>{text}</p>{f'<div class="case-tags">{taghtml}</div>' if tags else ''}</div></section>'''

def media(id,num,label,title,text,accent,caption,variant=''):
    cls='case-media-section'+((' '+variant) if variant else '')
    return f'''<section id="{id}" class="{cls}"><div class="case-media-copy"><div class="case-label">{num} / {label}</div><h2>{title}</h2><p>{text}</p></div><figure class="case-image"><div class="case-project-placeholder" style="--case-accent:{accent}"><span>{title}</span><small>{caption}</small></div><figcaption>{caption}</figcaption></figure></section>'''

def branding(id,label,title,text,principles):
    cards=''.join(f'<article><span>{i:02d}</span><h3>{a}</h3><p>{b}</p></article>' for i,(a,b) in enumerate(principles,1))
    return f'''<section id="{id}" class="case-branding"><div class="case-branding-head"><div class="case-label">{label}</div><div><h2>{title}</h2><p>{text}</p></div></div><div class="brand-principles">{cards}</div></section>'''

def gallery(labels,accent,heading='Les éléments importants du projet.',intro='Les visuels peuvent être remplacés par tes captures Figma, recherches, planches ou résultats finaux.'):
    figs=''.join(f'<figure><div class="gallery-placeholder" style="--case-accent:{accent}"><span>{x}</span></div><figcaption>{x}</figcaption></figure>' for x in labels)
    return f'''<section class="case-gallery"><div class="case-gallery-head"><div class="case-label">VISUELS DU PROJET</div><h2>{heading}</h2><p>{intro}</p></div><div class="gallery-grid">{figs}</div></section>'''

# TORSCH — graphique, moins narratif, plus visuel
body=''
body+=block('overview','00 / INTENTION','Faire du dadaïsme un langage graphique.','TORsch est un projet de site d’école pensé avant tout comme un exercice de direction artistique : partir des codes du dadaïsme et les transformer en une expérience web cohérente.', ['Direction artistique','Graphisme','Web design'])
body+=media('visual-language','01','RÉFÉRENCES','Chercher les bons codes visuels','Sélectionner les références qui peuvent devenir des règles graphiques : collage, rupture, typographie, détournement, superposition et composition.', '#E5E0D8','Planche de références dadaïstes.')
body+=media('art-direction','02','DIRECTION ARTISTIQUE','Construire l’univers','Passer des références à une direction concrète : palette, typographies, formes, traitements d’images et principes de composition.', '#E5E0D8','Premières recherches graphiques et essais de direction artistique.','lilac')
body+=media('composition','03','COMPOSITION','Faire vivre le dadaïsme dans les pages','La grille devient volontairement plus libre. Les éléments peuvent se décaler, se superposer et créer des ruptures tout en gardant des repères de navigation.', '#E5E0D8','Maquettes et compositions de pages.')
body+=media('final','04','FINALISATION','Trouver l’équilibre entre expression et usage','Le travail final consiste à conserver l’énergie graphique sans perdre la compréhension des contenus et des parcours.', '#E5E0D8','Écrans finaux et détails de l’interface.','dark-section')
body+=branding('principles','05 / PRINCIPES','Les règles graphiques qui structurent le projet','Le dadaïsme n’est pas utilisé comme décoration. Ses principes deviennent des choix de conception.', [('Rupture','Créer du rythme en cassant volontairement certaines attentes visuelles.'),('Typographie','Utiliser le texte comme une matière graphique, pas seulement comme du contenu.'),('Collage','Superposer et détourner les éléments pour créer une identité reconnaissable.'),('Repères','Garder une structure de navigation suffisamment stable pour que l’expérimentation reste lisible.')])
body+=gallery(['Références dadaïstes','Planche graphique','Compositions de pages','Écrans finaux'],'#E5E0D8','Un projet où le graphique prend la première place.','Ici, la galerie doit surtout montrer l’évolution visuelle : références → recherches → compositions → résultat.')
html=shell('TORsch','02 · DIRECTION ARTISTIQUE · WEB · 2023','Créer un site d’école en faisant du dadaïsme un véritable langage graphique.','#E5E0D8',summary('Direction artistique · UI','Site d’école','Figma · Illustrator','Projet graphique'),[('overview','Intention'),('visual-language','Références'),('art-direction','Direction artistique'),('composition','Composition'),('final','Finalisation'),('principles','Principes')],body)
(ROOT/'project-torsch.html').write_text(html,encoding='utf-8')

# DRYUP — charte/design system
body=''
body+=block('overview','00 / VUE D’ENSEMBLE','Passer d’une identité à un système.','DRYUP est le projet où j’ai commencé à structurer une charte graphique et un design system. L’objectif est de montrer comment une identité peut devenir un ensemble de règles réutilisables.', ['Identité','Design system','UI'])
body+=media('identity','01','CHARTE','Poser les fondations visuelles','Définir les éléments qui donnent au projet sa personnalité : couleurs, typographies, formes, iconographie et principes de composition.', '#DDEBCF','Planche de charte graphique.')
body+=media('tokens','02','SYSTÈME','Transformer les choix en règles','Organiser les décisions graphiques pour qu’elles puissent être réutilisées : couleurs, styles de texte, espacements, rayons et états.', '#DDEBCF','Première organisation des styles et variables.','lilac')
body+=media('components','03','COMPOSANTS','Construire les briques de l’interface','Créer les composants récurrents et leurs variantes pour éviter de redessiner chaque élément et garder une cohérence globale.', '#DDEBCF','Bibliothèque de composants.')
body+=media('documentation','04','DOCUMENTATION','Rendre le système compréhensible','Documenter les composants et les règles afin que le système puisse être compris et réutilisé. Zeroheight devient ici un support de documentation.', '#DDEBCF','Documentation du design system dans Zeroheight.','dark-section')
body+=branding('principles','05 / CE QUE J’EN RETIENS','Mon premier vrai travail de design system','Le projet m’a surtout appris qu’un design system ne consiste pas à faire une bibliothèque de composants : il faut d’abord rendre les choix cohérents, nommables et réutilisables.', [('Cohérence','Un même choix visuel doit pouvoir se retrouver à plusieurs endroits.'),('Réutilisation','Un composant doit éviter de recréer la même solution plusieurs fois.'),('Clarté','Les règles doivent être assez simples pour être comprises par quelqu’un d’autre.'),('Évolution','Un système doit pouvoir grandir sans casser l’identité de départ.')])
body+=gallery(['Charte graphique','Styles et tokens','Bibliothèque de composants','Documentation Zeroheight'],'#DDEBCF','De la charte au design system.','La galerie doit montrer la construction du système plutôt qu’uniquement le rendu final.')
html=shell('DRYUP','03 · IDENTITÉ · DESIGN SYSTEM · 2024','Construire une identité graphique et un premier design system pour une marque de fruits lyophilisés.','#DDEBCF',summary('Direction artistique · UI · Design system','Identité + interface','Figma · Zeroheight','Projet de design'),[('overview','Vue d’ensemble'),('identity','Charte'),('tokens','Système'),('components','Composants'),('documentation','Documentation'),('principles','Ce que j’en retiens')],body)
(ROOT/'project-dryup.html').write_text(html,encoding='utf-8')

# AIR UP — accessibilité / multi-device
body=''
body+=block('overview','00 / VUE D’ENSEMBLE','Une expérience pensée pour plusieurs contextes.','AIR UP est présenté sous l’angle de l’accessibilité et de l’adaptation d’une même expérience à plusieurs objectifs : téléphone et montre.', ['Accessibilité','UI/UX','Multi-support'])
body+=media('context','01','CONTEXTE','Identifier ce qui change selon le support','Avant de décliner une interface, il faut comprendre ce que chaque écran permet, ce que l’utilisateur consulte et dans quel contexte il l’utilise.', '#D8F1EA','Analyse des usages et contraintes des supports.')
body+=media('hierarchy','02','HIÉRARCHIE','Décider ce qui mérite de rester visible','Une montre ne peut pas afficher la même quantité d’information qu’un téléphone. La hiérarchie doit donc être pensée avant la mise en page.', '#D8F1EA','Travail de hiérarchie de l’information.','lilac')
body+=media('accessibility','03','ACCESSIBILITÉ','Rendre l’interface compréhensible et utilisable','Contrastes, tailles, zones d’interaction, lisibilité et compréhension deviennent des critères de conception, pas seulement des vérifications finales.', '#D8F1EA','Études d’interface et contrôles d’accessibilité.')
body+=media('devices','04','MULTI-SUPPORT','Adapter sans simplement réduire','Le téléphone et la montre ne doivent pas être deux copies de la même interface. Chacun doit conserver les mêmes repères tout en répondant à ses contraintes.', '#D8F1EA','Comparaison téléphone / montre.','dark-section')
body+=branding('principles','05 / PRINCIPES','Ce que l’accessibilité change dans la conception','Le projet montre que l’accessibilité agit directement sur la hiérarchie et les choix d’interface.', [('Prioriser','Décider ce qui est essentiel avant de réduire une interface.'),('Conserver des repères','Garder une logique commune entre les supports.'),('Adapter les interactions','Tenir compte de la taille, du contexte et des possibilités du support.'),('Vérifier','Contrôler lisibilité, contraste et compréhension.')])
body+=gallery(['Comparaison téléphone / montre','Hiérarchie de l’information','Études d’accessibilité','Interfaces finales'],'#D8F1EA','Une interface, plusieurs façons de l’utiliser.','La galerie doit permettre de comparer les supports et de montrer les choix d’accessibilité.')
html=shell('AIR UP','04 · ACCESSIBILITÉ · INTERFACE · 2024','Penser une même expérience à travers plusieurs objectifs : téléphone, montre et différents contextes d’utilisation.','#D8F1EA',summary('UI/UX · Accessibilité · Conception','Interface multi-supports','Figma · Prototypage','Projet d’interface'),[('overview','Vue d’ensemble'),('context','Contexte'),('hierarchy','Hiérarchie'),('accessibility','Accessibilité'),('devices','Multi-support'),('principles','Principes')],body)
(ROOT/'project-airup.html').write_text(html,encoding='utf-8')

# ERA — game adaptation + graphics/accessibility
body=''
body+=block('overview','00 / VUE D’ENSEMBLE','Transformer un jeu de cartes en expérience en ligne.','ERA part d’un jeu de cartes de football et explore comment transposer son principe dans une expérience numérique, en travaillant principalement le graphisme et l’accessibilité.', ['Jeu','Graphisme','Accessibilité'])
body+=media('original','01','POINT DE DÉPART','Comprendre le jeu original','Avant de dessiner l’interface, il faut identifier les règles, les informations indispensables et les éléments qui font l’identité du jeu de cartes.', '#F2D4D4','Analyse du jeu original et de ses éléments.')
body+=media('transposition','02','TRANSPOSITION','Passer du physique au numérique','L’enjeu est de conserver la logique du jeu tout en adaptant les interactions à un écran : lecture, sélection, actions et feedback.', '#F2D4D4','Premières pistes de transposition numérique.','lilac')
body+=media('graphics','03','GRAPHISME','Construire une identité pour le jeu en ligne','Les cartes, éléments de jeu et écrans doivent former un univers cohérent. Le graphisme sert aussi à rendre les informations rapidement identifiables.', '#F2D4D4','Recherches graphiques et écrans.')
body+=media('accessibility','04','ACCESSIBILITÉ','Rendre le jeu lisible','La couleur, les contrastes, la hiérarchie, les tailles et les retours visuels sont pensés pour ne pas rendre l’information dépendante d’un seul indice.', '#F2D4D4','Études d’accessibilité et d’interface.','dark-section')
body+=branding('principles','05 / PRINCIPES','Les choix qui font passer le jeu à l’écran','ERA est surtout un exercice de transposition : garder l’esprit du jeu tout en construisant une expérience numérique claire.', [('Conserver','Identifier ce qui fait l’identité du jeu original.'),('Traduire','Transformer les actions physiques en interactions numériques.'),('Hiérarchiser','Rendre les informations de jeu immédiatement lisibles.'),('Accessibiliser','Éviter que la compréhension repose uniquement sur la couleur ou un détail visuel.')])
body+=gallery(['Jeu original','Premières cartes / écrans','Direction graphique','Interface finale'],'#F2D4D4','Du jeu de cartes à l’expérience numérique.','Ici, les images doivent raconter la transformation du support physique vers l’interface.')
html=shell('ERA','05 · JEU · GRAPHISME · ACCESSIBILITÉ','Adapter un jeu de cartes de football en expérience en ligne, en travaillant principalement le graphisme et l’accessibilité.','#F2D4D4',summary('UI · Graphisme · Accessibilité','Jeu de cartes → interface','Figma · Prototypage','Projet de conception'),[('overview','Vue d’ensemble'),('original','Point de départ'),('transposition','Transposition'),('graphics','Graphisme'),('accessibility','Accessibilité'),('principles','Principes')],body)
(ROOT/'project-era.html').write_text(html,encoding='utf-8')

# OUT OF SCHOOL — research heavy
body=''
body+=block('overview','00 / VUE D’ENSEMBLE','Chercher avant de concevoir.','OUT OF SCHOOL est présenté comme un projet centré sur la recherche. La page doit surtout montrer la démarche, les éléments observés et ce que j’en ai tiré pour orienter la suite du projet.', ['Recherche utilisateur','Analyse','Synthèse'])
body+=media('question','01','QUESTION','Partir d’une vraie question','La recherche commence par définir ce que l’on cherche à comprendre et les informations nécessaires pour éviter de partir trop vite vers une solution.', '#E2D9EF','Question de recherche et cadre du projet.')
body+=media('research','02','RECHERCHE','Collecter et organiser le contenu','Cette partie peut accueillir les méthodes utilisées, les recherches, les observations, les réponses ou tout autre matériau ayant servi à comprendre le sujet.', '#E2D9EF','Captures de recherche, notes ou contenus collectés.','lilac')
body+=media('analysis','03','ANALYSE','Faire émerger les éléments importants','L’objectif n’est pas de montrer toute la recherche, mais de rendre visible le passage entre les données recueillies et les éléments réellement utiles pour la conception.', '#E2D9EF','Synthèse, regroupements et observations.')
body+=media('insights','04','CONCLUSIONS','Ce que la recherche m’a appris','Cette section rassemble les conclusions principales : ce que j’ai compris, ce qui a changé ma vision du problème et les questions qui restent ouvertes.', '#E2D9EF','Synthèse finale et conclusions.','dark-section')
body+=block('takeaways','05 / PRISE DE RECUL','Une recherche utile parce qu’elle change la manière de concevoir.','Le résultat le plus important du projet n’est pas seulement une liste de réponses : c’est la manière dont la recherche a fait évoluer les choix et les questions de départ.')
body+=gallery(['Question de recherche','Matériaux collectés','Synthèse / analyse','Conclusions'],'#E2D9EF','La recherche, du terrain à la conclusion.','Ici, les visuels doivent montrer les traces concrètes de la recherche et la manière dont elles ont été synthétisées.')
html=shell('OUT OF SCHOOL','06 · RECHERCHE · ANALYSE · 2024','Une étude centrée sur la recherche utilisateur et sur ce que j’en ai tiré pour la suite du projet.','#E2D9EF',summary('Recherche utilisateur · Analyse','Étude / projet de recherche','Figma · outils de recherche','Projet d’étude'),[('overview','Vue d’ensemble'),('question','Question'),('research','Recherche'),('analysis','Analyse'),('insights','Conclusions'),('takeaways','Prise de recul')],body)
(ROOT/'project-outof-school.html').write_text(html,encoding='utf-8')

# RESPIRE — research around burnout, carefully phrased
body=''
body+=block('overview','00 / VUE D’ENSEMBLE','Comprendre une situation avant de proposer une solution.','RESPIRE est un projet de recherche utilisateur autour des personnes en situation de burn-out. La page doit mettre la recherche au premier plan et montrer comment elle permet de mieux comprendre les besoins, les situations et les limites d’une éventuelle solution.', ['Recherche utilisateur','UX research','Analyse'])
body+=media('framing','01','CADRAGE','Définir ce que je cherche à comprendre','Le sujet demande de préciser les situations étudiées, les questions de recherche et les limites du projet avant de recueillir des informations.', '#DCE8E0','Cadre de recherche et questions de départ.')
body+=media('field','02','RECHERCHE','Recueillir des expériences et des besoins','Cette partie accueille les matériaux de recherche réellement produits : entretiens, témoignages, observations, recherches documentaires ou autres contenus utilisés dans le projet.', '#DCE8E0','Contenus issus de la recherche.','lilac')
body+=media('analysis','03','ANALYSE','Faire ressortir les besoins','La synthèse permet de regrouper les éléments récurrents, les différences de situations et les besoins qui peuvent réellement guider la conception.', '#DCE8E0','Synthèse et analyse des résultats.')
body+=media('conclusion','04','CONCLUSION','Ce que je retiens de la recherche','La conclusion ne cherche pas à simplifier une expérience complexe. Elle rassemble ce que la recherche permet réellement d’affirmer et les points qui mériteraient d’être approfondis.', '#DCE8E0','Conclusions et pistes de réflexion.','dark-section')
body+=branding('principles','05 / POSTURE','Une recherche qui laisse de la place à la nuance','Sur un sujet sensible, le travail de recherche est aussi un travail de posture : écouter, ne pas surinterpréter et distinguer ce que les données montrent de ce que l’on imagine.', [('Écouter','Donner de la place aux expériences et aux mots des personnes.'),('Nuancer','Ne pas réduire des situations différentes à un seul profil.'),('Synthétiser','Faire émerger des besoins sans effacer la complexité.'),('Questionner','Utiliser les résultats pour ouvrir de nouvelles pistes plutôt que conclure trop vite.')])
body+=gallery(['Cadre de recherche','Matériaux recueillis','Synthèse','Conclusions'],'#DCE8E0','Une page centrée sur la recherche.','Les images doivent surtout montrer les traces du travail de recherche et la manière dont elles ont été transformées en enseignements.')
html=shell('RESPIRE','07 · RECHERCHE UTILISATEUR · UX · 2024','Une recherche utilisateur autour des personnes en situation de burn-out, avec une attention particulière portée à la compréhension des besoins et des situations.','#DCE8E0',summary('UX research · Analyse','Projet de recherche','Outils de recherche · Figma','Projet d’étude'),[('overview','Vue d’ensemble'),('framing','Cadrage'),('field','Recherche'),('analysis','Analyse'),('conclusion','Conclusion'),('principles','Posture')],body)
(ROOT/'project-respire.html').write_text(html,encoding='utf-8')

# GIANTIS — AI experiment, more visual
body=''
body+=block('overview','00 / VUE D’ENSEMBLE','Apprendre en expérimentant avec l’IA générative.','GIANTIS est un projet réalisé il y a environ deux ans autour de la création d’images et de textes avec Midjourney et ChatGPT. L’intérêt du projet est de montrer l’apprentissage par l’essai, l’itération et la sélection.', ['IA générative','Image','Texte'])
body+=media('first-tests','01','PREMIERS ESSAIS','Comprendre ce que l’outil sait faire','Les premières expérimentations servent à observer les possibilités, les limites et la manière dont une formulation modifie le résultat.', '#F0E3B8','Premiers essais Midjourney et ChatGPT.')
body+=media('prompts','02','PROMPTS','Apprendre à mieux formuler','Le travail devient progressivement plus précis : décrire une intention, donner des références, comparer les résultats et ajuster les demandes.', '#F0E3B8','Prompts, variations et comparaisons.','lilac')
body+=media('production','03','PRODUCTION','Construire un univers à partir des générations','Les images et textes sélectionnés sont ensuite utilisés comme matière pour créer des contenus cohérents autour du projet.', '#F0E3B8','Sélection d’images et contenus générés.')
body+=media('limits','04','RECUL','Comprendre la place du regard humain','L’expérimentation montre aussi ce qui ne fonctionne pas : incohérences, résultats imprécis ou décalage entre une intention et une génération. La sélection et la direction restent essentielles.', '#F0E3B8','Comparaisons, sélections et conclusions.','dark-section')
body+=branding('principles','05 / APPRENTISSAGES','Ce que cette expérimentation m’a appris','GIANTIS est intéressant parce qu’il montre une étape d’apprentissage : avant de parler de production automatisée, il fallait apprendre à dialoguer avec les outils.', [('Expérimenter','Tester rapidement plusieurs directions avant de figer une idée.'),('Itérer','Modifier les consignes et comparer les résultats.'),('Sélectionner','Comprendre qu’un résultat généré n’est pas automatiquement un bon résultat.'),('Diriger','Garder une intention graphique et éditoriale humaine.')])
body+=gallery(['Premiers essais','Prompts / variations','Images générées','Résultats sélectionnés'],'#F0E3B8','Une expérimentation à montrer par les images.','La galerie est volontairement importante ici : les comparaisons entre générations racontent une grande partie du projet.')
html=shell('GIANTIS','08 · IA · IMAGE · TEXTE · 2024','Expérimenter la création d’images et de textes entièrement avec l’IA, avec Midjourney et ChatGPT, il y a environ deux ans.','#F0E3B8',summary('Direction artistique · IA générative','Expérimentation graphique','Midjourney · ChatGPT','Projet expérimental'),[('overview','Vue d’ensemble'),('first-tests','Premiers essais'),('prompts','Prompts'),('production','Production'),('limits','Recul'),('principles','Apprentissages')],body)
(ROOT/'project-giantis.html').write_text(html,encoding='utf-8')

print('Pages réécrites : Torsch, Dryup, Air Up, Era, Out of School, Respire, Giantis')
