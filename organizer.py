import os
import shutil
import argparse
from pathlib import Path


def organize_files(path, dry_run=False):
    """
    根据文件扩展名整理目标文件夹
    """
    # 定义文件类型和对应的目标子文件夹
    file_types = {
        '图片': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg'],
        '文档': ['.pdf', '.docx', '.txt', '.xlsx', '.pptx', '.md'],
        '压缩包': ['.zip', '.rar', '.7z', '.tar', '.gz'],
        '程序': ['.exe', '.msi', '.dmg', '.pkg', '.deb'],
        '视频': ['.mp4', '.mov', '.avi', '.mkv', '.flv'],
        '音频': ['.mp3', '.wav', '.aac', '.flac'],
    }

    # 确保目标文件夹存在
    for folder_name in file_types.keys():
        target_path = os.path.join(path, folder_name)
        if not os.path.exists(target_path) and not dry_run:
            os.makedirs(target_path)

    moved_files = 0
    # 遍历目标文件夹中的所有项目
    for item in os.listdir(path):
        item_path = os.path.join(path, item)
        # 如果是文件，就进行处理
        if os.path.isfile(item_path):
            file_ext = Path(item).suffix.lower()
            moved = False
            # 检查文件扩展名，找到它属于哪个类别
            for folder_name, extensions in file_types.items():
                if file_ext in extensions:
                    dest_folder = os.path.join(path, folder_name)
                    dest_path = os.path.join(dest_folder, item)
                    if not dry_run:
                        shutil.move(item_path, dest_path)
                        print(f'已移动: {item} 到 {folder_name}/')
                    else:
                        print(f'[模拟] 将移动: {item} 到 {folder_name}/')
                    moved_files += 1
                    moved = True
                    break
            if not moved and not dry_run:
                print(f'未归类的文件: {item} (扩展名: {file_ext})')
            elif not moved:
                print(f'[模拟] 未归类的文件: {item}')

    return moved_files


if __name__ == "__main__":
    # 设置命令行参数
    parser = argparse.ArgumentParser(description='整理指定文件夹中的文件。')
    parser.add_argument('folder_path', type=str, help='要整理的文件夹路径')
    parser.add_argument('--dry-run', action='store_true', help='模拟运行，不实际移动文件')
    args = parser.parse_args()

    # 检查提供的路径是否有效
    if os.path.exists(args.folder_path):
        count = organize_files(args.folder_path, args.dry_run)
        if args.dry_run:
            print(f'\n模拟运行完成。将移动 {count} 个文件。')
        else:
            print(f'\n整理完成！共移动了 {count} 个文件。')
    else:
        print(f'错误：找不到文件夹 "{args.folder_path}"')
