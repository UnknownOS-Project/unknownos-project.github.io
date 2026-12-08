import base64, pathlib
src = pathlib.Path(__file__).parent
html = (src / "template.html").read_text()
FILES = {"VIDEO": "boot.mp4", "SHOT_BOOT": "shot_boot.jpg",
         "SHOT_HOME": "shot_home.jpg", "SHOT_LOCK": "shot_lock.jpg", "SHOT_ABOUT": "shot_about.jpg", "SHOT_DNS": "shot_dns.jpg",
         "SHOT_TOR": "shot_tor.jpg", "SHOT_UPDATER": "shot_updater.jpg", "FAVICON": "favicon.png", "POSTER": "boot_poster.jpg",
         "CONTRIB": "contributors.webp"}
APPS = ["unknownos", "phone", "messages", "contacts", "browser", "files", "gallery", "settings", "cam"]
FILES.update({"ICON_" + a.upper(): f"icon_{a}.jpg" for a in APPS})
for key, name in FILES.items():
    html = html.replace("{{%s}}" % key, base64.b64encode((src / name).read_bytes()).decode())
(src.parent / "index.html").write_text(html)
