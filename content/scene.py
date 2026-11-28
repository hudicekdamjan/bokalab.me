# Ilustracija na početnoj (Boka na ekranu) i zajednički SVG gradijenti
DEFS = r"""<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A3A7A"/><stop offset=".6" stop-color="#E0705A"/><stop offset="1" stop-color="#FFB46B"/></linearGradient>
        <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2EC8F0"/><stop offset="1" stop-color="#0040C0"/></linearGradient>
        <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE14D"/><stop offset="1" stop-color="#FF5A1F"/></linearGradient>
        <linearGradient id="m1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6E5A8C"/><stop offset="1" stop-color="#4A4E7A"/></linearGradient>
        <linearGradient id="m2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2D3E66"/><stop offset="1" stop-color="#1C2A4A"/></linearGradient>
        <linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient>
        <clipPath id="scr"><rect x="250" y="56" width="740" height="430" rx="14"/></clipPath>
      </defs></svg>"""

SCENE = r"""<svg viewBox="0 0 1240 520" preserveAspectRatio="xMidYMax slice" aria-hidden="true">

      <rect width="1240" height="520" fill="#101820"/>
      <path d="M0 520 Q300 400 620 470 T1240 400 V520 Z" fill="#FF5A1F" opacity=".12"/>
      <rect x="236" y="42" width="768" height="478" rx="26" fill="#E8EEF4"/>
      <rect x="244" y="50" width="752" height="470" rx="20" fill="#0B1E33"/>
      <g clip-path="url(#scr)">
        <rect x="250" y="56" width="740" height="430" fill="url(#sky)"/>
        <circle cx="700" cy="300" r="74" fill="url(#sun)"/>
        <path d="M250 330 L340 230 L410 290 L500 180 L600 300 L640 270 L700 330 Z" fill="url(#m1)"/>
        <path d="M620 330 L720 220 L800 280 L880 200 L990 310 V330 Z" fill="url(#m1)"/>
        <path d="M250 360 L330 280 L400 330 L470 270 L560 352 Z" fill="url(#m2)"/>
        <path d="M720 352 L820 262 L900 318 L990 250 V360 Z" fill="url(#m2)"/>
        <g fill="#FFE9B0" opacity=".9"><rect x="372" y="330" width="6" height="8"/><rect x="386" y="326" width="6" height="8"/><rect x="842" y="318" width="6" height="8"/><rect x="858" y="322" width="6" height="8"/><rect x="874" y="314" width="6" height="8"/></g>
        <rect x="250" y="346" width="740" height="140" fill="url(#sea)"/>
        <rect x="660" y="352" width="80" height="4" rx="2" fill="#FFE14D" opacity=".8"/><rect x="672" y="366" width="56" height="4" rx="2" fill="#FFB627" opacity=".6"/><rect x="684" y="380" width="32" height="4" rx="2" fill="#FF8A3D" opacity=".5"/>
        <g fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="3" stroke-linecap="round"><path d="M300 420 q20 -10 40 0 t40 0"/><path d="M820 440 q20 -10 40 0 t40 0 t40 0"/><path d="M520 460 q20 -10 40 0 t40 0"/></g>
        <g class="boat"><path d="M512 270 V392 H578 Z" fill="#fff"/><path d="M505 290 V392 H462 Z" fill="#fff" opacity=".85"/><path d="M450 398 H592 L576 416 H468 Z" fill="#FF5A1F"/><path d="M468 418 H576" stroke="#0B1E33" stroke-opacity=".3" stroke-width="3"/></g>
        <rect x="250" y="56" width="740" height="430" fill="url(#gl)"/>
        <rect x="250" y="56" width="740" height="40" fill="#0B1E33" opacity=".55"/>
        <circle cx="274" cy="76" r="6" fill="#FF5A1F"/><circle cx="294" cy="76" r="6" fill="#FFB627"/><circle cx="314" cy="76" r="6" fill="#2EF2FF"/>
        <rect x="340" y="67" width="300" height="18" rx="9" fill="#fff" opacity=".18"/>
      </g>
      <g transform="translate(40 120)"><rect width="250" height="150" rx="16" fill="#2B333D" stroke="#3A4552"/><text x="20" y="34" fill="#A9B7C6" font-family="Inter,sans-serif" font-size="14">Jezici sajta</text><rect x="20" y="52" width="58" height="36" rx="10" fill="#0057FF"/><text x="49" y="76" text-anchor="middle" fill="#fff" font-family="Montserrat,sans-serif" font-weight="800" font-size="16">ME</text><rect x="86" y="52" width="58" height="36" rx="10" fill="#0057FF"/><text x="115" y="76" text-anchor="middle" fill="#fff" font-family="Montserrat,sans-serif" font-weight="800" font-size="16">EN</text><rect x="152" y="52" width="78" height="36" rx="10" fill="none" stroke="#FF5A1F" stroke-width="2" stroke-dasharray="5 4"/><text x="191" y="76" text-anchor="middle" fill="#FFB627" font-family="Montserrat,sans-serif" font-weight="800" font-size="16">+ RU</text><text x="20" y="124" fill="#A9B7C6" font-family="Inter,sans-serif" font-size="13">Dodatni jezici trenutno gratis</text></g>
      <g transform="translate(950 300)"><rect width="250" height="128" rx="16" fill="#2B333D" stroke="#3A4552"/><circle cx="36" cy="38" r="16" fill="url(#sun)"/><text x="64" y="44" fill="#fff" font-family="Montserrat,sans-serif" font-weight="700" font-size="16">Nova rezervacija</text><rect x="20" y="72" width="170" height="10" rx="5" fill="#3A4552"/><rect x="20" y="94" width="120" height="10" rx="5" fill="#3A4552"/></g>
      <g transform="translate(1010 110)"><rect width="190" height="140" rx="16" fill="#2B333D" stroke="#3A4552"/><rect x="18" y="18" width="40" height="40" rx="10" fill="#0057FF"/><rect x="68" y="18" width="40" height="40" rx="10" fill="#2EF2FF"/><rect x="118" y="18" width="40" height="40" rx="10" fill="#FF5A1F"/><rect x="18" y="74" width="154" height="10" rx="5" fill="#3A4552"/><rect x="18" y="96" width="100" height="10" rx="5" fill="#3A4552"/><text x="18" y="128" fill="#A9B7C6" font-family="Inter,sans-serif" font-size="12">Paleta brenda</text></g>
    </svg>"""
