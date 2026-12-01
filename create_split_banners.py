from PIL import Image, ImageDraw, ImageFont
import os

def create_split_banner(
    bg_path,
    output_path,
    headline,
    headline_size,
    subtext,
    address,
    cta_text,
    crop_y_start=140
):
    W, H = 1080, 1080
    
    # 1. Base Canvas
    # Bottom solid dark green #0D3B2E -> (13, 59, 46)
    DARK_GREEN = (13, 59, 46)
    img = Image.new("RGB", (W, H), DARK_GREEN)
    
    # 2. Top Illustration (y = 0 to 520px) - 0% overlay, 100% bright & clear
    bg = Image.open(bg_path).convert("RGB")
    # Resize keeping aspect ratio, width = 1080
    orig_w, orig_h = bg.size
    scale = W / orig_w
    resized_h = int(orig_h * scale)
    bg_resized = bg.resize((W, resized_h), Image.Resampling.LANCZOS)
    
    # Crop exactly 1080 x 520
    crop_top = max(0, min(crop_y_start, resized_h - 520))
    bg_crop = bg_resized.crop((0, crop_top, W, crop_top + 520))
    
    # Paste at (0, 0)
    img.paste(bg_crop, (0, 0))
    
    # 3. Gold Separator Line at y = 520px (6px thick, y = 520 to 526)
    # Color #D4AF37 -> (212, 175, 55)
    GOLD = (212, 175, 55)
    GOLD_TEXT = (255, 215, 0)      # #FFD700
    WHITE = (255, 255, 255)         # #FFFFFF
    CREAM = (245, 247, 246)         # Soft cream white
    BLACK = (10, 10, 10)            # Sharp dark text for CTA
    
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 520, W, 526], fill=GOLD)
    
    # 4. Fonts
    font_bold = "C:/Windows/Fonts/segoeuib.ttf"
    font_regular = "C:/Windows/Fonts/segoeui.ttf"
    font_semibold = "C:/Windows/Fonts/segoeuisb.ttf" if os.path.exists("C:/Windows/Fonts/segoeuisb.ttf") else font_bold
    
    head_font = ImageFont.truetype(font_bold, headline_size)
    sub_font = ImageFont.truetype(font_regular, 30)
    addr_font = ImageFont.truetype(font_regular, 24)
    cta_font = ImageFont.truetype(font_bold, 30)
    
    # 5. Judul Utama (y = 560px, kuning emas #FFD700)
    bbox_h = head_font.getbbox(headline)
    hw = bbox_h[2] - bbox_h[0]
    hx = (W - hw) // 2
    draw.text((hx, 560), headline, font=head_font, fill=GOLD_TEXT)
    
    # 6. Subteks (y = 640px, putih)
    bbox_s = sub_font.getbbox(subtext)
    sw = bbox_s[2] - bbox_s[0]
    sx = (W - sw) // 2
    draw.text((sx, 640), subtext, font=sub_font, fill=WHITE)
    
    # 7. Alamat (y = 730px, putih krem)
    bbox_a = addr_font.getbbox(address)
    aw = bbox_a[2] - bbox_a[0]
    ax = (W - aw) // 2
    draw.text((ax, 730), address, font=addr_font, fill=CREAM)
    
    # 8. Tombol CTA (y = 820px, kotak emas #D4AF37, teks hitam tebal 30px)
    bbox_c = cta_font.getbbox(cta_text)
    cw = bbox_c[2] - bbox_c[0]
    ch = bbox_c[3] - bbox_c[1]
    
    btn_w = max(560, cw + 120)
    btn_h = 76
    btn_x1 = (W - btn_w) // 2
    btn_y1 = 820
    btn_x2 = btn_x1 + btn_w
    btn_y2 = btn_y1 + btn_h
    
    # Rounded golden rectangle for CTA button
    draw.rounded_rectangle([btn_x1, btn_y1, btn_x2, btn_y2], radius=16, fill=GOLD)
    
    # CTA Text centered inside button (No arrow symbol)
    tx = btn_x1 + (btn_w - cw) // 2
    ty = btn_y1 + (btn_h - ch) // 2 - 4
    draw.text((tx, ty), cta_text, font=cta_font, fill=BLACK)
    
    # 9. Save
    img.save(output_path, "PNG", quality=95)
    print(f"Successfully created: {output_path}")

# Run Banner 1
create_split_banner(
    bg_path="bg-1.png",
    output_path="banner-1.png",
    headline="SERING KEBAS & PINGGANG KAKU?",
    headline_size=46,
    subtext="Ikhtiar Pemulihan Saraf Kejepit Tanpa Operasi",
    address="Jl. Batua Raya 10B No. 9, Makassar | WA: 0811-4433-27",
    cta_text="KONSULTASI VIA WHATSAPP",
    crop_y_start=130
)

# Run Banner 2
create_split_banner(
    bg_path="bg-2.png",
    output_path="banner-2.png",
    headline="SHOLAT & SUJUD TANPA NGILU PINGGANG",
    headline_size=44,
    subtext="Urai Titik Saraf Terjepit, Tubuh Kembali Enteng",
    address="Jl. Batua Raya 10B No. 9, Makassar | WA: 0811-4433-27",
    cta_text="CEK JADWAL TERAPI VIA WA",
    crop_y_start=110
)
