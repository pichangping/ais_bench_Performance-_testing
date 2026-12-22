from ais_bench.benchmark.models import VLLMCustomAPIChatStream
from ais_bench.benchmark.utils.model_postprocessors import extract_non_reasoning_content

models = [
    dict(
        attr="service",
        type=VLLMCustomAPIChatStream,
        abbr='vllm-api-stream-chat',
        path="/mnt/share/weight/Qwen3-30B-A3B",
        model="qwen",
        request_rate=0,
        retry=2,
        host_ip="localhost",
        host_port=8000,
        max_out_len=1500,
        batch_size=16,
        generation_kwargs=dict(
            temperature=0,
            ignore_eos=True
        ),
        pred_postprocessor=dict(type=extract_non_reasoning_content)
    )
]
