#!/usr/bin/env bash
set -euo pipefail
mkdir -p assets/images
echo "Downloading photos from Unsplash Source (they are free to use, consider crediting the photographer)..."
# Hero image: market vendor / market stall
curl -L -o assets/images/hero.jpg "https://source.unsplash.com/1600x900/?market,stall,market-vendor"
# Team image
curl -L -o assets/images/team.jpg "https://source.unsplash.com/800x800/?market-vendor,portrait"
# Product cover
curl -L -o assets/images/product-cover.jpg "https://source.unsplash.com/1200x800/?small-business,shop,market"
# Testimonials / portrait placeholders
curl -L -o assets/images/testimonial-amina.jpg "https://source.unsplash.com/400x400/?market-vendor,woman"
curl -L -o assets/images/testimonial-john.jpg "https://source.unsplash.com/400x400/?boda,boda-rider,portrait"

echo "Downloading SVG icons from Feather icons (raw GitHub)"
# Feather icons - raw URLs on GitHub
curl -L -o assets/images/loan.svg "https://raw.githubusercontent.com/feathericons/feather/master/icons/dollar-sign.svg" || true
curl -L -o assets/images/mpesa.svg "https://raw.githubusercontent.com/feathericons/feather/master/icons/smartphone.svg" || true
curl -L -o assets/images/repay.svg "https://raw.githubusercontent.com/feathericons/feather/master/icons/repeat.svg" || true
curl -L -o assets/images/growth.svg "https://raw.githubusercontent.com/feathericons/feather/master/icons/trending-up.svg" || true
curl -L -o assets/images/support.svg "https://raw.githubusercontent.com/feathericons/feather/master/icons/users.svg" || true
curl -L -o assets/images/vendor.svg "https://raw.githubusercontent.com/feathericons/feather/master/icons/shopping-bag.svg" || true
curl -L -o assets/images/boda.svg "https://raw.githubusercontent.com/feathericons/feather/master/icons/truck.svg" || true
curl -L -o assets/images/artisan.svg "https://raw.githubusercontent.com/feathericons/feather/master/icons/scissors.svg" || true
curl -L -o assets/images/farmer.svg "https://raw.githubusercontent.com/feathericons/feather/master/icons/leaf.svg" || true
curl -L -o assets/images/shop.svg "https://raw.githubusercontent.com/feathericons/feather/master/icons/store.svg" || true

echo "Downloads complete. If any icons failed, open scripts/fetch_images.sh and try alternative icon URLs or run again."
