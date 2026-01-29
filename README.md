# Orion

**Orion** is the main brand for professional desktop software. It includes two products:

| Product | Description |
|--------|-------------|
| **[Axora](Axora/)** | Utility Bill Organizer – automatically organize utility bills with Excel mapping and smart folder structures (Bell, Rogers, Telus, etc.). |
| **[Invera](Invera/)** | Invoice Generator – generate monthly PDF invoices for property management with HST and professional layout. |

## Website

The unified Orion website (brand + both products) lives in **`website/`**:

- **`website/index.html`** – Orion home: hero and product cards for Axora and Invera
- **`website/axora/`** – Axora product page (features, download, about)
- **`website/invera/`** – Invera product page (features, get started, about)

### Deploying the website

1. Point your host (e.g. Vercel) at this repo.
2. Set **Root Directory** to **`website`** so the site is served from `website/`.
3. Deploy. The root URL serves the Orion home; `/axora/` and `/invera/` serve the product pages.

## Repository structure

```
Orion/
├── README.md           # This file
├── website/            # Orion brand website (home + Axora + Invera pages)
│   ├── index.html
│   ├── axora/
│   │   ├── index.html
│   │   └── assets/
│   ├── invera/
│   │   ├── index.html
│   │   └── assets/
│   └── vercel.json
├── Axora/              # Axora app (Python, PyQt6) + legacy single-product site
│   ├── axora.py
│   ├── index.html      # Legacy Axora-only site (superseded by website/axora/)
│   └── ...
└── Invera/             # Invera app (Python, PyQt6, WeasyPrint)
    ├── main.py
    ├── invera/
    └── ...
```

## Author

**Aditya Kuchhal**

---

© 2025 Aditya Kuchhal. All rights reserved.
