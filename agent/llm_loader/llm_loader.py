from llama_cpp import Llama
import time

from .gpu_info_reader import *
from .gguf_header_parcer import *

class LLM_LOADER:
    def get_model_layer_count(self, model_path):
        return get_model_layer_count(model_path)

    def get_model_size(self, model_path):
        size_bytes = os.path.getsize(model_path)
        size_mb = size_bytes / (1024 * 1024)
        return int(size_mb)+1

    def calculate_optimal_layers(self, model_size_mb, total_layers, free_vram_mb, vram_buffer_mb=512):
        if free_vram_mb <= vram_buffer_mb:
            return 0

        usable_vram = free_vram_mb - vram_buffer_mb
        mb_per_layer = model_size_mb / total_layers
        layers_to_offload = int(usable_vram / mb_per_layer)

        return min(layers_to_offload, total_layers)

    def get_optimal_cpu_threads(self):
        total_threads = os.cpu_count()

        if total_threads is None:
            return 1

        optimal_threads = int(total_threads / 2)
        return max(1, optimal_threads)

    def initialize_model(self, model_path, n_ctx):
        a = time.time()

        model_size_mb = self.get_model_size(model_path)
        total_layers = self.get_model_layer_count(model_path)

        vendor = GPU_INFO_READER.get_gpu_vendor()
        if vendor != "Unknown":
            free_vram_mb = GPU_INFO_READER.get_free_vram(vendor)
            n_gpu_layers = self.calculate_optimal_layers(model_size_mb, total_layers, free_vram_mb)
        else:
            n_gpu_layers = 0

        n_threads = self.get_optimal_cpu_threads()

        b = time.time()
        print(b-a)
        print(vendor, total_layers, n_gpu_layers, n_threads)

        llm = Llama(
            model_path=model_path,
            n_ctx=n_ctx,
            n_gpu_layers=n_gpu_layers,
            n_threads=n_threads,
            use_mmap=True,
            flash_attn=True,
            n_batch=512,
            verbose=False
        )

        c = time.time()
        print(c-a)

        return llm