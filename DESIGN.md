# DESIGN.md — Le Chiringuito · Vias-Plage

> Rétro-formalisation (30/08/2026) de la DA existante, validée de fait par le client au fil
> de la saison 2026. Ce document décrit ce qui EST — il sert de référence anti-dérive pour
> toutes les évolutions futures. Toute refonte visuelle passe par Benjamin.

**Secteur** : restaurant / plage privée / bar — saisonnier, festif, familial
**Personnalité en 3 mots** : solaire, festif, les-pieds-dans-le-sable
**Références** : DA historique du lieu (logo, bleu lagon) — pas de refonte, continuité de marque

---

## 1. Tokens couleurs

| Nom | Hex | Variable (Tailwind) | Rôle (argumenté) |
|-----|-----|---------------------|------------------|
| Bleu lagon | `#009BA4` | `brand` | L'unique décision chromatique permanente du système : CTA de réservation, liens, titres de section, fond du footer. C'est le bleu du logo — il relie le site à l'enseigne physique. |
| Lagon profond | `#007A82` | `brand-dark` | États hover du bleu lagon et cœur du dégradé footer. Depuis le 23/12/2026, aussi le lagon des petits textes et des boutons à texte blanc (5,1:1, le `brand` ne fait que 3,4:1). |
| Lagon clair | `#00B8C4` | `brand-light` | Respirations ponctuelles (dégradés, icônes) — jamais porteur d'action. |
| Gris chaud | `#575756` | `text` | Texte courant — gris chaud plutôt que noir, hérité de la papeterie du lieu. |
| Gris sable | `#6E6E6D` | `text-light` | Texte secondaire, sous-titres, microcopies (foncé le 23/12/2026 : 5,1:1 sur blanc). |
| Blanc / gris pâle | `#FFFFFF` / `gray-50` | — | Alternance des fonds de section (voir Interdits). |

**Exception maîtrisée — les cards soirées** : chaque événement a droit à son propre monde
chromatique (crème Opening, vert Coachella, bleu/rouge Porto Rico Reggaeton, orange Aperol,
violet nocturne Closing). C'est le seul endroit du site où la palette s'ouvre : l'ambiance
de la card (et de sa pill hero dérivée) EST l'identité visuelle de la soirée.

## 2. Typographie

- **Fonctionnelle** : Inter (300–700) — corps, nav, UI. Auto-hébergée (`/fonts/`, woff2
  latin + latin-ext) depuis le 30/08/2026 — licence OFL, ok commercial.
- **Display** : Parisienne (400) — droit d'apparaître UNIQUEMENT sur les titres de section
  et les grands moments émotionnels (hero, chiffres du dashboard). Jamais en corps de texte.
- Tailles : corps `text-base`, descriptions `text-sm`, `text-xs`/`text-[10px]` réservés aux
  microcopies sous CTA, badges et mentions. Grands titres responsives (`text-5xl → 7xl`).
- **Jamais de CDN de polices tiers (CNIL)** — appliqué.

## 3. Matière

- **Rayons** : `rounded-3xl` (cards), `rounded-full` (boutons pill, badges)
- **Ombres** : neutres, discrètes au repos (`shadow-sm`) montant au survol (`shadow-2xl`) ;
  glows teintés réservés aux pills hero événementielles (couleur de l'événement)
- **Espacements** : sections `py-20 md:py-28`, grilles `gap-5/6`
- **Grain** : classe `noise` sur certaines sections claires (menu, soirées, FAQ)

## 4. Animation

- **Moteur unique** : GSAP + ScrollTrigger (auto-hébergés) + Lenis smooth scroll. Un seul
  moteur par élément — pas de Motion (site statique, pas de React).
- **Tempo** : reveals 0.6–0.9 s, fade + translateY(30-50 px), staggers 0.1–0.15 s
- **Au scroll** : `.reveal` sur les blocs, split-text du hero, compteurs Instagram
- **Ne bouge jamais** : le texte courant, les cartes/menus, les pages légales
- **Effet signature** : la pill hero événementielle — dégradé aux couleurs de la soirée en
  cours + glow pulsé (`hero-cta-glow`), déposée puis retirée au fil du calendrier. Le hero
  vit au rythme des soirées.
- `prefers-reduced-motion` respecté (animations coupées) ; vidéos bas de page en
  chargement différé (IntersectionObserver + repli scroll).

## 5. Interdits de ce projet

- Le bleu lagon ne sert jamais de fond de section courante (réservé au footer et aux CTA)
- Pas deux sections adjacentes au même fond (alternance blanc / gris-50 / sombre)
- Les mondes chromatiques des soirées restent DANS leurs cards (+ pill hero dérivée) —
  ils ne contaminent jamais le reste du site
- Pas de glassmorphism hors badges des cards événements (backdrop-blur léger toléré là)
- Aucune animation sur les contenus utilitaires (cartes, prix, FAQ, légal)
- Esthétique template gratuit, presets d'origine, deux moteurs sur un même élément

## 6. Apparence : B, vrai thème sombre « Lagon de nuit » (15/12/2026)

Choix B du kit `PAPER34-DESIGN-KIT/MODE-SOMBRE.md` : sombre automatique selon l'appareil, bouton
soleil/lune pour forcer (à côté du burger sur mobile, en haut à droite sur ordinateur et dans
l'en-tête lagon des sous-pages). Le clair est strictement inchangé : tout le sombre vit dans
`css/sombre.css`, généré par `scripts/mode-sombre.py` (à relancer si une page est ajoutée).

| Rôle | Sombre | Remplace |
|------|--------|----------|
| papier | `#0C1315` | blanc (fond de page) |
| papier-2 | `#111A1D` | gray-50 (fond alterné) |
| carte | `#172327` | bg-white dans une section (cartes, encadrés, popups) |
| encre | `#ECE5D8` | gray-900 (titres) |
| texte / texte-2 | `#C8C1B4` / `#9C978D` | gris chaud / gris sable |
| titre | `#34C3CD` | bleu lagon quand il est texte (≥ 4,5:1) |
| nuit | `#070B0D` | sections déjà sombres (galerie, artistes) |

Zones qui gardent leurs couleurs : hero vidéo, galerie, artistes, footer lagon, menu mobile,
burger, cards des soirées (leurs mondes chromatiques), en-têtes lagon des sous-pages.
Photos atténuées à 90 %, jamais recolorées. 404 en clair assumé (`light only`).

---
*Rétro-formalisé le 30/08/2026 — à valider par Benjamin (aucun impact visuel : constat de l'existant).*
