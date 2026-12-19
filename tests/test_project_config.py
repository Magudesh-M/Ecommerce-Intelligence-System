from config.project_config import (
    PROJECT_ROOT,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    FEATURES_DATA_DIR,
)

print("Project root:", PROJECT_ROOT)
print("Raw data:", RAW_DATA_DIR)
print("Processed data:", PROCESSED_DATA_DIR)
print("Feature data:", FEATURES_DATA_DIR)

# Verify that the directories exist
assert PROJECT_ROOT.exists()
assert RAW_DATA_DIR.exists()
assert PROCESSED_DATA_DIR.exists()
assert FEATURES_DATA_DIR.exists()

print("\nAll configuration checks passed!")