from pathlib import Path

GROUPS = {
    "textures": {".png", ".jpg", ".jpeg", ".tga", ".webp", ".ktx", ".ktx2", ".dds", ".astc"},
    "models": {".obj", ".fbx", ".gltf", ".glb", ".dae"},
    "audio": {".wav", ".ogg", ".mp3", ".flac", ".wem", ".bank"},
    "video": {".mp4", ".webm", ".bik", ".usm"},
    "archives": {".zip", ".7z", ".rar", ".pak", ".obb", ".bundle", ".assets"},
    "executables": {".exe", ".dll", ".so", ".dex", ".jar", ".apk"},
    "configs": {".json", ".xml", ".ini", ".cfg", ".yaml", ".yml", ".toml"},
}

def classify(path):
    suffix = Path(path).suffix.lower()
    return next((category for category, extensions in GROUPS.items() if suffix in extensions), "other")
