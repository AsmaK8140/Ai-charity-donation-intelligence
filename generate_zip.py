import zipfile
import os

def zip_project(output_name="Charity_Project_2.zip"):
    base_dir = os.path.dirname(__file__)
    root_dir = base_dir
    with zipfile.ZipFile(output_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for foldername, subfolders, filenames in os.walk(root_dir):
            for filename in filenames:
                if filename.endswith('.zip'):
                    continue
                file_path = os.path.join(foldername, filename)
                arcname = os.path.relpath(file_path, root_dir)
                zipf.write(file_path, arcname)

if __name__ == "__main__":
    zip_project()
