import os
import random
import shutil

# Thư mục gốc chứa images/ và labels/
dataset_path = "dataset"

# Input (ban đầu bạn có hết ảnh ở đây)
images_dir = os.path.join(dataset_path, "images")
labels_dir = os.path.join(dataset_path, "labels")

# Output (YOLO format)
train_img_dir = os.path.join(dataset_path, "images/train")
val_img_dir = os.path.join(dataset_path, "images/val")
train_lbl_dir = os.path.join(dataset_path, "labels/train")
val_lbl_dir = os.path.join(dataset_path, "labels/val")

# Tạo thư mục nếu chưa có
for d in [train_img_dir, val_img_dir, train_lbl_dir, val_lbl_dir]:
    os.makedirs(d, exist_ok=True)

# Lấy danh sách ảnh
images = [f for f in os.listdir(images_dir) if f.endswith((".jpg", ".png", ".jpeg"))]

# Trộn ngẫu nhiên
random.shuffle(images)

# Chia 80% train, 20% val
split_idx = int(0.8 * len(images))
train_files = images[:split_idx]
val_files = images[split_idx:]

def move_files(file_list, img_out, lbl_out):
    for f in file_list:
        img_src = os.path.join(images_dir, f)
        lbl_src = os.path.join(labels_dir, f.rsplit(".", 1)[0] + ".txt")

        shutil.copy(img_src, img_out)
        if os.path.exists(lbl_src):
            shutil.copy(lbl_src, lbl_out)

# Copy train + val
move_files(train_files, train_img_dir, train_lbl_dir)
move_files(val_files, val_img_dir, val_lbl_dir)

print(f"Done ✅: {len(train_files)} train, {len(val_files)} val")
