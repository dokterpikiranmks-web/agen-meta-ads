import os
from PIL import Image, ImageDraw, ImageFont

def process_banner(
    bg_path,
    output_path,
    badge_text,
    headline_lines,
    subtext,
    address_text,
    cta_text
):
    W, H = 1080, 1080
    
    # 1. Load and resize background image to 1080x1080
    bg = Image.open(bg_path).convert("RGBA")
    bg = bg.resize((W, H), Image.Resampling.LANCZOS)
    
    # 2. Create gradient overlay
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    o_draw = ImageDraw.Draw(overlay)
    
    # Top gradient (Y: 0 to 440)
    for y in range(440):
        ratio = y / 440.0
        # Curve the falloff
        alpha = int(245 * (1.0 - ratio**1.3))
        o_draw.line([(0, y), (W, y)], fill=(8, 32, 24, alpha))
        
    # Bottom gradient (Y: 640 to 1080)
    for y in range(640, H):
        ratio = (y - 640) / (H - 640)
        alpha = int(250 * (ratio**1.1))
        o_draw.line([(0, y), (W, y)], fill=(6, 24, 18, alpha))
        
    # Extra side vignette for framed elegance
    for x in range(70):
        ratio = x / 70.0
        alpha = int(120 * (1.0 - ratio))
        o_draw.line([(x, 0), (x, H)], fill=(5, 20, 15, alpha))
        o_draw.line([(W - 1 - x, 0), (W - 1 - x, H)], fill=(5, 20, 15, alpha))
        
    # Merge overlay with background
    img = Image.alpha_composite(bg, overlay)
    draw = ImageDraw.Draw(img)
    
    # 3. Elegant Gold Border Frame
    GOLD = (212, 175, 55, 255)
    GOLD_LIGHT = (244, 215, 120, 255)
    GOLD_GLOW = (212, 175, 55, 120)
    WHITE = (255, 255, 255, 255)
    CREAM = (245, 247, 246, 255)
    CREAM_GOLD = (243, 229, 171, 255)
    DARK_GREEN = (9, 38, 28, 255)
    
    draw.rounded_rectangle([32, 32, W - 32, H - 32], radius=16, outline=GOLD_GLOW, width=2)
    draw.rounded_rectangle([40, 40, W - 40, H - 40], radius=12, outline=(212, 175, 55, 45), width=1)
    
    # Corner brackets
    for x_c, y_c, dx, dy in [(48, 48, 1, 1), (W - 48, 48, -1, 1), (48, H - 48, 1, -1), (W - 48, H - 48, -1, -1)]:
        draw.line([(x_c, y_c), (x_c + dx * 28, y_c)], fill=GOLD, width=2)
        draw.line([(x_c, y_c), (x_c, y_c + dy * 28)], fill=GOLD, width=2)

    # Fonts
    font_bold = "C:/Windows/Fonts/segoeuib.ttf"
    font_regular = "C:/Windows/Fonts/segoeui.ttf"
    font_semibold = "C:/Windows/Fonts/segoeuisb.ttf" if os.path.exists("C:/Windows/Fonts/segoeuisb.ttf") else font_bold
    
    badge_font = ImageFont.truetype(font_bold, 22)
    head_font = ImageFont.truetype(font_bold, 54)
    sub_font = ImageFont.truetype(font_bold, 28)
    addr_font = ImageFont.truetype(font_semibold, 23)
    cta_font = ImageFont.truetype(font_bold, 33)
    
    # 4. Top Badge
    badge_w, badge_h = 390, 44
    bx = (W - badge_w) // 2
    by = 65
    draw.rounded_rectangle([bx, by, bx + badge_w, by + badge_h], radius=22, fill=GOLD, outline=GOLD_LIGHT, width=2)
    
    bbox = badge_font.getbbox(badge_text)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((bx + (badge_w - tw) // 2, by + (badge_h - th) // 2 - 3), badge_text, font=badge_font, fill=DARK_GREEN)
    
    # 5. Main Headline
    start_y = 135
    line_spacing = 72
    for i, (line_text, color_type) in enumerate(headline_lines):
        col = GOLD_LIGHT if color_type == 'gold' else WHITE
        bbox = head_font.getbbox(line_text)
        lw = bbox[2] - bbox[0]
        lx = (W - lw) // 2
        ly = start_y + i * line_spacing
        
        # Subtle drop shadow
        draw.text((lx + 3, ly + 3), line_text, font=head_font, fill=(0, 0, 0, 220))
        draw.text((lx, ly), line_text, font=head_font, fill=col)
        
    # Gold separator line under headline
    sep_y = start_y + len(headline_lines) * line_spacing + 12
    draw.line([(W // 2 - 160, sep_y), (W // 2 - 20, sep_y)], fill=(212, 175, 55, 180), width=2)
    draw.line([(W // 2 + 20, sep_y), (W // 2 + 160, sep_y)], fill=(212, 175, 55, 180), width=2)
    draw.polygon([
        (W // 2, sep_y - 6),
        (W // 2 + 6, sep_y),
        (W // 2, sep_y + 6),
        (W // 2 - 6, sep_y)
    ], fill=GOLD)
    
    # 6. Bottom Information Box
    # Subteks pill background
    sub_y = 755
    sub_bbox = sub_font.getbbox(subtext)
    sw = sub_bbox[2] - sub_bbox[0]
    
    # Text shadow + text
    draw.text(((W - sw) // 2 + 2, sub_y + 2), subtext, font=sub_font, fill=(0, 0, 0, 240))
    draw.text(((W - sw) // 2, sub_y), subtext, font=sub_font, fill=CREAM_GOLD)
    
    # Address & WhatsApp info
    addr_y = 815
    addr_bbox = addr_font.getbbox(address_text)
    aw = addr_bbox[2] - addr_bbox[0]
    
    # Address bar container
    bar_pad = 20
    draw.rounded_rectangle(
        [(W - aw) // 2 - bar_pad, addr_y - 6, (W + aw) // 2 + bar_pad, addr_y + 36],
        radius=10,
        fill=(10, 40, 30, 160),
        outline=(212, 175, 55, 80),
        width=1
    )
    draw.text(((W - aw) // 2, addr_y), address_text, font=addr_font, fill=WHITE)
    
    # 7. Call To Action Button (Bottom)
    cta_x1, cta_x2 = 90, W - 90
    cta_y1 = 880
    cta_y2 = cta_y1 + 86
    
    # Shadow
    cta_shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    s_draw = ImageDraw.Draw(cta_shadow)
    s_draw.rounded_rectangle([cta_x1 + 4, cta_y1 + 6, cta_x2 + 4, cta_y2 + 6], radius=22, fill=(0, 0, 0, 210))
    img = Image.alpha_composite(img, cta_shadow)
    draw = ImageDraw.Draw(img)
    
    # Button Body
    draw.rounded_rectangle([cta_x1, cta_y1, cta_x2, cta_y2], radius=22, fill=GOLD, outline=GOLD_LIGHT, width=2)
    
    # Button Text
    cta_bbox = cta_font.getbbox(cta_text)
    cw, ch = cta_bbox[2] - cta_bbox[0], cta_bbox[3] - cta_bbox[1]
    draw.text(((W - cw) // 2, cta_y1 + (86 - ch) // 2 - 3), cta_text, font=cta_font, fill=DARK_GREEN)
    
    # Save image
    rgb_img = img.convert("RGB")
    rgb_img.save(output_path, "PNG", quality=95)
    print(f"Created: {output_path}")

# Run for Banner 1
process_banner(
    bg_path=r"d:\aplikasi AI\vibe coder\agent-iklan-meta\bg-1.png",
    output_path=r"d:\aplikasi AI\vibe coder\agent-iklan-meta\banner-1.png",
    badge_text="TOTOK SARAF MAKASSAR",
    headline_lines=[
        ("SERING KEBAS, KESEMUTAN", "white"),
        ("& PINGGANG KAKU?", "gold")
    ],
    subtext="Ikhtiar Pemulihan Saraf Kejepit Tanpa Operasi • Sesi 60 Menit",
    address_text="Jl. Batua Raya 10B No. 9, Makassar | WA: 0811-4433-27",
    cta_text="KONSULTASI VIA WHATSAPP ➔"
)

# Run for Banner 2
process_banner(
    bg_path=r"d:\aplikasi AI\vibe coder\agent-iklan-meta\bg-2.png",
    output_path=r"d:\aplikasi AI\vibe coder\agent-iklan-meta\banner-2.png",
    badge_text="TOTOK SARAF MAKASSAR",
    headline_lines=[
        ("RINDU SHOLAT & SUJUD", "white"),
        ("TANPA NGILU DI PINGGANG?", "gold")
    ],
    subtext="Urai Titik Saraf Terjepit, Tubuh Kembali Enteng & Nyaman",
    address_text="Jl. Batua Raya 10B No. 9, Makassar | WA: 0811-4433-27",
    cta_text="CEK JADWAL TERAPI VIA WA ➔"
)
