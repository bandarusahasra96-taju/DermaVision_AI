import h5py
import json

old_file = "model/skin_cancer_efficientnet.h5"
new_file = "model/skin_cancer_efficientnet_fixed.h5"

with h5py.File(old_file, "r") as f:
    config_data = f.attrs["model_config"]

    if isinstance(config_data, bytes):
        config_data = config_data.decode("utf-8")

    config = json.loads(config_data)

def remove_quantization(obj):
    if isinstance(obj, dict):
        obj.pop("quantization_config", None)
        for v in obj.values():
            remove_quantization(v)
    elif isinstance(obj, list):
        for v in obj:
            remove_quantization(v)

remove_quantization(config)

with h5py.File(old_file, "r") as old:
    with h5py.File(new_file, "w") as new:
        for key in old.keys():
            old.copy(key, new)

        new.attrs["model_config"] = json.dumps(config)

print("Fixed model created")