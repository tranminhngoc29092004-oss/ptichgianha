# House Price Prediction

## 1. Giới thiệu

Đề tài thực hiện bài toán **dự đoán giá nhà** dựa trên bộ dữ liệu `dataset/train.csv` của Kaggle House Prices. Đây là bài toán hồi quy với biến mục tiêu là `SalePrice`.

Mục tiêu của bài làm bám đúng yêu cầu của đề tài:

- xử lý dữ liệu thiếu
- phân tích mối quan hệ giữa giá nhà và các yếu tố ảnh hưởng
- trực quan hóa bằng scatter plot
- xây dựng mô hình hồi quy dự đoán giá nhà
- đánh giá mô hình bằng MAE và RMSE

## 2. Quy trình phân tích dữ liệu

Quy trình thực hiện của project gồm các bước chính sau:

1. Đọc dữ liệu từ `dataset/train.csv`.
2. Khảo sát dữ liệu ban đầu: số dòng, số cột, kiểu dữ liệu, biến mục tiêu.
3. Xử lý dữ liệu thiếu và chuẩn hóa dữ liệu đầu vào.
4. Phân tích mối quan hệ giữa `SalePrice` và các đặc trưng quan trọng.
5. Trực quan hóa dữ liệu bằng scatter plot và heatmap.
6. Xây dựng mô hình hồi quy dự đoán giá nhà.
7. Đánh giá mô hình bằng MAE và RMSE.
8. Lưu kết quả phân tích và biểu đồ vào thư mục `outputs/`.

## 3. Xử lý dữ liệu

Sau khi đọc dữ liệu, project thực hiện các bước tiền xử lý sau:

- Loại bỏ cột `Id` vì chỉ mang ý nghĩa định danh.
- Tách các đặc trưng thành hai nhóm:
  - biến số
  - biến phân loại
- Với biến số, điền dữ liệu thiếu bằng `median`.
- Với biến phân loại, điền dữ liệu thiếu bằng `most_frequent`.
- Mã hóa biến phân loại bằng `OneHotEncoder`.
- Biến đổi biến mục tiêu `SalePrice` bằng `log1p()` trước khi huấn luyện mô hình.

### Thống kê dữ liệu chính

- Số dòng dữ liệu: `1460`
- Số cột sau khi bỏ `Id`: `80`
- Số đặc trưng đầu vào: `79`
- Số biến số: `36`
- Số biến phân loại: `43`
- Số cột có dữ liệu thiếu: `19`
- Tổng số ô thiếu dữ liệu: `7829`

Sau bước tiền xử lý:

- dữ liệu đưa vào mô hình không còn giá trị thiếu
- các biến phân loại được chuyển sang dạng số
- phân phối của `SalePrice` cân đối hơn sau khi biến đổi log

## 4. Trực quan hóa

Project thực hiện trực quan hóa dữ liệu bằng các biểu đồ sau:

- `scatter_plots.png`: gồm 4 scatter plot giữa `SalePrice` và các biến:
  - `GrLivArea`
  - `TotalBsmtSF`
  - `GarageArea`
  - `OverallQual`
- `saleprice_vs_grlivarea.png`: scatter plot riêng giữa `SalePrice` và `GrLivArea`
- `saleprice_vs_totalbsmtsf.png`: scatter plot riêng giữa `SalePrice` và `TotalBsmtSF`
- `saleprice_vs_garagearea.png`: scatter plot riêng giữa `SalePrice` và `GarageArea`
- `saleprice_vs_overallqual.png`: scatter plot riêng giữa `SalePrice` và `OverallQual`
- `correlation_heatmap.png`: heatmap tương quan giữa các biến số quan trọng

Các biểu đồ này giúp quan sát rõ hơn xu hướng biến động của giá nhà theo diện tích, chất lượng tổng thể, tầng hầm và gara.

## 5. Phân tích dữ liệu dự báo

Kết quả phân tích cho thấy một số đặc trưng có tương quan mạnh với `SalePrice`, nổi bật gồm:

- `OverallQual`: `0.7910`
- `GrLivArea`: `0.7086`
- `GarageCars`: `0.6404`
- `GarageArea`: `0.6234`
- `TotalBsmtSF`: `0.6136`
- `YearBuilt`: `0.5229`

Ngoài ra, phân tích theo `Neighborhood` cho thấy yếu tố vị trí cũng ảnh hưởng rõ rệt đến giá nhà. Một số khu vực có giá trung bình cao gồm:

- `NoRidge`
- `NridgHt`
- `StoneBr`

Từ các đặc trưng trên, project xây dựng mô hình **LinearRegression** kết hợp pipeline tiền xử lý để dự đoán giá nhà.

## 6. Mô hình và đánh giá

Mô hình sử dụng:

- `LinearRegression`
- chia dữ liệu train/test theo tỷ lệ `80/20`
- huấn luyện trên `log1p(SalePrice)`
- chuyển ngược kết quả dự đoán bằng `expm1`

Kết quả hiện tại:

- Train size: `1168`
- Test size: `292`
- MAE: `16970.2`
- RMSE: `25418.78`

Ý nghĩa:

- `MAE` cho biết sai lệch tuyệt đối trung bình giữa giá dự đoán và giá thực tế.
- `RMSE` nhạy hơn với các trường hợp dự đoán sai lớn.

## 7. Cấu trúc source code

```text
Housse Prices/
|-- house_price_analysis.py
|-- dataset/
|   |-- train.csv
|   |-- test.csv
|   |-- train_cleaned.csv
|   `-- dataset_description.txt
|-- src/
|   `-- house_price/
|       |-- __init__.py
|       |-- __main__.py
|       |-- analysis.py
|       |-- config.py
|       |-- data.py
|       |-- model.py
|       |-- reporting.py
|       |-- visualization.py
|       `-- workflow.py
|-- outputs/
|   |-- analysis_summary.md
|   |-- missing_summary.csv
|   |-- model_metrics.csv
|   |-- top_correlations.csv
|   |-- top_neighborhood_prices.csv
|   `-- figures/
|       |-- scatter_plots.png
|       |-- saleprice_vs_grlivarea.png
|       |-- saleprice_vs_totalbsmtsf.png
|       |-- saleprice_vs_garagearea.png
|       |-- saleprice_vs_overallqual.png
|       `-- correlation_heatmap.png
`-- *.docx
```

### Chức năng các module trong `src/house_price`

- `data.py`: đọc dữ liệu và mô tả bộ dữ liệu
- `analysis.py`: thống kê missing, phân tích tương quan, thống kê giá theo khu vực
- `visualization.py`: vẽ scatter plot và heatmap
- `model.py`: tiền xử lý dữ liệu, huấn luyện mô hình, tính MAE và RMSE
- `reporting.py`: tổng hợp kết quả thành file markdown
- `workflow.py`: điều phối toàn bộ quy trình chạy

## 8. Cách chạy chương trình

Cài đặt thư viện:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

Chạy toàn bộ quy trình:

```bash
python house_price_analysis.py
```

## 9. Kết quả đầu ra

Sau khi chạy xong, project sinh ra các file:

- `outputs/missing_summary.csv`
- `outputs/top_correlations.csv`
- `outputs/top_neighborhood_prices.csv`
- `outputs/model_metrics.csv`
- `outputs/analysis_summary.md`
- `outputs/figures/scatter_plots.png`
- `outputs/figures/saleprice_vs_grlivarea.png`
- `outputs/figures/saleprice_vs_totalbsmtsf.png`
- `outputs/figures/saleprice_vs_garagearea.png`
- `outputs/figures/saleprice_vs_overallqual.png`
- `outputs/figures/correlation_heatmap.png`

## 10. Ghi chú

- Dữ liệu đầu vào hiện được đặt trong thư mục `dataset/`.
- File `dataset/dataset_description.txt` mô tả ý nghĩa của các file dữ liệu chính.
- Phần triển khai chính hiện nằm trong `src/house_price/`.

## 11. Thành viên nhóm

- Tăng Anh Tuấn - 20221964
- Nguyễn Quang Linh - 20221862
- Vương Tuấn Hưng - 20221845
- Đặng Đức Trí - 20221901
