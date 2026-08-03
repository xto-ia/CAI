import struct
import os


def get_model_layer_count(file_path):
    type_sizes = {
        0: 1, 1: 1, 2: 2, 3: 2, 4: 4, 5: 4, 6: 4, 7: 1, 10: 8, 11: 8, 12: 8
    }

    try:
        with open(file_path, 'rb') as f:
            header = f.read(24)
            if len(header) < 24:
                return 0

            magic, version, tensor_count, kv_count = struct.unpack('<4sIQQ', header)

            if magic != b'GGUF':
                return 0

            for _ in range(kv_count):
                key_len = struct.unpack('<Q', f.read(8))[0]
                key = f.read(key_len).decode('utf-8')
                val_type = struct.unpack('<I', f.read(4))[0]

                if key.endswith(".block_count"):
                    if val_type == 4:  # uint32
                        return struct.unpack('<I', f.read(4))[0]
                    elif val_type == 10:  # uint64
                        return struct.unpack('<Q', f.read(8))[0]

                def skip_value(v_type):
                    if v_type in type_sizes:
                        f.seek(type_sizes[v_type], os.SEEK_CUR)
                    elif v_type == 8:  # String
                        s_len = struct.unpack('<Q', f.read(8))[0]
                        f.seek(s_len, os.SEEK_CUR)
                    elif v_type == 9:  # Array
                        arr_type = struct.unpack('<I', f.read(4))[0]
                        arr_len = struct.unpack('<Q', f.read(8))[0]
                        for _ in range(arr_len):
                            skip_value(arr_type)

                skip_value(val_type)

        return 0
    except Exception:
        return 0