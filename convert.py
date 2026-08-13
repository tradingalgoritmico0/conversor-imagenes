"""Batch-convert and resize images using Pillow."""
import argparse
from pathlib import Path

from PIL import Image


def process_image(path: Path, out_dir: Path, fmt: str, max_width: int | None) -> Path:
    """Convert one image to the target format and optionally cap its width."""
    with Image.open(path) as img:
        if img.mode in ("RGBA", "P") and fmt.upper() == "JPEG":
            img = img.convert("RGB")
        if max_width and img.width > max_width:
            ratio = max_width / img.width
            img = img.resize((max_width, int(img.height * ratio)))
        out_path = out_dir / f"{path.stem}.{fmt.lower()}"
        img.save(out_path, fmt.upper())
        return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Convierte y redimensiona imagenes.")
    parser.add_argument("folder", help="Carpeta con imagenes")
    parser.add_argument("--format", default="webp", help="Formato destino (jpg/png/webp)")
    parser.add_argument("--max-width", type=int, default=None, help="Ancho maximo en px")
    args = parser.parse_args()

    folder = Path(args.folder).expanduser().resolve()
    out_dir = folder / "output"
    out_dir.mkdir(exist_ok=True)

    exts = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif"}
    count = 0
    for path in folder.iterdir():
        if path.is_file() and path.suffix.lower() in exts:
            result = process_image(path, out_dir, args.format, args.max_width)
            print(f"{path.name} -> {result.name}")
            count += 1
    print(f"\n{count} imagenes procesadas en {out_dir}")


if __name__ == "__main__":
    main()
