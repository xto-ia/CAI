import subprocess
import shutil
import platform

class GPU_INFO_READER():
    vendor = ""

    @classmethod
    def get_gpu_vendor(cls):
        if cls.vendor != "":
            return cls.vendor

        if shutil.which("nvidia-smi"):
            cls.vendor = "NVIDIA"
            return "NVIDIA"

        if shutil.which("rocm-smi"):
            cls.vendor = "AMD"
            return "AMD"

        if platform.system() == "Windows":
            try:
                output = subprocess.check_output(
                    ["wmic", "path", "win32_VideoController", "get", "name"],
                    encoding="utf-8",
                    creationflags=subprocess.CREATE_NO_WINDOW
                )
                if "AMD" in output or "Radeon" in output:
                    cls.vendor = "AMD"
                    return "AMD"
                if "NVIDIA" in output:
                    cls.vendor = "NVIDIA"
                    return "NVIDIA"
            except Exception:
                pass
        cls.vendor = "Unknown"
        return "Unknown"

    @classmethod
    def _get_free_vram_nvidia(cls):
        try:
            command = ["nvidia-smi", "--query-gpu=memory.free", "--format=csv,nounits,noheader"]
            result = subprocess.check_output(
                command,
                encoding="utf-8",
                creationflags=subprocess.CREATE_NO_WINDOW if platform.system() == "Windows" else 0
            ).strip()

            free_vram_mb = int(result.split('\n')[0])
            return free_vram_mb
        except Exception:
            return 0

    @classmethod
    def _get_free_vram_amd(cls):
        if platform.system() != "Windows":
            try:
                command = ["rocm-smi", "--showmeminfo", "vram", "--csv"]
                result = subprocess.check_output(command, encoding="utf-8").strip()

                lines = result.split('\n')
                if len(lines) > 1:
                    parts = lines[1].split(',')
                    if len(parts) >= 3:
                        total_bytes = int(parts[1].strip())
                        used_bytes = int(parts[2].strip())
                        free_mb = (total_bytes - used_bytes) // (1024 * 1024)
                        return free_mb
            except Exception:
                return 0
        else:
            try:
                cmd_total = [
                    "powershell",
                    "-Command",
                    "(Get-CimInstance Win32_VideoController).AdapterRAM"
                ]
                total_out = subprocess.check_output(
                    cmd_total,
                    encoding="utf-8",
                    creationflags=subprocess.CREATE_NO_WINDOW
                ).strip()

                total_bytes = int([x for x in total_out.split('\n') if x][0])

                cmd_used = [
                    "powershell",
                    "-Command",
                    "((Get-Counter '\\GPU Adapter Memory(*)\\Dedicated Usage' -ErrorAction SilentlyContinue).CounterSamples | Select-Object -First 1).CookedValue"
                ]
                used_out = subprocess.check_output(
                    cmd_used,
                    encoding="utf-8",
                    creationflags=subprocess.CREATE_NO_WINDOW
                ).strip()
                used_bytes = int(used_out)

                free_mb = (total_bytes - used_bytes) // (1024 * 1024)
                return free_mb
            except Exception:
                return 0
        return 0

    @classmethod
    def get_free_vram(cls, vendor):
        if vendor == "NVIDIA":
            return cls._get_free_vram_nvidia()
        elif vendor == "AMD":
            return cls._get_free_vram_amd()