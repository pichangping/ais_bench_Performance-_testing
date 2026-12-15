# 数据集文件夹, 需要提前创建, 用于生成、存放数据集, 建议创建独立的文件夹仅用于存放数据集
DATASET_PATH = "/home/xx/dataset"
# aisbench 工作路径, 为 git clone aisbench 后得到的 benchmark 目录的绝对路径
# 可通过命令 `pip show ais-bench-benchmark | grep location -i` 查询
# 如果使用mindie镜像, 则无需修改该配置项
WORK_PATH = "/usr/local/python3.11.10/lib/python3.11/site-packages"
# 服务化配置的模型名称
MODEL_NAME = "qwen"
# 模型权重路径, 用于读取 tokenizer
MODEL_PATH = "/mnt/share/weight/Qwen3-30B-A3B"
# 请求目的 IP
HOST_IP = "localhost"
# 请求目的端口
HOST_PORT = "8000"

# 如果使用稳态测试请将该字段设置为 "stable_stage"
DEFAULT_PERFORMANCE_TEST = "default_perf"
