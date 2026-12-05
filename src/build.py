import base64, pathlib
src = pathlib.Path(__file__).parent
html = (src / "template.html").read_text()
for key, name in (("VIDEO", "boot.mp4"), ("SHOT_BOOT", "shot_boot.jpg"), ("SHOT_WELCOME", "shot_welcome.jpg"), ("SHOT_HOME", "shot_home.jpg"), ("SHOT_ABOUT", "shot_about.jpg"), ("SHOT_DNS", "shot_dns.jpg"), ("SHOT_TOR", "shot_tor.jpg"), ("SHOT_UPDATER", "shot_updater.jpg"), ("SHOT_BROWSER", "shot_browser.jpg"), ("FAVICON", "favicon.svg"), ("CONTRIB", "contributors.webp")):
    html = html.replace("{{%s}}" % key, base64.b64encode((src / name).read_bytes()).decode())
(src.parent / "index.html").write_text(html)
