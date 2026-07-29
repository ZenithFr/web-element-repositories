#!/usr/bin/env python3
"""Add a Pricing column to every table in the README."""
import re

with open('/home/brain/web-element-repositories/README.md', 'r') as f:
    content = f.read()

# Pricing data keyed by site name (first word of the link text after ⭐ if present)
# Categories: Fully free, Paid with free, Mostly free with few paid, Fully paid or mostly paid
PRICING = {
    # ===== Component Libraries =====
    "shadcn/ui": "Fully free",
    "Material UI (MUI)": "Fully free",
    "Ant Design": "Fully free",
    "Radix UI": "Fully free",
    "Headless UI": "Fully free",
    "Uiverse": "Fully free",
    "HyperUI": "Fully free",
    "Float UI": "Fully free",
    "Meraki UI": "Fully free",
    "Sailboat UI": "Fully free",
    "Kometa UI": "Fully free",
    "Preline": "Fully free",
    "Wicked Blocks": "Fully free",
    "Mamba UI": "Fully free",
    "Tailblocks": "Fully free",
    "DaisyUI": "Fully free",
    "Flowbite": "Fully free",
    "Tremor": "Fully free",
    "Mantine": "Fully free",
    "Chakra UI": "Fully free",
    "PrimeReact": "Fully free",
    "PrimeVue": "Fully free",
    "Nuxt UI": "Fully free",
    "Vuetify": "Fully free",
    "Element Plus": "Fully free",
    "Naive UI": "Fully free",
    "Skeleton": "Fully free",
    "Base UI": "Fully free",
    "Ark UI": "Fully free",
    "Park UI": "Fully free",
    "Ripped UI": "Fully free",
    "Kitwind": "Fully free",
    "Pines UI": "Fully free",
    "UI Snippets": "Fully free",
    "Kutty": "Fully free",
    "Quasar": "Fully free",
    "React Bootstrap": "Fully free",
    "Smelte": "Fully free",
    "Reach UI": "Fully free",
    "Tailwind Kit": "Fully free",
    "Blocks UI": "Fully free",
    "Tailwind Templates": "Fully free",
    "Tailwind Toolbox": "Fully free",
    "Onsen UI": "Fully free",
    "Framework7": "Fully free",
    "Semantic UI React": "Fully free",
    "ReactStrap": "Fully free",
    # ===== UI Gallery =====
    "Dribbble": "Mostly free with few paid",
    "Awwwards": "Mostly free with few paid",
    "Mobbin": "Mostly free with few paid",
    "Behance": "Fully free",
    "Lapa Ninja": "Fully free",
    "Collect UI": "Fully free",
    "UI Garage": "Fully free",
    "Land Book": "Fully free",
    "Site Inspire": "Fully free",
    "One Page Love": "Fully free",
    "Design Vault": "Mostly free with few paid",
    "UI Sources": "Mostly free with few paid",
    "Screenlane": "Fully free",
    "Calltoidea": "Fully free",
    "Hover States": "Fully free",
    "Pttrns": "Mostly free with few paid",
    "SaaS Pages": "Fully free",
    "Refero": "Mostly free with few paid",
    "Component Gallery": "Fully free",
    "UI Design Daily": "Fully free",
    "Best Website Gallery": "Fully free",
    "HTTPSTER": "Fully free",
    "Made for Design": "Fully free",
    "SaaS Landing Page": "Fully free",
    "Minimal Gallery": "Fully free",
    "Admire the Web": "Fully free",
    # ===== Button Collections =====
    "CSS Scan Buttons": "Fully free",
    "Hover.css": "Fully free",
    "Marko's CSS Buttons": "Fully free",
    "Buttons.cool": "Fully free",
    "CSS Button Creator": "Fully free",
    "EvilButtons": "Fully free",
    "Best CSS Button Generator": "Fully free",
    "CSS3 Button Generator": "Fully free",
    "Neumorphism Button Generator": "Fully free",
    "UI Buttons": "Fully free",
    # ===== Icon Repositories =====
    "Font Awesome": "Mostly free with few paid",
    "Iconify": "Fully free",
    "Lucide": "Fully free",
    "Heroicons": "Fully free",
    "Material Symbols": "Fully free",
    "icons0": "Fully free",
    "Feather Icons": "Fully free",
    "Phosphor Icons": "Fully free",
    "Remix Icon": "Fully free",
    "Tabler Icons": "Fully free",
    "Boxicons": "Mostly free with few paid",
    "Simple Icons": "Fully free",
    "The Noun Project": "Paid with free",
    "Flaticon": "Paid with free",
    "Icons8": "Paid with free",
    "SVG Repo": "Fully free",
    "Iconscout": "Paid with free",
    "Bootstrap Icons": "Fully free",
    "CSS.gg": "Fully free",
    "Eva Icons": "Fully free",
    "Ion Icons": "Fully free",
    "Teeny Icons": "Fully free",
    "Majesticons": "Fully free",
    "Unicons": "Fully free",
    "Icon Buddy": "Fully free",
    "System UIcons": "Fully free",
    # ===== Color & Gradient Tools =====
    "Coolors": "Fully free",
    "Huemint": "Fully free",
    "Realtime Colors": "Fully free",
    "Color Hunt": "Fully free",
    "Contrast Ratio": "Fully free",
    "UI Gradient": "Fully free",
    "Gradient Hunt": "Fully free",
    "Web Gradients": "Fully free",
    "CSS Gradient": "Fully free",
    "Mesh Gradient": "Fully free",
    "Grabient": "Fully free",
    "My Color Space": "Fully free",
    "Colormind": "Fully free",
    "Color Designer": "Fully free",
    "Tailwind Ink": "Fully free",
    "Palettable": "Fully free",
    "Accessible Color Generator": "Fully free",
    "Color.review": "Fully free",
    # ===== Loading Spinners & CSS Animations =====
    "Animate.css": "Fully free",
    "Animista": "Fully free",
    "CSS Loaders": "Fully free",
    "Loading.io": "Paid with free",
    "Whirl": "Fully free",
    "CSS Loader": "Fully free",
    "Spinkit": "Fully free",
    "Keyframes.app": "Fully free",
    "CSS Wand": "Fully free",
    "Epic Spinners": "Fully free",
    "Magic Animations": "Fully free",
    "NProgress": "Fully free",
    "CSS Wind": "Fully free",
    # ===== Tailwind-Specific =====
    "Tailwind UI": "Fully paid or mostly paid",
    "Tailwind Components": "Fully free",
    "Pagedone": "Fully free",
    "Treact": "Fully free",
    "Windmill Dashboard": "Fully free",
    "Tailwind Flex": "Fully free",
    "Tailgrids": "Fully free",
    "Pines UI": "Fully free",
    "Creative Tim (Tailwind)": "Paid with free",
    "Tailwind Awesome": "Fully free",
    # ===== Code Snippet Collections =====
    "CodePen": "Fully free",
    "CSS-Tricks Snippets": "Fully free",
    "Codrops": "Fully free",
    "Smashing Magazine": "Mostly free with few paid",
    "30 Seconds of Code": "Fully free",
    "CodeSandbox": "Paid with free",
    "FreeFrontend": "Fully free",
    "CSS Scan": "Fully free",
    "CSS Reference": "Fully free",
    "Devhints": "Fully free",
    "OverAPI": "Fully free",
    "QuickRef.ME": "Fully free",
    "HTML Cheatsheet": "Fully free",
    # ===== Layout, Grid & Shape =====
    "CSS Layout": "Fully free",
    "Clippy": "Fully free",
    "Grid by Example": "Fully free",
    "Fancy Border Radius": "Fully free",
    "Layoutit!": "Fully free",
    "CSS Grid Generator": "Fully free",
    "Neumorphism": "Fully free",
    "Glassmorphism": "Fully free",
    "Shadows": "Fully free",
    "Smooth Shadow": "Fully free",
    "Gridlover": "Fully free",
    "Flexbox Patterns": "Fully free",
    "CSS Gridish": "Fully free",
    "The Shapes of CSS": "Fully free",
    # ===== Form Components =====
    "React Select": "Fully free",
    "Flatpickr": "Fully free",
    "Tom Select": "Fully free",
    "Choices.js": "Fully free",
    "Pickr (Color Picker)": "Fully free",
    "CSS Scan Checkboxes": "Fully free",
    "Toggle Switch Collection": "Fully free",
    "Dropdown examples (CSS)": "Fully free",
    "Range Slider": "Fully free",
    "Vue Select": "Fully free",
    # ===== Typography =====
    "Google Fonts": "Fully free",
    "Fontsource": "Fully free",
    "Fonts In Use": "Fully free",
    "Fontshare": "Fully free",
    "Font Pair": "Fully free",
    "Type Scale": "Fully free",
    "Fontjoy": "Fully free",
    "Font Flipper": "Fully free",
    "Free Faces": "Fully free",
    "Collletttivo": "Fully free",
    "Font Library": "Fully free",
    "Better Web Type": "Mostly free with few paid",
    "UniFonts": "Fully free",
    # ===== Accessibility =====
    "axe DevTools": "Mostly free with few paid",
    "Lighthouse": "Fully free",
    "WAVE": "Fully free",
    "WebAIM": "Fully free",
    "The A11Y Project": "Fully free",
    "Pa11y": "Fully free",
    "Accessible Colors": "Fully free",
    "Stark": "Paid with free",
    "Inclusive Components": "Fully free",
    "Accessibility Insights": "Fully free",
    "W3C Markup Validator": "Fully free",
    "Stark for Figma": "Paid with free",
    "WAI-ARIA Authoring Practices": "Fully free",
    "NoCoffee Vision Simulator": "Fully free",
    "A11y Coffee": "Fully free",
    # ===== Design Patterns =====
    "HTML5 UP": "Fully free",
    "Creative Tim": "Paid with free",
    "Cruip": "Fully paid or mostly paid",
    "Start Bootstrap": "Fully free",
    "Colorlib": "Mostly free with few paid",
    "Templated": "Fully free",
    "Free CSS": "Fully free",
    "BootstrapMade": "Mostly free with few paid",
    "ThemeWagon": "Mostly free with few paid",
    "UI Patterns": "Fully free",
    "Mosaic": "Fully free",
    "Tooplate": "Fully free",
    "TemplateMo": "Fully free",
    "JustFreeTemplates": "Fully free",
    "StyleShout": "Fully free",
    # ===== Niche Generators =====
    "CSS Doodle": "Fully free",
    "Omatsuri": "Fully free",
    "Hero Patterns": "Fully free",
    "Get Waves": "Fully free",
    "Blobmaker": "Fully free",
    "Shape Divider": "Fully free",
    "Pattern Pad": "Fully free",
    "Pattern CSS": "Fully free",
    "Scrollbar.app": "Fully free",
    "Pixel Art to CSS": "Fully free",
    # ===== Image, Media & Lightbox =====
    "PhotoSwipe": "Fully free",
    "Squoosh": "Fully free",
    "TinyPNG": "Paid with free",
    "lazysizes": "Fully free",
    "Fancybox": "Paid with free",
    "GLightbox": "Fully free",
    "Lightgallery": "Paid with free",
    "Lozad.js": "Fully free",
    "SVGOMG": "Fully free",
    "Unsplash Source": "Fully free",
    "Pexels": "Fully free",
    "Tinify API": "Paid with free",
    "BlurHash": "Fully free",
    "Plaiceholder": "Fully free",
    # ===== Interactive Web Components =====
    "Lit": "Fully free",
    "Shoelace": "Fully free",
    "Stencil": "Fully free",
    "Ionic Components": "Fully free",
    "Material Web": "Fully free",
    "FAST": "Fully free",
    "Vaadin Components": "Fully free",
    "Wired Elements": "Fully free",
    "Lion Web Components": "Fully free",
    "AgnosticUI": "Fully free",
    "Evergreen": "Fully free",
    "Blueprint UI": "Fully free",
    "Grommet": "Fully free",
    "Fluent UI": "Fully free",
    "React Aria": "Fully free",
    "Ariakit": "Fully free",
    "React Suite": "Fully free",
    "Theme UI": "Fully free",
    "Hybrids": "Fully free",
    "Solid UI": "Fully free",
    # ===== Animation =====
    "GSAP": "Mostly free with few paid",
    "Framer Motion": "Fully free",
    "Remotion": "Fully free",
    "Anime.js": "Fully free",
    "LottieFiles": "Paid with free",
    "Motion": "Fully free",
    "ScrollReveal": "Fully free",
    "AOS": "Fully free",
    "Rive": "Paid with free",
    "Mo.js": "Fully free",
    "React Spring": "Fully free",
    "AutoAnimate": "Fully free",
    "Barba.js": "Fully free",
    "Splitting.js": "Fully free",
    "Theatre.js": "Fully free",
    "Lenis": "Fully free",
    "Popmotion": "Fully free",
    "Motion One": "Fully free",
    "Swiper": "Fully free",
    # ===== Chart & Data Viz =====
    "D3.js": "Fully free",
    "Chart.js": "Fully free",
    "ECharts": "Fully free",
    "Recharts": "Fully free",
    "Highcharts": "Mostly free with few paid",
    "ApexCharts": "Fully free",
    "Plotly.js": "Fully free",
    "Vega-Lite": "Fully free",
    "Nivo": "Fully free",
    "Visx": "Fully free",
    "Frappe Charts": "Fully free",
    "uPlot": "Fully free",
    "Billboard.js": "Fully free",
    "C3.js": "Fully free",
    "LayerCake": "Fully free",
    "Google Charts": "Fully free",
    "Observable Plot": "Fully free",
    # ===== CSS Framework Alternatives =====
    "Bulma": "Fully free",
    "Pico CSS": "Fully free",
    "UIkit": "Fully free",
    "Tachyons": "Fully free",
    "Water.css": "Fully free",
    "Pure CSS": "Fully free",
    "Spectre CSS": "Fully free",
    "Milligram": "Fully free",
    "Picnic CSS": "Fully free",
    "MVP.css": "Fully free",
    "Simple.css": "Fully free",
    "new.css": "Fully free",
    "Chota": "Fully free",
    "Basscss": "Fully free",
    "Sakura": "Fully free",
    # ===== Curated Resource Aggregators =====
    "State of JS": "Fully free",
    "State of CSS": "Fully free",
    "Best of JS": "Fully free",
    "Awesome": "Fully free",
    "Built With": "Paid with free",
    "Awesome Design Tools": "Fully free",
    "Component Odyssey": "Fully free",
    "JavaScripting": "Fully free",
    "CDNJS": "Fully free",
    "Open UI": "Fully free",
    "W3Techs": "Paid with free",
}

def get_pricing(name):
    """Look up pricing for a site name, with fallback."""
    # Exact match first
    if name in PRICING:
        return PRICING[name]
    # Try stripping trailing parentheses content
    clean = re.sub(r'\s*\(.*?\)', '', name).strip()
    if clean in PRICING:
        return PRICING[clean]
    # Try matching keys that start with the name
    for key in PRICING:
        if name.startswith(key) or key.startswith(name):
            return PRICING[key]
    print(f"  [WARN] No pricing for '{name}'")
    return "Fully free"

# Process each table - add Pricing column header and values
lines = content.split('\n')
new_lines = []
in_table = False

for line in lines:
    # Detect table start: header row
    if line.strip().startswith('| # | Site | Description'):
        # Change "| # | Site | Description |" to "| # | Site | Description | Pricing |"
        new_lines.append('| # | Site | Description | Pricing |')
        continue

    # Detect table separator
    if line.strip().startswith('|---|') and '------' in line:
        new_lines.append('|---|------|-------------|---------|')
        in_table = True
        continue

    # Detect end of table (empty line after table row)
    if in_table and line.strip() == '':
        in_table = False
        new_lines.append(line)
        continue

    if in_table and line.strip().startswith('|'):
        # Table data row - extract site name and add pricing
        parts = [p.strip() for p in line.split('|')[1:-1]]
        if len(parts) >= 3:
            site_cell = parts[1]  # The site column
            # Extract name from markdown link [name](url) or plain text
            name_match = re.match(r'\[([^\]]+)\]', site_cell)
            if name_match:
                name = name_match.group(1)
                pricing = get_pricing(name)
            else:
                pricing = 'Fully free'
            # Add the pricing column
            new_line = line.rstrip('\n').rstrip() + ' ' + pricing + ' |'
            new_lines.append(new_line)
        else:
            new_lines.append(line)
    else:
        new_lines.append(line)

result = '\n'.join(new_lines)

# Verify all entries were processed
old_count = content.count('| ⭐ ') + content.count('\n| [')
new_count = result.count('| Fully') + result.count('| Mostly') + result.count('| Paid')
print(f"Entries with pricing labels: {new_count}")

with open('/home/brain/web-element-repositories/README.md', 'w') as f:
    f.write(result)
print("Done - README.md updated with pricing column")
