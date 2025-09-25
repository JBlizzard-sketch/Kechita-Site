# Assets Credits & Download Instructions

This repository intentionally ships placeholder SVGs and a script to download real, fitting images and icons.
Run the script below on your machine (Termux, Linux, WSL, macOS) to fetch high-quality photos and icons into the repo:

```bash
cd /path/to/kechita_site
./scripts/fetch_images.sh
```

Sources used by the script:
- Photos: Unsplash Source (https://source.unsplash.com/) — royalty-free photos; we recommend crediting photographers in final site.
- Icons: Feather Icons raw SVGs from GitHub (https://github.com/feathericons/feather).

If you prefer to use your own photos, place them in `assets/images/` with the names:
- hero.jpg
- team.jpg
- product-cover.jpg
- testimonial-amina.jpg
- testimonial-john.jpg

Icons expected (SVG):
- loan.svg, mpesa.svg, repay.svg, growth.svg, support.svg, vendor.svg, boda.svg, artisan.svg, farmer.svg, shop.svg

After running the script, preview locally with:
```bash
python3 -m http.server 8000
# then open http://localhost:8000 in your browser
```
