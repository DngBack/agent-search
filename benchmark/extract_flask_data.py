import re
import pandas as pd

# Đọc file pallets__flask.csv
input_file = "swebench_by_project/pallets__flask.csv"
output_file = "swebench_by_project/pallets__flask_filtered.csv"

df = pd.read_csv(input_file)

# Hàm trích xuất danh sách file từ patch
def extract_changed_files(patch):
    if pd.isna(patch):
        return ""
    
    # Tìm tất cả các file trong diff patch
    # Pattern: diff --git a/path/to/file b/path/to/file
    pattern = r'diff --git a/(.*?) b/'
    files = re.findall(pattern, patch)
    
    # Loại bỏ trùng lặp và nối thành chuỗi
    unique_files = list(dict.fromkeys(files))
    return "; ".join(unique_files)

# Tạo DataFrame mới với các cột cần thiết
filtered_df = pd.DataFrame({
    'id': df['instance_id'],
    'issue_title': '',  # Không có trong dữ liệu gốc
    'issue_body': df['problem_statement'],
    'repo': df['repo'],
    'commit_hash': df['base_commit'],
    'changed_files': df['patch'].apply(extract_changed_files)
})

# Lưu file
filtered_df.to_csv(output_file, index=False)
print(f"Đã lưu kết quả vào {output_file}")
print(f"Tổng số records: {len(filtered_df)}")
print("\nMẫu dữ liệu:")
print(filtered_df.head(3))
