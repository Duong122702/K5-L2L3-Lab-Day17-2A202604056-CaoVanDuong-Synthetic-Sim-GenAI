# Ảnh sinh bằng AI

- Model / công cụ: Stable Diffusion 1.5 (`stable-diffusion-v1-5/stable-diffusion-v1-5`, giấy phép CreativeML OpenRAIL-M) qua thư viện `diffusers` trên Google Colab (GPU T4). Ảnh 768×432, 30 bước, guidance 7.0, scheduler DPM++, seed cố định `2026 + nhóm×100 + i` để sinh lại được. Code: [scripts/colab_generate_ai.ipynb](../scripts/colab_generate_ai.ipynb).
- Prompt (ghi các prompt đã dùng): mỗi nhóm 2 biến thể, dùng xen kẽ. Prompt gốc trong SCENARIO.md được thêm chi tiết bối cảnh Việt Nam và `photorealistic`.
  - Negative prompt chung: `cartoon, illustration, painting, anime, 3d render, deformed, distorted, disfigured, bad anatomy, extra limbs, extra wheels, melted car, blurry, lowres, text, watermark, logo, aerial view, top-down view`
  - G1: `dashcam photo from a car, Vietnamese residential street, a small child stepping out from behind a parked white bus, motorbikes parked on sidewalk, Vietnamese shop signs, daytime, photorealistic`
  - G1: `dashcam photo, narrow street in Vietnam, school child running out from behind a stopped city bus into the road, cars nearby, overcast day, photorealistic`
  - G2: `dashcam photo at night, Hanoi street, heavy rain, a pedestrian crossing the road in front of the car, wet asphalt with reflections of street lights, cars and a bus, photorealistic`
  - G2: `dashcam photo at night, rainy Vietnamese city street, person with umbrella crossing at a crosswalk, raindrops, headlights glare on wet road, photorealistic`
  - G3: `dashcam photo, narrow Vietnamese alley in daytime, parked cars along the side, people walking, motorbikes, small houses with shop signs, photorealistic`
  - G3: `dashcam photo, crowded narrow alley in Ho Chi Minh City, parked car and van, pedestrians and street vendors, sunny day, photorealistic`
  - G4: `dashcam photo, Vietnamese road in dense morning fog, a bus and cars ahead, a person standing on the roadside, low visibility, photorealistic`
  - G4: `dashcam photo, Vietnamese street at sunset with strong backlight and sun glare, silhouettes of pedestrians, a bus and cars ahead, photorealistic`
  - G5: `dashcam photo, crowded Vietnamese city street at rush hour, city buses, cars, many pedestrians and motorbikes, photorealistic`
  - G5: `dashcam photo, Hanoi traffic jam at evening rush hour, bus and cars in front, people crossing between vehicles, photorealistic`
- Số ảnh sinh ra: 35 (7 ảnh/nhóm)            Số ảnh giữ lại: 25 (5 ảnh/nhóm, loại 10)
- Gán nhãn: 132 box (71 `person`, 57 `car`, 4 `bus`) trong [ai_images/boxes.xml](../ai_images/boxes.xml). Box được gán sơ bộ bằng YOLO (`yolo26m`, lớp COCO: person, car, truck→car, bus; bỏ xe máy, xe đạp, vật dưới khoảng 20×20 px), rồi rà và sửa tay trong `label_ai.html`. Thêm tay 5 box YOLO bỏ sót (g2_02, g2_05, g3_05, g4_05).

  | Nhóm | person | car | bus | Ảnh không có box |
  |---|---:|---:|---:|---|
  | G1 | 11 | 0 | 0 | g1_05 |
  | G2 | 2 | 9 | 1 | g2_01 |
  | G3 | 20 | 0 | 0 | – |
  | G4 | 2 | 2 | 0 | g4_02, g4_03 |
  | G5 | 36 | 46 | 3 | – |

- Lỗi thường gặp ở ảnh AI:
  - **Không theo đúng đối tượng trong prompt**: G1 không ảnh nào có xe buýt dù prompt yêu cầu "child behind a parked bus". G3 yêu cầu ô tô đỗ nhưng chỉ ra xe máy. G4 yêu cầu bus và cars nhưng g4_02, g4_03 chỉ có đường trống.
  - **Sai góc nhìn**: g1_01 chụp thẳng vào mặt tiền nhà từ vỉa hè, g4_03 nhìn ra cánh đồng, không phải góc dashcam nhìn dọc đường.
  - **Vật thể biến dạng ở xa**: xe và người ở đám đông xa (g5_01, g5_03) bị dính vào nhau, méo, khó tách để gán box.
  - **Ảnh đêm mưa quá nhoè và bokeh** (g2_03, g2_05): xe chỉ còn là đốm sáng, khó xác định ranh giới, box chỉ gần đúng.
  - **Phong cách "ảnh đẹp"** thay vì ảnh camera hành trình: màu bão hoà, góc cân đối, không có nắp capo hay méo ống kính.
- So với ảnh CARLA, ảnh AI hơn gì và kém gì:
  - **Hơn**: bối cảnh Việt Nam thật hơn (biển hiệu, nhà ống, xe máy, mật độ người). Thời tiết và ánh sáng đa dạng và chân thực hơn nhiều: mưa rơi thấy rõ, mặt đường phản chiếu, sương mù, ngược sáng, điều mà lô CARLA S-01 không đạt (không thấy mưa ở ảnh nào). Người đi bộ đa dạng về tuổi, quần áo, có ô, có trẻ em, trong khi CARLA lặp một mẫu nhân vật. Giờ tan tầm (G5) có hàng chục người và xe, CARLA gần như đường trống.
  - **Kém**: không điều khiển được bố cục. Không ép được tình huống cụ thể như "trẻ em ló ra sau xe buýt cách 10 m", trong khi CARLA đặt được chính xác vị trí, khoảng cách. Không có nhãn tự động: CARLA có sẵn box, mask, visibility chính xác tới pixel, còn ảnh AI phải gán nhãn và vẫn có sai số, nhất là ảnh nhoè. Một phần ảnh không dùng được (không có vật thể, sai góc nhìn) nên tỉ lệ ảnh hữu ích thấp hơn. Có rủi ro chi tiết phi vật lý (xe méo, người dính nhau) mà mô hình có thể học sai.
  - **Kết luận**: hai nguồn bổ sung cho nhau. CARLA dùng cho ca hiếm cần kiểm soát hình học và nhãn chính xác. Ảnh AI dùng để tăng đa dạng bối cảnh Việt Nam, thời tiết và mật độ. Lần sau nên dùng model mạnh hơn (SDXL) hoặc ControlNet để ép bố cục cho G1.
