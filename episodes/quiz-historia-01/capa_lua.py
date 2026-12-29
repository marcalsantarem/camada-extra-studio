"""Fundo da capa: foto da Apollo 11 com o céu preto estendido, para o astronauta caber abaixo do texto."""
from pathlib import Path
from PIL import Image
b = Path(__file__).parent / "broll"
f = Image.open(b / "lua_original.jpg").convert("RGB")
f = f.resize((1080, round(1080 * f.height / f.width)), Image.LANCZOS)
t = Image.new("RGB", (1080, f.height + 590), (0, 0, 0)); t.paste(f, (0, 590)); t.save(b / "capa_lua.jpg", quality=93)
print(t.size)
