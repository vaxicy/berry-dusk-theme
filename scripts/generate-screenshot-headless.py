"""Headless-browser store screenshot for Berry Dusk Theme.

Renders a realistic Chrome New Tab Page mockup with Playwright (Chromium),
reading all colors from manifest.json so the screenshot matches the real
installed theme exactly. Output: store-assets/screenshots/en/screenshot-1-browser.png
(1280x800, RGB, no alpha).
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = os.path.join(ROOT, "store-assets")
OUT = os.path.join(STORE, "screenshots", "en", "screenshot-1-browser.png")


def rgb(k):
    c = json.loads(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8").read())
    return tuple(c["theme"]["colors"][k])


def hex_of(t):
    return "#%02X%02X%02X" % t


def main():
    deep_berry = rgb("frame")          # (96,29,73)
    coral = rgb("toolbar")             # (234,157,157)
    berry_rose = rgb("button_background")  # (189,85,121)
    cream = rgb("ntp_background")       # (255,244,217) after pastel tweak
    ntp_text = rgb("ntp_text")          # deep berry
    ntp_link = rgb("ntp_link")          # berry rose

    DB = hex_of(deep_berry)
    CO = hex_of(coral)
    BR = hex_of(berry_rose)
    CR = hex_of(cream)
    NT = hex_of(ntp_text)
    NL = hex_of(ntp_link)

    html = r"""<!doctype html><html><head><meta charset="utf-8"><style>
    * { margin:0; padding:0; box-sizing:border-box; font-family:'Segoe UI',Roboto,Arial,sans-serif; }
    body { width:1280px; height:800px; overflow:hidden; }
    .frame { height:62px; background:__DB__; display:flex; align-items:flex-end; }
    .tab { height:48px; margin:0 2px; border-radius:10px 10px 0 0; background:__BR__;
           display:flex; align-items:center; padding:0 14px; color:#FFF4D9; font-size:14px; min-width:150px; }
    .tab.active { background:__CR__; color:__NT__; }
    .tab .x { margin-left:auto; opacity:.7; padding-left:12px; }
    .toolbar { height:48px; background:__CO__; display:flex; align-items:center; padding:0 14px; }
    .tb-ico { width:18px; height:18px; border-radius:50%; background:__NT__; margin:0 9px; flex:none; }
    .tb-ico.home { width:20px; height:20px; background:transparent; border:2px solid __NT__; box-sizing:border-box; }
    .addr { height:34px; flex:1; max-width:780px; background:__CR__; border-radius:18px;
            display:flex; align-items:center; padding:0 16px; color:#6b4a52; font-size:15px;
            border:1px solid __NL__; }
    .ai { margin-left:auto; height:30px; background:__NT__; border-radius:15px; display:flex;
          align-items:center; padding:0 12px; color:__CR__; font-size:13px; margin-right:10px; }
    .tb-right { display:flex; align-items:center; gap:14px; color:__CR__; }
    .tb-right .r { width:18px; height:18px; border-radius:4px; background:__DB__; opacity:.85; }
    .bm { height:34px; background:__CR__; display:flex; align-items:center; padding:0 10px; gap:4px; }
    .bm .pill { height:24px; display:flex; align-items:center; gap:6px; padding:0 9px;
                color:__NT__; font-size:13px; border-radius:6px; }
    .bm .pill .fav { width:16px; height:16px; border-radius:50%; background:__DB__; flex:none; }
    .ntp { height:656px; background:__CR__; position:relative; }
    .ntp .tr { position:absolute; top:22px; right:30px; display:flex; gap:20px;
               align-items:center; color:#505050; font-size:14px; }
    .ntp .tr .r { width:20px; height:20px; border-radius:50%; background:__BR__; opacity:.6; }
    .logo { position:absolute; top:118px; left:50%; transform:translateX(-50%);
            font-size:108px; font-weight:700; letter-spacing:-4px; }
    .logo .b{color:#4285F4;} .logo .r{color:#EA4335;} .logo .y{color:#FBBC05;}
    .logo .g{color:#34A853;} .logo .e{color:#EA4335;}
    .search { position:absolute; top:296px; left:50%; transform:translateX(-50%);
              width:640px; height:56px; background:#fff; border-radius:28px;
              display:flex; align-items:center; padding:0 26px; color:#888; font-size:17px;
              border:1px solid #ddd; box-shadow:0 1px 6px rgba(0,0,0,.08); }
    .sc { position:absolute; top:448px; left:50%; transform:translateX(-50%);
          display:flex; gap:90px; }
    .sc .item { display:flex; flex-direction:column; align-items:center; gap:12px; }
    .sc .circ { width:64px; height:64px; border-radius:50%; background:#fff;
                display:flex; align-items:center; justify-content:center;
                box-shadow:0 1px 4px rgba(0,0,0,.12); font-size:26px; color:__BR__; }
    .sc .lab { color:#503a42; font-size:14px; }
    .customize { position:absolute; bottom:24px; right:24px; height:44px; background:#fff;
                 border-radius:22px; display:flex; align-items:center; padding:0 18px;
                 color:#555; font-size:14px; box-shadow:0 1px 4px rgba(0,0,0,.12); }
    </style></head><body>
    <div class="frame">
      <div class="tab active">Morning Brew<span class="x">×</span></div>
      <div class="tab">Dusk Palette<span class="x">×</span></div>
      <div class="tab">Lo-fi Radio<span class="x">×</span></div>
      <div class="tab">Reading List<span class="x">×</span></div>
    </div>
    <div class="toolbar">
      <div class="tb-ico home"></div>
      <div class="tb-ico"></div><div class="tb-ico"></div><div class="tb-ico"></div>
      <div class="addr">Search Google or type a URL</div>
      <div class="ai">&#10022; AI Mode</div>
      <div class="tb-right">
        <div class="r"></div><div class="r"></div><div class="r"></div><div class="r"></div>
      </div>
    </div>
    <div class="bm">
      <div class="pill"><span class="fav"></span>Google</div>
      <div class="pill"><span class="fav"></span>Gmail</div>
      <div class="pill"><span class="fav"></span>Drive</div>
      <div class="pill"><span class="fav"></span>Notion</div>
      <div class="pill"><span class="fav"></span>Figma</div>
      <div class="pill"><span class="fav"></span>GitHub</div>
      <div class="pill"><span class="fav"></span>Li Lin Huang</div>
    </div>
    <div class="ntp">
      <div class="tr"><span>Gmail</span><span>Images</span><span class="r"></span><span class="r"></span></div>
      <div class="logo"><span class="b">G</span><span class="r">o</span><span class="y">o</span><span class="b">g</span><span class="g">l</span><span class="e">e</span></div>
      <div class="search">Search Google</div>
      <div class="sc">
        <div class="item"><div class="circ">&#9654;</div><div class="lab">YouTube</div></div>
      </div>
      <div class="customize">&#9998; Customize Chrome</div>
    </div>
    </body></html>"""

    html = (html
            .replace("__DB__", DB).replace("__BR__", BR).replace("__CO__", CO)
            .replace("__CR__", CR).replace("__NT__", NT).replace("__NL__", NL))

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 800})
        page.set_content(html, wait_until="networkidle")
        page.screenshot(path=OUT, clip={"x": 0, "y": 0, "width": 1280, "height": 800})
        browser.close()
    # ensure RGB, no alpha
    from PIL import Image
    im = Image.open(OUT).convert("RGB")
    im.save(OUT, "PNG")
    print("wrote", OUT, im.size, im.mode)


if __name__ == "__main__":
    main()
