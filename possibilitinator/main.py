target_models = [
    {"name": "Phi-3 (Mini)", "parameters": 3.8, "quantization": 4},
    {"name": "Llama 3 (8B)", "parameters": 8.0, "quantization": 4},
    {"name": "Mistral (7B)", "parameters": 7.2, "quantization": 4},
    {"name": "Gemma 2 (9B)", "parameters": 9.0, "quantization": 4},
    {"name": "Command R (35B)", "parameters": 35.0, "quantization": 4}
]

mock_system_ram = 16.0  # GB
mock_vram = 0.0

required_memory = []

for dict in target_models:
    req_mem = dict.get("parameters")*dict.get("quantization")*1.2/8
    
    if (req_mem <= mock_vram):
        print("Perfect match made in heaven!")

    elif (req_mem <= mock_vram + mock_system_ram):
        print("Sluggish!")

    else:
        print("OOM Warning! Curse you, Perry the Platypus!")








