import os
from PIL import Image, ImageDraw, ImageFont

def render_banner_3(
    bg_source_path,
    output_workspace_bg="bg-3.png",
    output_workspace_banner="banner-3-split.png",
    output_workspace_banner_alias="banner-3.png",
    output_artifact_dir=r"C:\Users\Asus\.gemini\antigravity\brain\3febcd2f-8a29-4c54-a079-0585ab08cbe6",
    crop_y_start=150
):
    W, H = 1080, 1080
    DARK_GREEN = (13, 59, 46)      # #0D3B2E
    GOLD_BORDER = (212, 175, 55)   # #D4AF37
    GOLD_HEADLINE = (255, 215, 0)  # #FFD700
    WHITE = (255, 255, 255)
    CREAM = (245, 240, 225)        # #F5F0E1
    BLACK = (10, 10, 10)
    
    # Base canvas
    img = Image.new("RGB", (W, H), DARK_GREEN)
    
    # Load background
    bg = Image.open(bg_source_path).convert("RGB")
    bg_resized = bg.resize((W, W), Image.Resampling.LANCZOS)
    
    # Save clean bg-3.png to workspace and artifact
    ws_dir = r"d:\aplikasi AI\vibe coder\agent-iklan-meta"
    ws_bg_path = os.path.join(ws_dir, output_workspace_bg)
    art_bg_path = os.path.join(output_artifact_dir, output_workspace_bg)
    bg_resized.save(ws_bg_path, "PNG", quality=95)
    bg_resized.save(art_bg_path, "PNG", quality=95)
    print(f"Clean BG saved to: {ws_bg_path} and {art_bg_path}")
    
    # Crop exactly 520px from focal area (y = crop_y_start to crop_y_start + 520)
    # If crop exceeds bounds, adjust
    if crop_y_start + 520 > W:
        crop_y_start = W - 520
    bg_crop = bg_resized.crop((0, crop_y_start, W, crop_y_start + 520))
    
    # Paste to top (y = 0 to 520) - 0% overlay, bright and clear
    img.paste(bg_crop, (0, 0))
    
    # Gold Separator Line at y = 520 to 526 (6px thick)
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 520, W, 526], fill=GOLD_BORDER)
    
    # Fonts
    font_bold = "C:/Windows/Fonts/segoeuib.ttf"
    font_regular = "C:/Windows/Fonts/segoeui.ttf"
    font_semibold = "C:/Windows/Fonts/segoeuisb.ttf" if os.path.exists("C:/Windows/Fonts/segoeuisb.ttf") else font_bold
    
    head_font = ImageFont.truetype(font_bold, 44)
    sub_font = ImageFont.truetype(font_regular, 28)
    addr_font = ImageFont.truetype(font_semibold, 26)
    cta_font = ImageFont.truetype(font_bold, 30)
    footer_font = ImageFont.truetype(font_semibold, 22)
    
    # 1. Judul Utama (y = 560px, kuning emas #FFD700)
    headline_text = "TENSI & GULA DARAH SERING NAIK TURUN?"
    bbox_h = head_font.getbbox(headline_text)
    hw = bbox_h[2] - bbox_h[0]
    hx = (W - hw) // 2
    draw.text((hx, 560), headline_text, font=head_font, fill=GOLD_HEADLINE)
    
    # 2. Subteks (y = 635px, putih)
    subtext_text = "Ikhtiar Bantu Kelola Akar Masalah, Sirkulasi & Saraf Lebih Tenang"
    bbox_s = sub_font.getbbox(subtext_text)
    sw = bbox_s[2] - bbox_s[0]
    sx = (W - sw) // 2
    draw.text((sx, 635), subtext_text, font=sub_font, fill=WHITE)
    
    # 3. Alamat (y = 720px, krem #F5F0E1)
    address_text = "Jl. Batua Raya 10B No. 9, Makassar | WA: 0811-4433-27"
    bbox_a = addr_font.getbbox(address_text)
    aw = bbox_a[2] - bbox_a[0]
    ax = (W - aw) // 2
    draw.text((ax, 720), address_text, font=addr_font, fill=CREAM)
    
    # 4. Tombol CTA (y = 810px, kotak emas #D4AF37, teks hitam tebal 30px, tanpa simbol panah)
    cta_text = "KONSULTASI VIA WHATSAPP"
    bbox_c = cta_font.getbbox(cta_text)
    cw = bbox_c[2] - bbox_c[0]
    ch = bbox_c[3] - bbox_c[1]
    
    btn_w = max(580, cw + 120)
    btn_h = 76
    btn_x1 = (W - btn_w) // 2
    btn_y1 = 805
    btn_x2 = btn_x1 + btn_w
    btn_y2 = btn_y1 + btn_h
    draw.rounded_rectangle([btn_x1, btn_y1, btn_x2, btn_y2], radius=16, fill=GOLD_BORDER)
    
    tx = btn_x1 + (btn_w - cw) // 2
    ty = btn_y1 + (btn_h - ch) // 2 - 3
    draw.text((tx, ty), cta_text, font=cta_font, fill=BLACK)
    
    # 5. Footer Kecil (y = 925px, #D4AF37, 22px)
    footer_text = "TOTOK SARAF & RUANG PULIH MAKASSAR"
    bbox_f = footer_font.getbbox(footer_text)
    fw = bbox_f[2] - bbox_f[0]
    fx = (W - fw) // 2
    draw.text((fx, 925), footer_text, font=footer_font, fill=GOLD_BORDER)
    
    # Save outputs
    targets = [
        os.path.join(ws_dir, output_workspace_banner),
        os.path.join(ws_dir, output_workspace_banner_alias),
        os.path.join(output_artifact_dir, output_workspace_banner),
        os.path.join(output_artifact_dir, output_workspace_banner_alias)
    ]
    for target in targets:
        img.save(target, "PNG", quality=95)
        print(f"Saved banner: {target}")

if __name__ == "__main__":
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else ""
    crop = int(sys.argv[2]) if len(sys.argv) > 2 else 150
    if src and os.path.exists(src):
        render_banner_3(src, crop_y_start=crop)
    else:
        print("Please provide a valid source background image.")
