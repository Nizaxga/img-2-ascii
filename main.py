from PIL import Image, ImageFont, ImageDraw
from os import listdir, makedirs
from os.path import isfile, join

ASCII_CHARS = " .:-=+*#%@"
# ASCII_CHARS = "  ..::;;=="
# ASCII_CHARS = "   -----=====      "
# ASCII_CHARS = "-------==="
WIDTH = 500
FONT_PATH = "assets/fonts/ttf/JetBrainsMonoNL-Regular.ttf"


def resize_image(image, new_width=WIDTH):
    width, height = image.size
    ratio = height / width / 1.65
    new_height = int(new_width * ratio)
    resized_image = image.resize((new_width, new_height))
    return resized_image


def grayify(image):
    return image.convert("L")


def to_ascii(image):
    pixels = image.getdata()
    ascii_str = ""
    for pixel_value in pixels:
        ascii_str += ASCII_CHARS[pixel_value * len(ASCII_CHARS) // 256]
    return ascii_str


def to_png(img_str, out_path, width=WIDTH, font_path=FONT_PATH, font_size=12):
    lines = img_str.split("\n")
    font = ImageFont.truetype(font_path, font_size)

    _, _, char_w, char_h = font.getbbox("A")

    img_width = int(char_w * WIDTH)
    img_height = int(char_h * len(lines))
    # print(img_width, img_height)

    img = Image.new("L", (img_width, img_height), color=0)
    draw = ImageDraw.Draw(img)

    for i, line in enumerate(lines):
        draw.text((0, i * char_h), line, fill=255, font=font)

    img.save(out_path + ".png")


def main():
    asset_path = "assets/"
    imgs = [
        f
        for f in listdir(asset_path)
        if isfile(join(asset_path, f)) and f.lower().endswith((".png", ".jpg"))
    ]
    makedirs("targets", exist_ok=True)
    target_path = "targets/"

    for img in imgs:
        curr = Image.open(asset_path + img)

        curr = resize_image(curr)
        curr = grayify(curr)
        curr = to_ascii(curr)
        new_img = ""
        for i in range(0, len(curr), WIDTH):
            new_img += curr[i : i + WIDTH] + "\n"
        # print(new_img)
        out_path = join(target_path, img.split(".")[0])
        # print(out_path)
        to_png(new_img, out_path)
        print(f"[LOG] Done with {img}")

    return 0


if __name__ == "__main__":
    main()
