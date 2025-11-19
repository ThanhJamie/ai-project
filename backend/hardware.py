import psutil
import shutil
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_system_resources():
    """
    Detects system RAM and VRAM (if available).
    Returns a dictionary with resource details.
    """
    resources = {
        "ram_total_gb": 0,
        "ram_available_gb": 0,
        "vram_gb": 0,
        "gpu_name": "N/A"
    }

    # RAM Detection
    try:
        vm = psutil.virtual_memory()
        resources["ram_total_gb"] = round(vm.total / (1024 ** 3), 2)
        resources["ram_available_gb"] = round(vm.available / (1024 ** 3), 2)
    except Exception as e:
        logger.error(f"Error detecting RAM: {e}")

    # GPU/VRAM Detection (NVIDIA)
    try:
        import pynvml
        pynvml.nvmlInit()
        device_count = pynvml.nvmlDeviceGetCount()
        if device_count > 0:
            handle = pynvml.nvmlDeviceGetHandleByIndex(0)
            info = pynvml.nvmlDeviceGetMemoryInfo(handle)
            name = pynvml.nvmlDeviceGetName(handle)
            
            # Handle bytes vs string issue in older pynvml versions
            if isinstance(name, bytes):
                name = name.decode("utf-8")
                
            resources["vram_gb"] = round(info.total / (1024 ** 3), 2)
            resources["gpu_name"] = name
        pynvml.nvmlShutdown()
    except ImportError:
        logger.warning("pynvml not installed. GPU detection skipped.")
    except Exception as e:
        logger.warning(f"Error detecting GPU: {e}")

    return resources

def suggest_model(resources):
    """
    Suggests an AI model based on available resources.
    """
    ram = resources["ram_available_gb"]
    vram = resources["vram_gb"]
    
    # Logic for model selection
    # CodeLlama 7B usually requires ~4-6GB RAM/VRAM when quantized (q4_K_M)
    # Phi-3 Mini is smaller, ~2-3GB
    
    if vram >= 6 or ram >= 8:
        return "codellama:7b-instruct-q4_K_M"
    elif vram >= 4 or ram >= 4:
        return "phi3:mini" # Assuming phi3 is available or fallback
    else:
        return "tinyllama" # Very small fallback

if __name__ == "__main__":
    res = get_system_resources()
    print(f"System Resources: {res}")
    print(f"Suggested Model: {suggest_model(res)}")
