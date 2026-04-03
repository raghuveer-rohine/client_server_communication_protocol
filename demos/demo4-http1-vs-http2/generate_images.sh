#!/bin/bash
# Generate 20 dummy JPEG images for the waterfall demo
# Each image is a 150x150 colored square (uses ImageMagick if available, else dd)
mkdir -p html/images

echo "Generating 20 test images..."

for i in $(seq 1 20); do
    # Create a 50KB random binary file as a fake "image"
    # Browsers will show broken image icons but the NETWORK waterfall still works perfectly
    dd if=/dev/urandom of=html/images/img${i}.jpg bs=1024 count=50 2>/dev/null
done

echo "Generated 20 images (50KB each) in html/images/"
echo "Total: $(ls html/images/ | wc -l) files, ~1MB"
