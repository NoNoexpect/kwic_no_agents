# KWIC 微内核系统

使用 Python 3.11，无需第三方依赖。输入采用 UTF-8，可带 BOM。输出采用 UTF-8，每个移位占一行，已有的输出文件会被覆盖。

## 文件输入

```powershell
python kwic.py -i sample.txt -o file.txt
Get-Content file.txt -Encoding UTF8
```

## Socket 输入

在第一个终端启动服务。默认监听本机，可用 `--host` 指定 IPv4 地址。

```powershell
python kwic.py --port 9000 -o socket.txt
```

在另一个终端发送多行文本并关闭连接。

```powershell
python -c "import socket, pathlib; s=socket.create_connection(('127.0.0.1',9000)); s.sendall(pathlib.Path('sample.txt').read_bytes()); s.close()"
```

每次启动接收一个 TCP 连接。读到 EOF 后处理全部文本，写完文件即退出。空行不会结束接收。使用 `--port 0` 可让系统分配端口，实际端口会打印在终端。

## 扩展与执行顺序

`core.py` 中的 Kernel 只负责注册扩展、按顺序调用扩展并传递可迭代的文本行。`kwic.py` 根据命令行参数组装以下步骤。

1. `extension/inputs.py` 从文件或 Socket 读取文本。
2. `extension/transforms.py` 中的 rotations 按空白分词，以单个空格连接。每行有几个词就产生几个循环移位，保留重复结果，跳过空行。
3. alphabetical 按 Unicode casefold 后的字符串进行全局稳定排序，保留原始大小写。
4. `extension/outputs.py` 将结果写入指定路径。

新增处理步骤时，定义接收并返回文本行序列的函数，在入口中按需挂载即可。全局排序需要将全部移位放入内存。

## 测试

运行 `python -m unittest -v`。样例的两种输入均产生 7 行，输出逐字节一致。

![试运行记录](baseline.png)
