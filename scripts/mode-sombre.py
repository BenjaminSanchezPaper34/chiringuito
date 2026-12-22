#!/usr/bin/env python3
"""
Paper34 · mode sombre du Chiringuito (option B du kit PAPER34-DESIGN-KIT/MODE-SOMBRE.md).

Le site clair n'est pas touché : tout le sombre vit dans css/sombre.css, une couche qui ne
s'applique que quand l'appareil est en apparence sombre (ou que le visiteur l'a choisi avec
le bouton soleil/lune). Elle redéfinit les couleurs PAR RÔLE (papier, carte, encre, texte,
titre) et laisse intactes les zones qui ont déjà leurs propres couleurs (hero vidéo, galerie
et artistes déjà sombres, footer lagon, menu mobile, cards des soirées, en-têtes lagon).

Relancer après une modification des tokens ou l'ajout d'une page :
    python3 scripts/mode-sombre.py
Le script est idempotent (marqueurs MODE-SOMBRE:* dans chaque page).
"""
import pathlib, re

RACINE = pathlib.Path(__file__).resolve().parent.parent

PAGES = [
    'index.html', 'carte/index.html', 'carte/apres-midi/index.html', 'boissons/index.html',
    'reserver/index.html', 'reserver/table/index.html', 'reserver/bain-de-soleil/index.html',
    'mentions-legales/index.html', 'confidentialite/index.html', 'opening-2026/index.html',
]

# ── Tokens sombres « Lagon de nuit » ─────────────────────────────────────────────────────
# Fond quasi noir bleuté (jamais #000 : traînées OLED), texte lait chaud (jamais blanc pur),
# lagon éclairci pour rester ≥ 4,5:1 quand il sert de texte.
TOKENS = """
  --papier: #0C1315;      /* fond de page (remplace le blanc) */
  --papier-2: #111A1D;    /* fond alterné (remplace gray-50) */
  --carte: #172327;       /* cartes, encadrés, champs (bg-white dans une section) */
  --carte-2: #1E2C30;     /* puces, pastilles (gray-100/200) */
  --bord: rgba(150, 195, 200, 0.16);
  --encre: #ECE5D8;       /* titres (gray-900) */
  --texte: #C8C1B4;       /* texte courant (gris chaud #575756) */
  --texte-2: #9C978D;     /* texte secondaire (gris sable #8A8A89) */
  --titre: #34C3CD;       /* lagon quand il est TEXTE (titres Parisienne, liens) */
  --titre-fort: #62D4DB;  /* survol des liens lagon */
  --nuit: #070B0D;        /* sections déjà sombres, encore plus profondes que le fond */
"""

# Zones qui gardent leurs couleurs en sombre (déjà sombres ou peintes de leur propre monde)
FIXE = ('#accueil, #galerie, #artistes, #contact, #mobile-menu, #navbar, #hamburger, '
        '.soiree-card, header.bg-gradient-to-b, .theme-fixe')
HORS = f':not(:where({FIXE}) *)'


def regles(s):
    """Règles sombres, préfixées par le sélecteur s (spécificité nulle grâce à :where,
    pour que les survols Tailwind :hover gardent la main)."""
    p = f':where({s})'
    r = []
    a = r.append
    a(f'{p} {{ color-scheme: dark; background: var(--papier); }}')
    a(f'{p} body {{ background: var(--papier); color: var(--texte); }}')
    # Fonds
    a(f'{p} .bg-white{HORS} {{ background-color: var(--carte); }}')
    a(f'{p} section.bg-white{HORS}, {p} body.bg-white {{ background-color: var(--papier); }}')
    a(f'{p} .bg-gray-50{HORS} {{ background-color: var(--papier-2); }}')
    a(f'{p} :is(.bg-gray-100, .bg-gray-200){HORS} {{ background-color: var(--carte-2); }}')
    for al in (95, 90, 80, 70, 60, 40):
        a(f'{p} .bg-white\\/{al}{HORS} {{ background-color: rgb(23 35 39 / {al/100}); }}')
    a(f'{p} .bg-\\[\\#0F1B23\\] {{ background-color: var(--nuit); }}')
    # Textes
    a(f'{p} .text-gray-900{HORS} {{ color: var(--encre); }}')
    a(f'{p} :is(.text-text, .text-gray-600, .text-gray-700){HORS} {{ color: var(--texte); }}')
    a(f'{p} :is(.text-text-light, .text-gray-400, .text-gray-500){HORS} {{ color: var(--texte-2); }}')
    for al in (60, 70, 80):
        a(f'{p} .text-text-light\\/{al}{HORS} {{ color: rgb(156 151 141 / {al/100}); }}')
    a(f'{p} .text-gray-300{HORS} {{ color: rgb(156 151 141 / 0.6); }}')
    a(f'{p} .text-brand{HORS} {{ color: var(--titre); }}')
    a(f'{p} :is(.hover\\:text-brand:hover, .group:hover .group-hover\\:text-brand){HORS} {{ color: var(--titre); }}')
    a(f'{p} :is(.hover\\:text-brand-dark:hover, .group:hover .group-hover\\:text-brand-dark){HORS} {{ color: var(--titre-fort); }}')
    a(f'{p} .group:hover .group-hover\\:text-text{HORS} {{ color: var(--encre); }}')
    a(f'{p} .placeholder-gray-400::placeholder {{ color: var(--texte-2); }}')
    # Pages légales : textes sans classe, colorés par un <style> local (h2, p, li, a.lien)
    a(f'{p} main h2:not([class]) {{ color: var(--encre); }}')
    a(f'{p} main :is(p, li):not([class]) {{ color: var(--texte); }}')
    a(f'{p} main a.lien {{ color: var(--titre); }}')
    # Bordures et filets
    a(f'{p} :is(.border-gray-100, .border-gray-200, .border-gray-300, .border-gray-200\\/60){HORS} {{ border-color: var(--bord); }}')
    a(f'{p} .divide-gray-100 > * + *, {p} .divide-gray-200 > * + * {{ border-color: var(--bord); }}')
    a(f'{p} .menu-item-line {{ background-image: linear-gradient(to right, #2E3E42 33%, transparent 0%); }}')
    # Photos : à peine atténuées, jamais recolorées (les SVG/logos ne bougent pas)
    a(f'{p} :is(main, #avis, #partenaires) img:not([src$=".svg"]){HORS} {{ filter: brightness(0.9); }}')
    a(f'{p} .artist-bg, {p} .gal-tile img {{ filter: brightness(0.92); }}')
    # Champs de formulaire hors classes Tailwind
    a(f'{p} :is(input, textarea, select):not([type=checkbox]):not([type=radio]){HORS} {{ background-color: var(--carte); color: var(--encre); border-color: var(--bord); }}')
    return '\n'.join(r)


CSS = f"""/* Mode sombre « Lagon de nuit », généré par scripts/mode-sombre.py : ne pas éditer à la main.
   Ne s'applique qu'en apparence sombre (appareil) ou sur choix du bouton soleil/lune.
   Le bloc est écrit deux fois : @media (choix de l'appareil) et [data-theme=dark] (choix forcé). */

:root {{ color-scheme: light dark; }}
:root[data-theme="light"] {{ color-scheme: light; }}

@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{{TOKENS}  }}
{regles(':root:not([data-theme="light"])')}
}}

:root[data-theme="dark"] {{{TOKENS}}}
{regles(':root[data-theme="dark"]')}

/* Bouton soleil/lune : une seule icône visible selon le thème effectif */
.theme-toggle .icone-soleil {{ display: none; }}
:root[data-theme="dark"] .theme-toggle .icone-soleil {{ display: block; }}
:root[data-theme="dark"] .theme-toggle .icone-lune {{ display: none; }}
@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) .theme-toggle .icone-soleil {{ display: block; }}
  :root:not([data-theme="light"]) .theme-toggle .icone-lune {{ display: none; }}
}}
"""

TETE = """<!-- MODE-SOMBRE:TETE (scripts/mode-sombre.py) -->
  <meta name="color-scheme" content="light dark"/>
  <script>try{var t=localStorage.getItem('theme');if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}catch(e){}</script>
  <link rel="stylesheet" href="/css/sombre.css"/>
  <!-- /MODE-SOMBRE:TETE -->"""

ICONES = ('<svg class="icone-lune w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
          'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>'
          '<svg class="icone-soleil w-5 h-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
          'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/>'
          '<path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>')

STYLE_BOUTON = ('theme-toggle w-11 h-11 rounded-full bg-white/15 backdrop-blur-md border border-white/25 text-white '
                'flex items-center justify-center hover:bg-white/25 transition-colors duration-300')


def bouton(classes_position):
    return (f'<!-- MODE-SOMBRE:BOUTON -->\n'
            f'  <button type="button" class="{STYLE_BOUTON} {classes_position}" aria-label="Passer en mode sombre" '
            f'data-label-sombre="Passer en mode sombre" data-label-clair="Passer en mode clair">{ICONES}</button>\n'
            f'  <!-- /MODE-SOMBRE:BOUTON -->')


PIED = """<!-- MODE-SOMBRE:PIED (scripts/mode-sombre.py) -->
  <script>
    (function () {
      var b = document.querySelector('.theme-toggle'); if (!b) return;
      var mq = window.matchMedia('(prefers-color-scheme: dark)'), html = document.documentElement;
      var sys = function () { return mq.matches ? 'dark' : 'light'; };
      var eff = function () { return html.dataset.theme || sys(); };
      var maj = function () { b.setAttribute('aria-label', eff() === 'dark' ? b.dataset.labelClair : b.dataset.labelSombre); };
      b.addEventListener('click', function () {
        var s = eff() === 'dark' ? 'light' : 'dark';
        // revenir au mode de l'appareil efface le choix (retour à l'automatique)
        try {
          if (s === sys()) { delete html.dataset.theme; localStorage.removeItem('theme'); }
          else { html.dataset.theme = s; localStorage.setItem('theme', s); }
        } catch (e) { html.dataset.theme = s; }
        maj();
      });
      mq.addEventListener('change', maj); maj();
    })();
  </script>
  <!-- /MODE-SOMBRE:PIED -->
</body>"""


def main():
    (RACINE / 'css/sombre.css').write_text(CSS)
    for rel in PAGES:
        f = RACINE / rel
        h = f.read_text()
        # nettoyage des blocs d'un passage précédent (idempotence)
        h = re.sub(r'\s*<!-- MODE-SOMBRE:(TETE|BOUTON|PIED)[^>]*-->.*?<!-- /MODE-SOMBRE:\1 -->', '', h, flags=re.S)
        if '</body>' not in h:
            h = h.replace('\n</html>', '\n</body>\n</html>')
        lien = re.search(r'\n(\s*)<link rel="stylesheet" href="/css/tailwind.css"/>', h)
        assert lien, rel
        h = h[:lien.end()] + '\n  ' + TETE + h[lien.end():]
        if rel == 'index.html':
            # accueil : à côté du hamburger sur mobile, à droite de la barre sur ordinateur
            ancre = '<!-- Mobile hamburger (hors nav pour etre au dessus de tout) -->'
            assert ancre in h
            h = h.replace(ancre, bouton('fixed top-5 right-[4.25rem] md:right-6 z-[80]') + '\n  ' + ancre, 1)
        else:
            m = re.search(r'<header class="(?:relative )?text-center pt-8 pb-6 px-6 bg-gradient-to-b from-brand to-brand-dark">', h)
            assert m, rel
            nouveau = m.group(0) if 'relative' in m.group(0) else m.group(0).replace('class="text-center', 'class="relative text-center')
            h = h[:m.start()] + nouveau + '\n    ' + bouton('absolute top-4 right-4') + h[m.end():]
        assert h.count('</body>') == 1, rel
        h = h.replace('</body>', PIED, 1)
        f.write_text(h)
        print('✓', rel)
    # 404 : page autonome sans thème sombre dessiné → clair assumé (Safari ne la repeint pas)
    f = RACINE / '404.html'
    h = f.read_text()
    if 'name="color-scheme"' not in h:
        h = h.replace('<head>', '<head>\n  <meta name="color-scheme" content="light only"/>', 1)
        f.write_text(h)
        print('✓ 404.html (clair assumé)')


if __name__ == '__main__':
    main()
