from PIL import Image, ImageDraw, ImageFont
import shutil
import os

def render_banner(
    bg_source_path,
    output_workspace_path,
    output_split_path,
    output_artifact_path,
    output_artifact_split_path,
    headline_text,
    headline_font_size,
    subtext_text,
    address_text,
    cta_text,
    crop_y_start=180
):
    W, H = 1080, 1080
    
    # 1. Base canvas with Solid Dark Green bottom: #0D3B2E -> (13, 59, 46)
    DARK_GREEN = (13, 59, 46)
    img = Image.new("RGB", (W, H), DARK_GREEN)
    
    # 2. Load background illustration
    bg = Image.open(bg_source_path).convert("RGB")
    # Resize keeping aspect ratio to 1080x1080
    bg_resized = bg.resize((W, W), Image.Resampling.LANCZOS)
    
    # Crop exactly 520px from the focal center (y = 180 to 700)
    bg_crop = bg_resized.crop((0, crop_y_start, W, crop_y_start + 520))
    
    # Paste to top (y = 0 to 520) - 0% overlay, crystal clear illustration
    img.paste(bg_crop, (0, 0))
    
    # 3. Gold Separator Line at y = 520 to 526 (6px thick)
    GOLD_BORDER = (212, 175, 55)   # #D4AF37
    GOLD_HEADLINE = (255, 215, 0)  # #FFD700
    WHITE = (255, 255, 255)
    CREAM = (245, 247, 246)
    BLACK = (10, 10, 10)
    
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 520, W, 526], fill=GOLD_BORDER)
    
    # 4. Fonts
    font_bold = "C:/Windows/Fonts/segoeuib.ttf"
    font_regular = "C:/Windows/Fonts/segoeui.ttf"
    font_semibold = "C:/Windows/Fonts/segoeuisb.ttf" if os.path.exists("C:/Windows/Fonts/segoeuisb.ttf") else font_bold
    
    head_font = ImageFont.truetype(font_bold, headline_font_size)
    sub_font = ImageFont.truetype(font_regular, 30)
    addr_font = ImageFont.truetype(font_regular, 24)
    cta_font = ImageFont.truetype(font_bold, 30)
    
    # 5. Judul Utama (y = 560px, kuning emas #FFD700)
    bbox_h = head_font.getbbox(headline_text)
    hw = bbox_h[2] - bbox_h[0]
    hx = (W - hw) // 2
    draw.text((hx, 560), headline_text, font=head_font, fill=GOLD_HEADLINE)
    
    # 6. Subteks (y = 640px, putih)
    bbox_s = sub_font.getbbox(subtext_text)
    sw = bbox_s[2] - bbox_s[0]
    sx = (W - sw) // 2
    draw.text((sx, 640), subtext_text, font=sub_font, fill=WHITE)
    
    # 7. Alamat (y = 730px, putih krem)
    bbox_a = addr_font.getbbox(address_text)
    aw = bbox_a[2] - bbox_a[0]
    ax = (W - aw) // 2
    draw.text((ax, 730), address_text, font=addr_font, fill=CREAM)
    
    # 8. Tombol CTA (y = 820px, kotak emas #D4AF37, teks hitam tebal 30px, tanpa simbol panah)
    bbox_c = cta_font.getbbox(cta_text)
    cw = bbox_c[2] - bbox_c[0]
    ch = bbox_c[3] - bbox_c[1]
    
    btn_w = max(580, cw + 120)
    btn_h = 76
    btn_x1 = (W - btn_w) // 2
    btn_y1 = 820
    btn_x2 = btn_x1 + btn_w
    btn_y2 = btn_y1 + btn_h
    
    draw.rounded_rectangle([btn_x1, btn_y1, btn_x2, btn_y2], radius=16, fill=GOLD_BORDER)
    
    tx = btn_x1 + (btn_w - cw) // 2
    ty = btn_y1 + (btn_h - ch) // 2 - 3
    draw.text((tx, ty), cta_text, font=cta_font, fill=BLACK)
    
    # 9. Save to workspace and artifact locations
    for p in [output_workspace_path, output_split_path, output_artifact_path, output_artifact_split_path]:
        img.save(p, "PNG", quality=95)
        print(f"Saved: {p}")

art_dir = r"C:\Users\Asus\.gemini\antigravity\brain\7b2c9be2-9470-4cb1-a8c7-786cbe48aa45"
ws_dir = r"d:\aplikasi AI\vibe coder\agent-iklan-meta"

# Banner 1
render_banner(
    bg_source_path=os.path.join(art_dir, "bg_1_1794744491394.jpg"),
    output_workspace_path=os.path.join(ws_dir, "banner-1.png"),
    output_split_path=os.path.join(ws_dir, "banner-1-split.png"),
    output_artifact_path=os.path.join(art_dir, "banner-1.png"),
    output_artifact_split_path=os.path.join(art_dir, "banner-1-split.png"),
    headline_text="SERING KEBAS & PINGGANG KAKU?",
    headline_font_size=46,
    subtext_text="Ikhtiar Pemulihan Saraf Kejepit Tanpa Operasi",
    address_text="Jl. Batua Raya 10B No. 9, Makassar | WA: 0811-4433-27",
    cta_text="KONSULTASI VIA WHATSAPP",
    crop_y_start=180
)

# Banner 2
render_banner(
    bg_source_path=os.path.join(art_dir, "bg_2_1794744510099.jpg"),
    output_workspace_path=os.path.join(ws_dir, "banner-2.png"),
    output_split_path=os.path.join(ws_dir, "banner-2-split.png"),
    output_artifact_path=os.path.join(art_dir, "banner-2.png"),
    output_artifact_split_path=os.path.join(art_dir, "banner-2-split.png"),
    headline_text="SHOLAT & SUJUD TANPA NGILU PINGGANG",
    headline_font_size=44,
    subtext_text="Urai Titik Saraf Terjepit, Tubuh Kembali Enteng",
    address_text="Jl. Batua Raya 10B No. 9, Makassar | WA: 0811-4433-27",
    cta_text="CEK JADWAL TERAPI VIA WA",
    crop_y_start=180
)
