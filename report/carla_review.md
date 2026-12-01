# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Trời tối nhưng mặt đường sáng đều, gần như không có bóng. Không thấy mưa, đường gần như khô. Xe buýt nằm ngang chắn hai làn, đè lên vạch vàng. Có 1 người băng qua trước xe, thấy trọn người. Không có xe con phía trước, đường trống.
- Nhận xét nhãn: Box `bus` (vis 0.99) và `person` (vis 1.0) sát vật; box bus rộng thêm do gương chiếu hậu. 14 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Tăng `wetness`/`precipitation_deposits` lên khoảng 70, giảm đèn môi trường. Đặt xe con #2 trong khung hình, cách 15–25 m.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Lỗi spawn: cây mọc xuyên qua nóc xe buýt, đuôi xe đè lên dải phân cách. Mặt đường có vệt phản chiếu đèn nhưng không thấy hạt mưa. Người ló ra ở đầu xe, đúng ca nguy hiểm. Không có xe con.
- Nhận xét nhãn: Box `bus` sát; vis 0.94 do cây che, khớp ảnh. Box `person` sát. Ảnh phi thực tế nên loại khỏi tập train. 39 đối tượng vis = 0 cần lọc.
- Cần cải thiện kịch bản: Kiểm tra va chạm khi spawn xe buýt với cây, cột; chỉ đặt xe trên mặt đường. Giữ vị trí người ở đầu xe.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Ngã tư có đèn tín hiệu và đèn đường. Mặt đường mờ trắng, hơi ướt, có sương nhẹ ở xa, không thấy mưa rơi. Xe buýt nằm ngang đè vạch vàng, người ở giữa phía trước xe. Không có phương tiện nào khác.
- Nhận xét nhãn: Box `bus` (vis 0.99) và `person` (vis 1.0) sát vật, mask đúng dáng. 5 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm xe con chạy qua ngã tư và xe dừng chờ đèn đỏ để đúng mật độ. Thêm người khuất sau xe buýt.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Đuôi xe buýt chồm lên vỉa hè. Người đứng trên vỉa hè cạnh gốc cây, không phải đang băng qua đường. Cây ở tiền cảnh che một phần đuôi xe. Có 1 xe con đỏ ở xa bên phải. Mặt đường có phản chiếu đèn.
- Nhận xét nhãn: Box `bus` vis 0.93 (cây che), hợp lý. Box `person` sát. `car` #16 (vis 1.0) sát xe đỏ. 34 đối tượng vis = 0 cần lọc.
- Cần cải thiện kịch bản: Đặt xe buýt hoàn toàn trên làn đường. Cho người đi bộ xuống lòng đường, đi ngang trước xe.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt rất gần (box rộng khoảng 713 px), có vẻ gần hơn 10 m. Đầu xe trùm lên vỉa hè có chậu hoa. Người ở giữa phía trước. Sau đầu xe có một vật màu đỏ giống xe tải. Đường tối, khô.
- Nhận xét nhãn: Box `bus` và `person` sát. `car` #4 chỉ là dải 77×5 px thấy dưới gầm xe (vis 0.01), nên lọc. Vật đỏ sau đầu xe không có nhãn, cần kiểm tra lại.
- Cần cải thiện kịch bản: Lùi xe buýt về khoảng 10–12 m và đặt trên lòng đường. Lọc đối tượng có chiều cao dưới 20 px.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Khu dân cư, nhà mái đỏ bên phải. Xe buýt nằm ngang hợp lý. Người đi gần đầu xe. Mặt đường có vài vệt ướt nhưng không thấy mưa. Không có xe hay người khác.
- Nhận xét nhãn: Box `bus` (vis 0.98) gồm cả gương, `person` sát. 10 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Bật hạt mưa và tăng độ ướt. Thêm xe đỗ ven đường và người trên vỉa hè.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Có xe con xanh đen bên trái và một xe khác thấp thoáng dưới gầm xe buýt (có ánh đèn phanh đỏ trên mặt đường). Nhà gạch đỏ bên phải, mặt đường bên phải ướt. Người đi ở giữa trước xe buýt. Ảnh có nhiều xe hơn phần lớn lô.
- Nhận xét nhãn: `car` #12 (vis 0.94) sát. `car` #7 chỉ thấy 82×18 px dưới gầm (vis 0.18), nên lọc. Box `bus`, `person` sát.
- Cần cải thiện kịch bản: Giữ mật độ giao thông như ảnh này. Đặt xe con #2 trong làn ego thay vì khuất sau xe buýt.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Cảnh trong hầm hoặc bãi đỗ có mái, đèn trần sáng trắng nên không phải đêm mưa. Mặt đường lại có vũng nước, không hợp lý trong hầm. Đuôi xe buýt chạm vào cột bê tông bên trái. Người đi gần đuôi xe.
- Nhận xét nhãn: Box `bus` (vis 0.99) và `person` sát. `car` #2 chỉ 38×9 px (vis 0.03), cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Loại spawn point trong hầm, đường có mái khỏi kịch bản mưa. Kiểm tra va chạm giữa xe buýt và cột.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Bánh trước xe buýt leo lên vỉa hè, đầu xe gần sát tòa nhà trắng. Người đi giữa làn trước đầu xe. Mặt đường hơi bóng, không thấy mưa. Không có xe khác.
- Nhận xét nhãn: Box `bus` (vis 0.99) và `person` sát vật. 6 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Ràng buộc xe buýt nằm trọn trong lòng đường, cách vỉa hè ít nhất 0,5 m. Thêm xe con phía trước.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Khu ngoại ô, đường cong, có bãi cỏ. Đầu xe buýt lấn lên cỏ, xe nằm chéo trên đoạn cong. Người đi gần bánh sau. Đường khô, không có mưa. Không có xe khác.
- Nhận xét nhãn: Box `bus` (vis 0.98) và `person` sát. 3 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Tránh spawn ở đoạn đường cong hẹp. Bật mưa để mặt đường ướt.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đường ngoại ô có tường gạch, cây và đèn đường. Xe buýt nằm ngang hợp lý, cách khoảng đúng yêu cầu. Người ở giữa trước xe. Mặt đường hơi ướt và có sương nhẹ. Không có xe khác.
- Nhận xét nhãn: Box `bus` (vis 0.99) và `person` sát, mask đúng. Không có đối tượng ẩn. Không thiếu nhãn.
- Cần cải thiện kịch bản: Ảnh khá đạt về bố cục. Chỉ cần thêm mưa rơi, xe con phía trước và vài người đi bộ.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Phố có chung cư và cửa cuốn. Xe buýt rất gần, chiếm gần hết chiều ngang ảnh, có vẻ gần hơn 10 m. Người đứng ngay trước bánh sau. Có sương mờ, không thấy mưa. Đường trống.
- Nhận xét nhãn: Box `bus` (vis 0.98) và `person` sát. 34 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Lùi xe buýt về 10–12 m. Thêm xe đỗ trước các cửa cuốn.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đầu xe buýt chạm vào tường đá bên phải, đèn chiếu loá trên tường. Người đi gần đầu xe. Mặt đường có phản chiếu ướt. Có xe khuất sau đuôi xe buýt.
- Nhận xét nhãn: `car` #17 chỉ 23×29 px (vis 0.27) và `car` #2 là dải 80×6 px dưới gầm (vis 0.03), đều nên lọc. Box `bus`, `person` sát.
- Cần cải thiện kịch bản: Kiểm tra va chạm xe buýt với tường. Đưa xe khác ra khỏi vùng khuất để thấy rõ.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Có xe thể thao đỏ đang chạy bên phải, bật đèn. Xe buýt nằm ngang trong làn, người ở giữa trước xe. Đường khô, không có mưa. Bối cảnh tường đá và nhà dân.
- Nhận xét nhãn: `car` #14 (vis 0.97) sát xe đỏ, bị cắt ở mép ảnh. Box `bus`, `person` sát. 30 đối tượng vis = 0 cần lọc.
- Cần cải thiện kịch bản: Giữ xe chạy ngang như ảnh này. Thêm mưa và độ ướt mặt đường.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Cùng bối cảnh tường đá với ảnh 02 và 13, nền bị lặp. Đầu xe buýt sát tường. Người bước ra ở đầu xe, gần bánh trước. Mặt đường có vệt ướt. Không có xe khác.
- Nhận xét nhãn: Box `bus` (vis 0.98) và `person` (vis 1.0) sát. 41 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Giảm số frame ở cùng vị trí này. Đổi spawn point sang nơi khác trên Town03.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Có thêm 1 người khác (áo xanh lá) đứng trên vỉa hè cạnh ghế đá, nên người đa dạng hơn. Người chính đứng trước bánh trước xe buýt. Mặt đường có vệt sáng phản chiếu. Không có xe khác.
- Nhận xét nhãn: `person` #7 (vis 1.0) và `person` #3 đều sát. Box `bus` sát. 4 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Giữ việc có người phụ trên vỉa hè. Thêm người khuất sau xe buýt và xe con phía trước.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Xe buýt gần, hơi chéo. Người đứng sát đuôi xe, cạnh bánh sau, đang bước ra. Mặt đường loang ướt, tường gạch bên phải. Không có xe khác.
- Nhận xét nhãn: Box `bus` (vis 0.98) và `person` sát. Không có đối tượng ẩn. Không thiếu nhãn.
- Cần cải thiện kịch bản: Lùi xe buýt về 10–12 m. Thêm mưa rơi và xe con phía trước.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Xe buýt rất gần (box rộng 726 px), chiếm gần hết ảnh. Người ở giữa trước xe. Đường có mũi tên rẽ, hàng rào gỗ bên phải, mặt đường bóng ướt. Không có xe khác.
- Nhận xét nhãn: Box `bus` (vis 0.99) và `person` sát. 26 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Lùi xe buýt về 10–12 m. Thêm xe đi ngược chiều.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Ngã tư đang đèn đỏ, có dãy nhà gạch. Xe buýt nằm ngang trên vạch dừng. Người ở giữa trước xe. Mặt đường có vệt ướt. Ngã tư đèn đỏ mà không có xe nào chờ.
- Nhận xét nhãn: Box `bus` (vis 0.99) và `person` (27 px rộng) sát. 4 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm xe dừng chờ đèn đỏ và người chờ ở vỉa hè.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Cảnh dưới cầu cạn, có mái che nên mưa không rơi tới. Đầu xe buýt sát cột bê tông bên phải. Người đi gần đầu xe. Mặt đường hơi ướt. Không có xe khác.
- Nhận xét nhãn: Box `bus` (vis 0.99) và `person` sát. 14 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Tránh spawn dưới cầu cạn cho kịch bản mưa. Kiểm tra khoảng cách xe buýt với cột.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Có xe con tối màu bật đèn, bị đuôi xe buýt che một phần. Đây là ca che khuất tốt. Người đi gần đuôi xe. Có đèn tín hiệu, mặt đường có vệt ướt.
- Nhận xét nhãn: `car` #4 (vis 0.58) box đúng phần nhìn thấy, nên giữ. `car` #2 chỉ 6×2 px, cần lọc. Box `bus`, `person` sát.
- Cần cải thiện kịch bản: Giữ kiểu che khuất này. Thêm frame có người che khuất tương tự.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Lại là cảnh trong hầm, đèn huỳnh quang, không phải đêm mưa. Cột bê tông lớn bên trái che đuôi xe buýt. Người đi gần đầu xe. Không có xe khác.
- Nhận xét nhãn: Box `bus` vis 0.86 do cột che, box bao đúng phần thấy. `person` sát. 19 đối tượng vis = 0 cần lọc.
- Cần cải thiện kịch bản: Loại spawn point trong hầm khỏi kịch bản S-01.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Gần cầu cạn, có ghế đá và cửa kính. Đầu xe buýt lên vỉa hè bên phải. Người ở giữa trước xe. Mặt đường bóng ướt nhẹ. Không có xe khác.
- Nhận xét nhãn: Box `bus` (vis 0.98) và `person` sát. Không có đối tượng ẩn. Không thiếu nhãn.
- Cần cải thiện kịch bản: Ràng buộc xe buýt nằm trên lòng đường. Thêm xe con và người trên vỉa hè.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Lỗi spawn nặng: cột bê tông xuyên qua giữa thân xe buýt. Cảnh trong hầm, đèn trần. Người đứng trong bóng tối trước cột, gần như không nhìn thấy.
- Nhận xét nhãn: Box `bus` vis 0.66 do cột "che". `person` vis 1.0 nhưng thực tế độ tương phản rất thấp. Ảnh phi thực tế nên loại khỏi tập train.
- Cần cải thiện kịch bản: Bắt buộc kiểm tra va chạm khi spawn và bỏ frame lỗi. Loại spawn point trong hầm.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Ảnh tối nhất lô, gần không khí đêm nhất. Xe buýt nằm trên vạch qua đường. Người đi trước đầu xe, khó thấy. Xe đỏ bật đèn khuất sau đầu xe. Có sương ở xa, mặt đường ướt.
- Nhận xét nhãn: `car` #6 (vis 0.46) box đúng phần thấy, nên giữ. `car` #2 chỉ 3×3 px, cần lọc. Box `bus`, `person` sát.
- Cần cải thiện kịch bản: Dùng ánh sáng như ảnh này làm chuẩn cho cả lô. Chỉ cần bật thêm hạt mưa.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới cầu cạn. Đầu xe buýt lên vỉa hè bên phải. Người ở giữa trước xe. Có 1 xe rất nhỏ ở xa bên trái. Mặt đường bóng ướt.
- Nhận xét nhãn: `car` #4 chỉ 9×4 px dù vis 1.0, nên lọc vì quá nhỏ. Box `bus`, `person` sát. 4 đối tượng vis = 0 cần lọc.
- Cần cải thiện kịch bản: Tránh dưới cầu cạn. Đặt xe buýt trên lòng đường.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Đường hẹp, tối. Đuôi xe buýt cắm vào tường tòa nhà bên trái, logo bị cắt. Người đứng sát tường gần đuôi xe, rất tối. Mặt đường ướt, phản chiếu đèn.
- Nhận xét nhãn: Box `bus` vis 0.80 do tường che phần đuôi. `person` vis 1.0 nhưng độ tương phản thấp. Đuôi xe xuyên tường nên loại hoặc gắn cờ lỗi.
- Cần cải thiện kịch bản: Kiểm tra va chạm với tòa nhà. Đường hẹp không đủ chỗ cho xe buýt nằm ngang nên tránh spawn ở đây.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Phố có chung cư. Có thêm 1 người (áo kẻ ca rô) trên vỉa hè bên phải. Người chính đứng trước bánh trước xe buýt. Mặt đường hơi ướt. Không có xe khác.
- Nhận xét nhãn: `person` #29 (40×92, vis 1.0) và `person` #3 sát. Box `bus` (vis 0.98) sát. 35 đối tượng vis = 0 cần lọc.
- Cần cải thiện kịch bản: Giữ người phụ trên vỉa hè. Thêm xe đỗ ven đường.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Ngã tư đang đèn vàng, đầu xe buýt sát cột đèn trắng. Người đi gần bánh sau. Có sương ở xa, đường gần như khô. Không có xe khác.
- Nhận xét nhãn: Box `bus` (vis 0.98) và `person` sát. 10 đối tượng vis = 0 cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Thêm mưa và xe chờ tại ngã tư.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Lại bối cảnh tường đá (giống ảnh 02, 13, 15). Đầu xe buýt chạm tường, đèn loá trên tường. Người đi gần đầu xe. Đường hơi ướt. Có xe khuất sau xe buýt.
- Nhận xét nhãn: `car` #2 chỉ dải 81×11 px dưới gầm (vis 0.09), cần lọc. Box `bus`, `person` sát.
- Cần cải thiện kịch bản: Bỏ bớt frame ở vị trí tường đá. Kiểm tra va chạm đầu xe với tường.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất:
  1. **Không thấy mưa rơi** ở cả 30 ảnh. Nhiều ảnh mặt đường chỉ hơi bóng, ánh sáng đều như studio. Chỉ ảnh 25 ra đúng không khí đêm.
  2. **Lỗi spawn xe buýt**: xuyên cây (02), xuyên cột (08, 24), xuyên tường (13, 27, 30), lên vỉa hè hoặc cỏ (04, 05, 09, 10, 23, 26). Thêm 4 ảnh trong hầm hoặc dưới cầu cạn (08, 20, 22, 24) nên không có mưa.
  3. **Thiếu giao thông và đa dạng**: không ảnh nào có xe con #2 thấy được trong làn ego. Phần lớn ảnh đường trống. Người chính luôn là cùng một mẫu nhân vật, xe buýt luôn quay đầu sang phải. Nền tường đá lặp ở 02, 13, 15, 30.
- Tình huống còn thiếu: Người khuất sau xe buýt, ló một nửa ra (không có ảnh nào). Xe con phía trước trong làn. Người đi bộ đa dạng (trẻ em, người cầm ô, người đi xe máy). Xe buýt quay đầu sang trái. Mưa to thật sự, có vũng nước và hạt mưa.
- Đề xuất kịch bản cho lần chạy sau: Bật mưa thật: `precipitation` khoảng 60, `precipitation_deposits` và `wetness` khoảng 70. Giảm đèn môi trường để giống ảnh 25. Kiểm tra va chạm khi spawn và bỏ frame lỗi. Loại spawn point trong hầm hoặc dưới cầu. Đặt xe con #2 trong làn ego cách 15–25 m. Spawn đủ 40 xe và 20 người gần camera. Random mẫu người đi bộ và hướng xe buýt. Thêm 1–2 người khuất sau xe buýt với vis 0.2–0.5. Đổi seed hoặc spawn point để giảm nền lặp.
