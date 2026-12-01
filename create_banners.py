import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def create_banner(
    filename,
    badge_text,
    headline_lines,  # list of (text, color_key) where color_key is 'white' or 'gold'
    sub_title,
    bullet_points,
    session_info,
    address_info,
    cta_text,
    highlight_word=""
):
    W, H = 1080, 1080
    img = Image.new("RGBA", (W, H), (13, 59, 46, 255))
    draw = ImageDraw.Draw(img)

    # 1. Background Gradient (Dark Medical Green)
    # Top: #0A2F24 -> Bottom: #061A14
    for y in range(H):
        ratio = y / H
        r = int(10 * (1 - ratio) + 6 * ratio)
        g = int(47 * (1 - ratio) + 26 * ratio)
        b = int(36 * (1 - ratio) + 20 * ratio)
        draw.line([(0, y), (W, y)], fill=(r, g, b, 255))

    # Add soft glowing radial overlay in center
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    cx, cy = W // 2, 420
    for rad in range(380, 50, -30):
        alpha = int((1 - rad / 380) * 45)
        glow_draw.ellipse(
            [cx - rad, cy - rad * 0.8, cx + rad, cy + rad * 0.8],
            fill=(26, 92, 70, alpha)
        )
    img = Image.alpha_composite(img, glow)
    draw = ImageDraw.Draw(img)

    # 2. Elegant Border Frame
    # Outer thin border
    draw.rounded_rectangle([40, 40, W - 40, H - 40], radius=16, outline=(212, 175, 55, 90), width=2)
    # Subtle inner border
    draw.rounded_rectangle([48, 48, W - 48, H - 48], radius=12, outline=(212, 175, 55, 40), width=1)
    
    # Corner decorative accents
    for x_c, y_c, dx, dy in [(56, 56, 1, 1), (W - 56, 56, -1, 1), (56, H - 56, 1, -1), (W - 56, H - 56, -1, -1)]:
        draw.line([(x_c, y_c), (x_c + dx * 24, y_c)], fill=(212, 175, 55, 180), width=2)
        draw.line([(x_c, y_c), (x_c, y_c + dy * 24)], fill=(212, 175, 55, 180), width=2)

    # Fonts
    font_bold = "C:/Windows/Fonts/segoeuib.ttf"
    font_regular = "C:/Windows/Fonts/segoeui.ttf"
    font_semibold = "C:/Windows/Fonts/segoeuisb.ttf" if os.path.exists("C:/Windows/Fonts/segoeuisb.ttf") else font_bold

    badge_font = ImageFont.truetype(font_bold, 24)
    head_font = ImageFont.truetype(font_bold, 58)
    sub_font = ImageFont.truetype(font_bold, 28)
    bullet_font = ImageFont.truetype(font_regular, 26)
    info_font = ImageFont.truetype(font_semibold, 25)
    cta_font = ImageFont.truetype(font_bold, 33)

    GOLD = (212, 175, 55, 255)
    GOLD_LIGHT = (244, 215, 120, 255)
    WHITE = (255, 255, 255, 255)
    CREAM = (245, 247, 246, 255)
    DARK_GREEN = (10, 43, 33, 255)

    # 3. Top Badge
    badge_w, badge_h = 430, 48
    bx = (W - badge_w) // 2
    by = 75
    # Gold badge pill
    draw.rounded_rectangle([bx, by, bx + badge_w, by + badge_h], radius=24, fill=GOLD, outline=GOLD_LIGHT, width=2)
    # Badge text
    bbox = badge_font.getbbox(badge_text)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text((bx + (badge_w - tw) // 2, by + (badge_h - th) // 2 - 3), badge_text, font=badge_font, fill=DARK_GREEN)

    # 4. Main Headline
    start_y = 155
    line_spacing = 76
    for i, (line_text, color_type) in enumerate(headline_lines):
        col = GOLD_LIGHT if color_type == 'gold' else WHITE
        bbox = head_font.getbbox(line_text)
        lw = bbox[2] - bbox[0]
        lx = (W - lw) // 2
        ly = start_y + i * line_spacing
        
        # Subtle drop shadow
        draw.text((lx + 2, ly + 2), line_text, font=head_font, fill=(0, 0, 0, 160))
        draw.text((lx, ly), line_text, font=head_font, fill=col)

    # Decorative separator line with center diamond
    sep_y = start_y + len(headline_lines) * line_spacing + 15
    draw.line([(W // 2 - 180, sep_y), (W // 2 - 25, sep_y)], fill=(212, 175, 55, 140), width=2)
    draw.line([(W // 2 + 25, sep_y), (W // 2 + 180, sep_y)], fill=(212, 175, 55, 140), width=2)
    # Diamond in middle
    d_size = 7
    draw.polygon([
        (W // 2, sep_y - d_size),
        (W // 2 + d_size, sep_y),
        (W // 2, sep_y + d_size),
        (W // 2 - d_size, sep_y)
    ], fill=GOLD)

    # 5. Middle Feature Card
    card_x1, card_x2 = 80, W - 80
    card_y1 = sep_y + 35
    card_y2 = card_y1 + 270

    card_overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    card_draw = ImageDraw.Draw(card_overlay)
    card_draw.rounded_rectangle(
        [card_x1, card_y1, card_x2, card_y2],
        radius=20,
        fill=(5, 25, 18, 210),
        outline=(212, 175, 55, 160),
        width=2
    )
    img = Image.alpha_composite(img, card_overlay)
    draw = ImageDraw.Draw(img)

    # Inside Card: Sub-title
    sub_bbox = sub_font.getbbox(sub_title)
    sub_w = sub_bbox[2] - sub_bbox[0]
    draw.text(((W - sub_w) // 2, card_y1 + 25), sub_title, font=sub_font, fill=GOLD_LIGHT)

    # Mini divider inside card
    draw.line([(card_x1 + 60, card_y1 + 72), (card_x2 - 60, card_y1 + 72)], fill=(255, 255, 255, 40), width=1)

    # Bullet Points
    bullet_start_y = card_y1 + 95
    bullet_step = 54
    for j, bp in enumerate(bullet_points):
        by_pos = bullet_start_y + j * bullet_step
        # Green check circle with checkmark
        cx_pos = card_x1 + 55
        draw.ellipse([cx_pos - 14, by_pos - 1, cx_pos + 14, by_pos + 27], fill=(212, 175, 55, 240))
        draw.text((cx_pos - 7, by_pos + 1), "✓", font=ImageFont.truetype(font_bold, 20), fill=DARK_GREEN)
        # Bullet text
        draw.text((cx_pos + 28, by_pos + 1), bp, font=bullet_font, fill=CREAM)

    # 6. Session & Address Info Bar
    info_y = card_y2 + 30
    info_h = 58
    info_overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    info_draw = ImageDraw.Draw(info_overlay)
    info_draw.rounded_rectangle(
        [card_x1 + 20, info_y, card_x2 - 20, info_y + info_h],
        radius=14,
        fill=(14, 55, 42, 180),
        outline=(212, 175, 55, 90),
        width=1
    )
    img = Image.alpha_composite(img, info_overlay)
    draw = ImageDraw.Draw(img)

    full_info_text = f"{session_info}   •   {address_info}"
    info_bbox = info_font.getbbox(full_info_text)
    iw = info_bbox[2] - info_bbox[0]
    draw.text(((W - iw) // 2, info_y + 15), full_info_text, font=info_font, fill=CREAM)

    # 7. Call To Action Button (Bottom Prominent Box)
    cta_x1, cta_x2 = 80, W - 80
    cta_y1 = info_y + info_h + 30
    cta_y2 = cta_y1 + 86

    # Button Drop Shadow
    cta_shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(cta_shadow)
    s_draw.rounded_rectangle([cta_x1 + 4, cta_y1 + 6, cta_x2 + 4, cta_y2 + 6], radius=20, fill=(0, 0, 0, 180))
    img = Image.alpha_composite(img, cta_shadow)
    draw = ImageDraw.Draw(img)

    # Button Body (Rich Gold Gradient)
    draw.rounded_rectangle([cta_x1, cta_y1, cta_x2, cta_y2], radius=20, fill=GOLD, outline=GOLD_LIGHT, width=2)
    
    # CTA Text inside button
    cta_bbox = cta_font.getbbox(cta_text)
    cw = cta_bbox[2] - cta_bbox[0]
    ch = cta_bbox[3] - cta_bbox[1]
    draw.text(((W - cw) // 2, cta_y1 + (86 - ch) // 2 - 3), cta_text, font=cta_font, fill=DARK_GREEN)

    # Save image
    rgb_img = img.convert("RGB")
    rgb_img.save(filename, "PNG", quality=95)
    print(f"Saved: {filename}")

# Generate Banner 1
create_banner(
    filename="banner-1.png",
    badge_text="TOTOK SARAF MAKASSAR",
    headline_lines=[
        ("SERING KEBAS, KESEMUTAN", "white"),
        ("& PINGGANG KAKU?", "gold")
    ],
    sub_title="Ikhtiar Pemulihan Saraf Kejepit Tanpa Operasi",
    bullet_points=[
        "Mengurai kompresi & ketegangan bantalan saraf",
        "Membantu melancarkan sirkulasi peredaran darah",
        "Penanganan tepat, aman & tanpa konsumsi obat kimia"
    ],
    session_info="Durasi 60 Menit",
    address_info="Jl. Batua Raya 10B No. 9, Makassar",
    cta_text="KONSULTASI KELUHAN VIA WHATSAPP ➔"
)

# Generate Banner 2
create_banner(
    filename="banner-2.png",
    badge_text="TOTOK SARAF MAKASSAR",
    headline_lines=[
        ("RINDU SHOLAT & SUJUD", "white"),
        ("TANPA NGILU DI PINGGANG?", "gold")
    ],
    sub_title="Kembalikan Kelenturan Tubuh & Kenyamanan Ibadah",
    bullet_points=[
        "Menstimulasi titik saraf vital di punggung & kaki",
        "Redakan rasa ngilu menusuk saat duduk & bangkit",
        "Tubuh kembali terasa enteng, rileks & bertenaga"
    ],
    session_info="Penanganan Terarah",
    address_info="Jl. Batua Raya 10B No. 9, Makassar",
    cta_text="CEK JADWAL TERAPI VIA WHATSAPP ➔"
)
