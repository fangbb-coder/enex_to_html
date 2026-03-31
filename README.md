# Evernote ENEX to HTML Converter

一个简单易用的工具，用于将Evernote导出的ENEX文件转换为HTML格式，同时保留所有图片资源。

## 功能特性

- ✅ 支持批量转换多个ENEX文件
- ✅ 完整保留所有图片资源
- ✅ 保持笔记的原始结构和元数据
- ✅ 响应式设计，支持在不同设备上查看
- ✅ 处理特殊字符，确保生成的文件名有效
- ✅ 详细的转换日志

## 依赖

- Python 3.7+
- BeautifulSoup4
- lxml

## 安装依赖

```bash
pip install beautifulsoup4 lxml
```

## 使用方法

### 基本用法

1. 克隆或下载本项目到本地
2. 修改 `enex_to_html.py` 文件末尾的输入输出路径：

```python
if __name__ == '__main__':
    process_folder(r'输入目录路径', r'输出目录路径')
```

3. 运行脚本：

```bash
python enex_to_html.py
```

### 命令行参数（可选）

你可以修改脚本，添加命令行参数支持，例如：

```python
import argparse

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Convert Evernote ENEX files to HTML')
    parser.add_argument('input_dir', help='Directory containing ENEX files')
    parser.add_argument('output_dir', help='Directory to save HTML files')
    args = parser.parse_args()
    process_folder(args.input_dir, args.output_dir)
```

然后使用命令行运行：

```bash
python enex_to_html.py input_dir output_dir
```

## 输出结构

转换完成后，输出目录会按照以下结构组织：

```
output_dir/
├── enex_file1/
│   ├── enex_file1.html      # 包含所有笔记的HTML文件
│   └── resources/           # 提取的图片资源
│       ├── image1.jpg
│       ├── image2.png
│       └── ...
├── enex_file2/
│   ├── enex_file2.html
│   └── resources/
│       └── ...
└── ...
```

## 技术说明

1. **XML解析**：使用BeautifulSoup4和lxml解析ENEX文件的XML结构
2. **图片提取**：从Base64编码的data标签中提取图片数据并解码保存
3. **标签替换**：将Evernote特有的`<en-media>`标签替换为标准的`<img>`标签
4. **文件名处理**：处理文件名中的特殊字符，确保生成的文件名在操作系统中有效
5. **目录结构**：为每个ENEX文件创建独立的目录，保持文件组织清晰

## 注意事项

- 脚本会忽略解析过程中的警告信息
- 如果图片文件名过长，可能会导致保存失败
- 转换过程中会显示详细的日志信息，方便排查问题

## 示例

将 `D:\ever\agent\test\enex_export` 目录中的所有ENEX文件转换到 `D:\ever\agent\test\html_export` 目录：

```python
if __name__ == '__main__':
    process_folder(r'D:\ever\agent\test\enex_export', r'D:\ever\agent\test\html_export')
```

## 贡献

欢迎提交Issue和Pull Request，帮助改进这个工具！

## 许可证

MIT License