#!/bin/zsh
# Renders tools/icon.svg to icon.png (256 px) with headless Chrome on macOS.
cd "${0:A:h}/.."
d=$(mktemp -d)
# Headless Chrome clips the viewport bottom, so render taller; sips then crops centered.
print "<html><body style='margin:0;padding-top:150px;background:transparent'><img src='file://$PWD/tools/icon.svg' style='display:block;width:1024px;height:1024px'></body></html>" > $d/w.html
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=1 --default-background-color=00000000 \
  --window-size=1024,1324 --screenshot=$d/raw.png file://$d/w.html >/dev/null 2>&1
sips -c 1024 1024 $d/raw.png --out $d/1024.png >/dev/null
sips -z 256 256 $d/1024.png --out icon.png >/dev/null
rm -rf $d
