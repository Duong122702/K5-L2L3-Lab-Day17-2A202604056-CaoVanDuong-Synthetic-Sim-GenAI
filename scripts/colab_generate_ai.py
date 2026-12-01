# Sinh ảnh AI cho Day 17 trên Google Colab (Runtime -> T4 GPU).
# Mỗi khối "# %%" là một cell: chép lần lượt từng khối vào Colab và chạy theo thứ tự.

# %% [Cell 1] Cài thư viện
!pip install -q diffusers transformers accelerate

# %% [Cell 2] Cấu hình
import os, csv, json, shutil, torch
import numpy as np
from PIL import Image

MODEL = "sd15"          # "sd15" (nhanh, ~6 s/ảnh) hoặc "sdxl" (đẹp hơn, ~25 s/ảnh)
N_PER_GROUP = 7         # sinh dư để còn loại ảnh hỏng; sau đó giữ 4-6 ảnh/nhóm
STEPS = 30
GUIDANCE = 7.0
SEED_BASE = 2026        # cố định seed để sinh lại được đúng ảnh

NEGATIVE = ("cartoon, illustration, painting, anime, 3d render, deformed, distorted, "
            "disfigured, bad anatomy, extra limbs, extra wheels, melted car, blurry, lowres, "
            "text, watermark, logo, aerial view, top-down view")

# Mỗi nhóm có 2 biến thể prompt, dùng xen kẽ để ảnh đa dạng hơn.
PROMPTS = {
    "g1": [
        "dashcam photo from a car, Vietnamese residential street, a small child stepping out "
        "from behind a parked white bus, motorbikes parked on sidewalk, Vietnamese shop signs, "
        "daytime, photorealistic",
        "dashcam photo, narrow street in Vietnam, school child running out from behind a "
        "stopped city bus into the road, cars nearby, overcast day, photorealistic",
    ],
    "g2": [
        "dashcam photo at night, Hanoi street, heavy rain, a pedestrian crossing the road in "
        "front of the car, wet asphalt with reflections of street lights, cars and a bus, "
        "photorealistic",
        "dashcam photo at night, rainy Vietnamese city street, person with umbrella crossing at "
        "a crosswalk, raindrops, headlights glare on wet road, photorealistic",
    ],
    "g3": [
        "dashcam photo, narrow Vietnamese alley in daytime, parked cars along the side, people "
        "walking, motorbikes, small houses with shop signs, photorealistic",
        "dashcam photo, crowded narrow alley in Ho Chi Minh City, parked car and van, "
        "pedestrians and street vendors, sunny day, photorealistic",
    ],
    "g4": [
        "dashcam photo, Vietnamese road in dense morning fog, a bus and cars ahead, a person "
        "standing on the roadside, low visibility, photorealistic",
        "dashcam photo, Vietnamese street at sunset with strong backlight and sun glare, "
        "silhouettes of pedestrians, a bus and cars ahead, photorealistic",
    ],
    "g5": [
        "dashcam photo, crowded Vietnamese city street at rush hour, city buses, cars, many "
        "pedestrians and motorbikes, photorealistic",
        "dashcam photo, Hanoi traffic jam at evening rush hour, bus and cars in front, people "
        "crossing between vehicles, photorealistic",
    ],
}

RAW = "raw"             # ảnh sinh ra (chưa lọc)
OUT = "ai_images"       # ảnh giữ lại, đổi tên g1_01.png... để nộp
os.makedirs(RAW, exist_ok=True)

# %% [Cell 3] Tải model
if not torch.cuda.is_available():
    raise SystemExit(f"Chưa có GPU (torch {torch.__version__}). Vào Runtime -> Change runtime "
                     "type -> T4 GPU -> Save, rồi chạy lại từ Cell 1.")
print("GPU:", torch.cuda.get_device_name(0))
from diffusers import (StableDiffusionPipeline, StableDiffusionXLPipeline,
                       DPMSolverMultistepScheduler)

if MODEL == "sdxl":
    MODEL_ID, W, H = "stabilityai/stable-diffusion-xl-base-1.0", 1024, 576
    pipe = StableDiffusionXLPipeline.from_pretrained(
        MODEL_ID, torch_dtype=torch.float16, variant="fp16", use_safetensors=True)
else:
    MODEL_ID, W, H = "stable-diffusion-v1-5/stable-diffusion-v1-5", 768, 432
    pipe = StableDiffusionPipeline.from_pretrained(MODEL_ID, torch_dtype=torch.float16)
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config)
pipe = pipe.to("cuda")
pipe.enable_attention_slicing()
print("Model:", MODEL_ID, f"{W}x{H}")

# %% [Cell 4] Sinh ảnh và ghi log (có thể chạy lại: ảnh đã có sẽ được bỏ qua)
log_path = os.path.join(RAW, "generation_log.csv")
rows = []
for g, variants in PROMPTS.items():
    for i in range(N_PER_GROUP):
        name = f"{g}_raw_{i:02d}.png"
        prompt = variants[i % len(variants)]
        seed = SEED_BASE + int(g[1]) * 100 + i
        path = os.path.join(RAW, name)
        if not os.path.exists(path):
            gen = torch.Generator("cuda").manual_seed(seed)
            img = pipe(prompt, negative_prompt=NEGATIVE, width=W, height=H,
                       num_inference_steps=STEPS, guidance_scale=GUIDANCE,
                       generator=gen).images[0]
            img.save(path)
        black = bool(np.asarray(Image.open(path)).max() < 10)   # ảnh đen = bị safety checker chặn
        rows.append({"file": name, "group": g, "seed": seed, "prompt": prompt,
                     "negative": NEGATIVE, "model": MODEL_ID, "size": f"{W}x{H}",
                     "steps": STEPS, "guidance": GUIDANCE, "black": black})
        print(name, "seed", seed, "(ẢNH ĐEN)" if black else "")
with open(log_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
print("Đã sinh", len(rows), "ảnh. Log:", log_path)

# %% [Cell 5] Xem ảnh theo nhóm để chọn ảnh giữ lại
import matplotlib.pyplot as plt
for g in PROMPTS:
    files = sorted(f for f in os.listdir(RAW) if f.startswith(g + "_raw_"))
    fig, axes = plt.subplots(1, len(files), figsize=(4 * len(files), 3))
    for ax, f in zip(np.atleast_1d(axes), files):
        ax.imshow(Image.open(os.path.join(RAW, f))); ax.set_title(f); ax.axis("off")
    plt.tight_layout(); plt.show()

# %% [Cell 6] Ghi số thứ tự ảnh muốn GIỮ cho từng nhóm (ít nhất 4/nhóm, tổng 20-30)
# Loại ảnh: người/xe méo, không phải góc nhìn dashcam, ảnh đen, không có person/car/bus.
# Nếu một nhóm thiếu ảnh tốt: tăng N_PER_GROUP rồi chạy lại Cell 4 (ảnh cũ giữ nguyên).
KEEP = {
    "g1": [0, 1, 2, 3, 4],
    "g2": [0, 1, 2, 3, 4],
    "g3": [0, 1, 2, 3, 4],
    "g4": [0, 1, 2, 3, 4],
    "g5": [0, 1, 2, 3, 4],
}

# %% [Cell 7] Đổi tên ảnh được chọn sang ai_images/ và tạo tóm tắt cho report
if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
by_file = {r["file"]: r for r in rows}
kept_log = []
for g, idxs in KEEP.items():
    assert len(idxs) >= 4, f"{g} cần ít nhất 4 ảnh"
    for k, i in enumerate(idxs, 1):
        src, dst = f"{g}_raw_{i:02d}.png", f"{g}_{k:02d}.png"
        shutil.copy(os.path.join(RAW, src), os.path.join(OUT, dst))
        kept_log.append({**by_file[src], "kept_as": dst})

total = len(rows)
kept = len(kept_log)
assert 20 <= kept <= 30, f"Đang giữ {kept} ảnh, cần 20-30"
with open("ai_generation_summary.md", "w", encoding="utf-8") as f:
    f.write(f"- Model / công cụ: {MODEL_ID} (diffusers, Colab T4), {W}x{H}, "
            f"{STEPS} steps, guidance {GUIDANCE}, DPM++ scheduler\n")
    f.write(f"- Negative prompt: `{NEGATIVE}`\n- Prompt:\n")
    for g, variants in PROMPTS.items():
        for v in variants:
            f.write(f"  - {g.upper()}: `{v}`\n")
    f.write(f"- Số ảnh sinh ra: {total}            Số ảnh giữ lại: {kept} "
            f"(loại {total - kept})\n")
    for g in PROMPTS:
        n_gen = sum(r["group"] == g for r in rows)
        f.write(f"  - {g.upper()}: sinh {n_gen}, giữ {len(KEEP[g])}\n")
with open(os.path.join(RAW, "kept_log.json"), "w", encoding="utf-8") as f:
    json.dump(kept_log, f, ensure_ascii=False, indent=1)
print(open("ai_generation_summary.md", encoding="utf-8").read())

# %% [Cell 8] Nén để tải về (tải ai_day17.zip ở thanh Files bên trái)
!zip -qr ai_day17.zip ai_images raw/generation_log.csv raw/kept_log.json ai_generation_summary.md
print("Xong: ai_day17.zip")
